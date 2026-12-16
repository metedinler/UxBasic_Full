#pragma once
#include <cerrno>
#include <csignal>
#include <fcntl.h>
#include <spawn.h>
#include <sys/wait.h>
#include <unistd.h>

namespace uxb {
namespace {
// Unlinked streams avoid shared temporary names, pipe backpressure and
// waiting indefinitely for inherited pipe handles in background children.
class ShellStream {
    int handle = -1;
public:
    ShellStream() {
        if (FILE* stream = std::tmpfile()) {
            handle = fcntl(fileno(stream), F_DUPFD_CLOEXEC, 3);
            std::fclose(stream);
        }
    }
    ShellStream(const ShellStream&) = delete;
    ~ShellStream() { if (handle >= 0) close(handle); }
    int fd() const { return handle; }
    bool capture(std::string& text, int capacity) const {
        char buf[8192];
        const size_t limit = capacity > 0 ? static_cast<size_t>(capacity - 1) : 0;
        while (text.size() < limit) {
            const auto room = limit - text.size();
            ssize_t n = pread(fd(), buf, room < sizeof buf ? room : sizeof buf, text.size());
            if (n < 0 && errno == EINTR) continue;
            if (n <= 0) return n == 0;
            text.append(buf, static_cast<size_t>(n));
        }
        return true;
    }
};

int spawn_shell(const std::string& command, const std::string& cwd,
                int out, int err, pid_t& child) {
    posix_spawn_file_actions_t actions;
    posix_spawnattr_t attr;
    int rc = posix_spawn_file_actions_init(&actions);
    if (rc) return rc;
    rc = posix_spawnattr_init(&attr);
    if (!rc) {
        rc = posix_spawn_file_actions_adddup2(&actions, out, STDOUT_FILENO);
        if (!rc) rc = posix_spawn_file_actions_adddup2(&actions, err, STDERR_FILENO);
        if (!rc && out > STDERR_FILENO) rc = posix_spawn_file_actions_addclose(&actions, out);
        if (!rc && err > STDERR_FILENO) rc = posix_spawn_file_actions_addclose(&actions, err);
        if (!rc && !cwd.empty()) rc = posix_spawn_file_actions_addchdir_np(&actions, cwd.c_str());
        if (!rc) rc = posix_spawnattr_setflags(&attr, POSIX_SPAWN_SETPGROUP);
        if (!rc) rc = posix_spawnattr_setpgroup(&attr, 0);
        char shell[] = "sh", option[] = "-c";
        char* argv[] = {shell, option, const_cast<char*>(command.c_str()), nullptr};
        if (!rc) rc = posix_spawn(&child, "/bin/sh", &actions, &attr, argv, environ);
        posix_spawnattr_destroy(&attr);
    }
    posix_spawn_file_actions_destroy(&actions);
    return rc;
}
}

int run_shell_process(const std::string& command, const std::string& run_path, int timeout_ms,
                      std::string& out_text, std::string& err_text, int& exit_code, int out_len, int err_len) {
    using namespace std::chrono;
    auto fail = [](const char* reason) {
        RuntimeState::instance().set_error(reason);
        return UXB_RT_FAILURE;
    };
    out_text.clear();
    err_text.clear();
    exit_code = -1;
    if (command.empty()) return fail("empty shell command");
    ShellStream out, err;
    if (out.fd() < 0 || err.fd() < 0) return fail("shell capture open failed");
    pid_t child = -1;
    if (spawn_shell(command, run_path, out.fd(), err.fd(), child))
        return fail("shell launch failed: check RUNPATH and /bin/sh");
    const auto deadline = steady_clock::now() + milliseconds(timeout_ms);
    int status = 0;
    bool expired = false;
    for (;;) {
        const pid_t result = waitpid(child, &status, timeout_ms > 0 ? WNOHANG : 0);
        if (result == child) break;
        if (result < 0 && errno != EINTR) return fail("shell wait failed");
        if (timeout_ms <= 0) continue;
        if (steady_clock::now() >= deadline) {
            expired = true;
            kill(-child, SIGKILL);
            while (waitpid(child, &status, 0) < 0)
                if (errno != EINTR) return fail("shell timeout wait failed");
            break;
        }
        std::this_thread::sleep_for(milliseconds(1));
    }
    if (!out.capture(out_text, out_len) || !err.capture(err_text, err_len)) return fail("shell capture read failed");
    if (expired) {
        exit_code = 124;
        return fail("shell timeout");
    }
    exit_code = WIFEXITED(status) ? WEXITSTATUS(status) : 128 + WTERMSIG(status);
    RuntimeState::instance().set_error("");
    return UXB_RT_SUCCESS;
}
}

