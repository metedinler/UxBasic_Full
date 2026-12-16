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
