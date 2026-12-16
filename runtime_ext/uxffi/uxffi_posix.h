#ifndef UXFFI_POSIX_H
#define UXFFI_POSIX_H
#include <dlfcn.h>
#include <pthread.h>
#include <stdio.h>
#include <strings.h>
#include <string.h>
#include <fcntl.h>
#include <errno.h>
#include <stdint.h>
#include <unistd.h>
#include <time.h>
#include <stdlib.h>
#include <limits.h>

typedef void *HMODULE, *FARPROC;
typedef pthread_mutex_t SRWLOCK;
#define SRWLOCK_INIT PTHREAD_MUTEX_INITIALIZER
#define AcquireSRWLockShared pthread_mutex_lock
#define ReleaseSRWLockShared pthread_mutex_unlock
#define AcquireSRWLockExclusive pthread_mutex_lock
#define ReleaseSRWLockExclusive pthread_mutex_unlock
#define _stricmp strcasecmp
#define __cdecl
#define MAX_PATH PATH_MAX
#define GetProcAddress dlsym
#define FreeLibrary dlclose

#ifdef __linux__
/* Match the millisecond DWORD ABI, including wrap at 2^32. */
static uint32_t uxffi_tick_ms(void) {
    struct timespec now;
    if (clock_gettime(CLOCK_BOOTTIME, &now) != 0) return 0;
    return (uint32_t)((uint64_t)now.tv_sec * 1000 + now.tv_nsec / 1000000);
}

static int32_t uxffi_sleep_ms(uint32_t ms) {
    struct timespec remaining = { ms / 1000, (long)(ms % 1000) * 1000000 };
    while (nanosleep(&remaining, &remaining) != 0) {
        if (errno != EINTR) return -1;
    }
    return 0;
}

/* Linux terminal equivalent of the default notification sound. */
static int32_t uxffi_bell(uint32_t style) {
    (void)style;
    return putchar('\a') != EOF && fflush(stdout) == 0;
}

/* Bind only known bare names with compatible ABI10 signatures. Never
   reinterpret an arbitrary Windows DLL request as a libc symbol. */
static FARPROC uxffi_posix_builtin(const char *dll, const char *name, int ret,
                                  int argc, const int *kinds) {
    int word = ret == UXFFI_I32 || ret == UXFFI_U32;
    if (!strcasecmp(dll, "kernel32.dll")) {
        if (!argc && word && !strcmp(name, "GetTickCount")) return (FARPROC)uxffi_tick_ms;
        if (!argc && word && !strcmp(name, "GetCurrentProcessId")) return (FARPROC)getpid;
        if (argc == 1 && (word || ret == UXFFI_VOID) &&
            (kinds[0] == UXFFI_I32 || kinds[0] == UXFFI_U32) &&
            !strcmp(name, "Sleep")) return (FARPROC)uxffi_sleep_ms;
    }
    if (!strcasecmp(dll, "user32.dll") && !strcmp(name, "MessageBeep") &&
        word && argc == 1 && (kinds[0] == UXFFI_I32 || kinds[0] == UXFFI_U32))
        return (FARPROC)uxffi_bell;
    if (!strcasecmp(dll, "msvcrt.dll") && !strcmp(name, "abs") && argc == 1 &&
        kinds[0] == UXFFI_I32 && ret == UXFFI_I32) return (FARPROC)abs;
    return NULL;
}

#endif

static HMODULE LoadLibraryA(const char *name) {
    /* Only translate bare project DLL names. Keep explicit paths intact. */
#define UXFFI_LIBRARY(id) { #id ".dll", "lib" #id ".so" }
    static const struct { const char *dll, *so; } aliases[] = {
        UXFFI_LIBRARY(uxmath), UXFFI_LIBRARY(uxmathcore), UXFFI_LIBRARY(uxaimath),
        UXFFI_LIBRARY(uxstats), UXFFI_LIBRARY(uxstats2), UXFFI_LIBRARY(uxmatrix),
        UXFFI_LIBRARY(uxdataset), UXFFI_LIBRARY(uxgraph), UXFFI_LIBRARY(uxnn),
        UXFFI_LIBRARY(uxtensor), UXFFI_LIBRARY(uxnn2), UXFFI_LIBRARY(uxnn3), UXFFI_LIBRARY(uxregex),
        UXFFI_LIBRARY(uxcompress), UXFFI_LIBRARY(uxclz), UXFFI_LIBRARY(uxb_bigfp),
        UXFFI_LIBRARY(uxb_fp80), UXFFI_LIBRARY(uxb_fp128), UXFFI_LIBRARY(uxcollections)
    };
#undef UXFFI_LIBRARY
    if (!name) return NULL;
    for (size_t i = 0; i < sizeof(aliases)/sizeof(aliases[0]); ++i) {
        if (!strcasecmp(name, aliases[i].dll)) {
            name = aliases[i].so;
            break;
        }
    }
    return dlopen(name, RTLD_NOW | RTLD_LOCAL);
}

/* Query only our own mappings. The subsequent copy is checked independently
   so an unmap between the two operations cannot cause a raw dereference. */
typedef const void *LPCVOID;
typedef unsigned DWORD;
typedef size_t SIZE_T;
typedef pid_t HANDLE;
#define GetCurrentProcess getpid
enum { MEM_COMMIT = 1, PAGE_GUARD = 2, PAGE_NOACCESS = 4 };
typedef struct {
    void *BaseAddress;
    size_t RegionSize;
    DWORD State, Protect;
} MEMORY_BASIC_INFORMATION;

static size_t VirtualQuery(LPCVOID addr, MEMORY_BASIC_INFORMATION *info, size_t size) {
    if (!addr || size < sizeof(*info)) return 0;
    FILE *maps = fopen("/proc/self/maps", "r");
    if (!maps) return 0;
    char line[1024], access;
    unsigned long first, last;
    uintptr_t p = (uintptr_t)addr;
    size_t result = 0;
    while (fgets(line, sizeof(line), maps)) {
        if (sscanf(line, "%lx-%lx %c", &first, &last, &access) != 3) continue;
        if (first <= p && p < last) {
            *info = (MEMORY_BASIC_INFORMATION){(void *)first, last-first, MEM_COMMIT,
                                               access == 'r' ? 0 : PAGE_NOACCESS};
            result = sizeof(*info);
            break;
        }
    }
    fclose(maps);
    return result;
}

static int ReadProcessMemory(HANDLE pid, const void *src, void *dst, size_t size, size_t *read_out) {
    if (pid != getpid()) return 0;
    /* A kernel copy from our own buffer reports EFAULT for a stale address.
       A fresh pipe and one PIPE_BUF write avoid blocking before the read. */
    int fd[2];
    *read_out = 0;
    if (!size || pipe2(fd, O_CLOEXEC) != 0) return 0;
    if (size > PIPE_BUF) size = PIPE_BUF;
    ssize_t n;
    do n = write(fd[1], src, size); while (n < 0 && errno == EINTR);
    close(fd[1]);
    if (n > 0) {
        ssize_t got;
        do got = read(fd[0], dst, (size_t)n); while (got < 0 && errno == EINTR);
        if (got > 0) *read_out = (size_t)got;
    }
    close(fd[0]);
    return *read_out > 0;
}
#endif