namespace uxb {
namespace {
// After fork only use async-signal-safe operations. The error pipe closes on
// successful exec, so launch errors can be reported without waiting for sh.
[[noreturn]] void launch_failed(int channel) {
    const int error = errno;
    while (write(channel, &error, sizeof error) < 0 && errno == EINTR) {}
    _exit(127);
}

void redirect_shell(int channel, int destination, const char* path, int flags) {
    const int fd = open(path, flags, 0666);
    if (fd < 0) launch_failed(channel);
    if (fd != destination) {
        if (dup2(fd, destination) < 0) launch_failed(channel);
        close(fd);
    }
}
}

int start_shell_process(const std::string& command, const std::string& run_path,
                        const std::string& out_path, const std::string& err_path,
                        int& exit_code) {
    exit_code = -1;
    auto fail = [](const char* reason) {
        RuntimeState::instance().set_error(reason);
        return UXB_RT_FAILURE;
    };
    if (command.empty()) return fail("empty shell command");
    const char* cwd = run_path.empty() ? nullptr : run_path.c_str();
    const char* output = out_path.empty() ? "/dev/null" : out_path.c_str();
    const char* errors = err_path.empty() ? "/dev/null" : err_path.c_str();
    char shell[] = "sh", option[] = "-c";
    char* argv[] = {shell, option, const_cast<char*>(command.c_str()), nullptr};
    int channel[2];
    if (pipe2(channel, O_CLOEXEC)) return fail("nowait pipe failed");
    const int report = fcntl(channel[1], F_DUPFD_CLOEXEC, 3);
    close(channel[1]);
    if (report < 0) {
        close(channel[0]);
        return fail("nowait descriptor unavailable");
    }
    const pid_t launcher = fork();
    if (launcher == 0) {
        close(channel[0]);
        if (setsid() < 0) launch_failed(report);
        // The caller reaps only this short-lived launcher. No runtime thread
        // or callback must survive unloading the shared library.
        const pid_t worker = fork();
        if (worker < 0) launch_failed(report);
        if (worker > 0) _exit(0);
        if (cwd && chdir(cwd)) launch_failed(report);
        redirect_shell(report, STDIN_FILENO, "/dev/null", O_RDONLY);
        redirect_shell(report, STDOUT_FILENO, output, O_WRONLY | O_CREAT | O_TRUNC);
        redirect_shell(report, STDERR_FILENO, errors, O_WRONLY | O_CREAT | O_TRUNC);
        execve("/bin/sh", argv, environ);
        launch_failed(report);
    }
    close(report);
    int status = 0;
    pid_t waited = -1;
    if (launcher > 0) {
        do { waited = waitpid(launcher, &status, 0); } while (waited < 0 && errno == EINTR);
    }
    int error = 0;
    ssize_t bytes;
    do { bytes = read(channel[0], &error, sizeof error); } while (bytes < 0 && errno == EINTR);
    close(channel[0]);
    if (bytes == sizeof error) {
        RuntimeState::instance().set_error("nowait launch failed, errno " + std::to_string(error));
        return UXB_RT_FAILURE;
    }
    if (bytes != 0 || waited < 0 || !WIFEXITED(status) || WEXITSTATUS(status))
        return fail("nowait launcher failed");
    RuntimeState::instance().set_error("");
    exit_code = 0;
    return UXB_RT_SUCCESS;
}
}
