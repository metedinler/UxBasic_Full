#include "../cbase_common/uxb_cbase.h"
#include <archive.h>
#include <archive_entry.h>
#include <stdlib.h>
#include <string.h>
#include <stdio.h>
#include <ctype.h>

static UXB_THREAD_LOCAL char g_error[1024];

static int unsafe_path(const char *path) {
    const char *p;
    const char *start;
    size_t len;
    if (!path || !*path) return 1;
    if (path[0] == '/' || path[0] == '\\') return 1;
    if (isalpha((unsigned char)path[0]) && path[1] == ':') return 1;

    p = path;
    while (*p) {
        while (*p == '/' || *p == '\\') p++;
        start = p;
        while (*p && *p != '/' && *p != '\\') p++;
        len = (size_t)(p - start);
        if (len == 2 && start[0] == '.' && start[1] == '.') return 1;
    }
    return 0;
}

static char *join_path(const char *root, const char *entry) {
    size_t a = strlen(root);
    size_t b = strlen(entry);
    char *out = (char *)malloc(a + b + 2);
    if (!out) return NULL;
    memcpy(out, root, a);
    if (a && root[a - 1] != '/' && root[a - 1] != '\\') {
        out[a++] = '/';
    }
    memcpy(out + a, entry, b + 1);
    return out;
}

UXB_EXPORT const char *UXB_CALL uxarchive_version(void) {
    return archive_version_string();
}

#ifndef UXARCHIVE_MAX_ENTRIES
#define UXARCHIVE_MAX_ENTRIES 4096
#endif
#ifndef UXARCHIVE_MAX_BYTES
#define UXARCHIVE_MAX_BYTES (256u * 1024u * 1024u)
#endif
#ifndef UXARCHIVE_MAX_MS
#define UXARCHIVE_MAX_MS 30000
#endif

#ifdef _WIN32
#include <windows.h>
static uint64_t now_ms(void) { return GetTickCount64(); }
#else
#include <time.h>
static uint64_t now_ms(void) {
    struct timespec ts;
    if (clock_gettime(CLOCK_MONOTONIC, &ts)) return UINT64_MAX;
    return (uint64_t)ts.tv_sec * 1000 + ts.tv_nsec / 1000000;
}
#endif

static int expired(uint64_t start) {
    const uint64_t budget = UXARCHIVE_MAX_MS;
    if (start != UINT64_MAX && now_ms() - start < budget) return 0;
    snprintf(g_error, sizeof(g_error), "archive time limit exceeded");
    return 1;
}

static void archive_failure(struct archive *a) {
    const char *message = archive_error_string(a);
    snprintf(g_error, sizeof(g_error), "%s", message ? message : "archive operation failed");
}

static int64_t process_archive(const char *path, const char *destination) {
    struct archive *reader = NULL, *disk = NULL;
    struct archive_entry *entry;
    int64_t count = 0, result = -1;
    uint64_t remaining = UXARCHIVE_MAX_BYTES;
    uint64_t start = now_ms();
    int rc;
    if (!path || !(reader = archive_read_new())) {
        snprintf(g_error, sizeof(g_error), "cannot initialize archive reader");
        return -1;
    }
    archive_read_support_filter_all(reader);
    archive_read_support_format_all(reader);
    if (archive_read_open_filename(reader, path, 10240) != ARCHIVE_OK) goto read_error;
    if (destination) {
        disk = archive_write_disk_new();
        if (!disk) {
            snprintf(g_error, sizeof(g_error), "cannot initialize archive writer");
            goto done;
        }
        if (archive_write_disk_set_options(disk, ARCHIVE_EXTRACT_TIME | ARCHIVE_EXTRACT_PERM |
                ARCHIVE_EXTRACT_SECURE_NODOTDOT | ARCHIVE_EXTRACT_SECURE_SYMLINKS) != ARCHIVE_OK)
            goto write_error;
    }
    while (!expired(start)) {
        const char *name;
        char *target;
        uint64_t extent = 0;
        rc = archive_read_next_header(reader, &entry);
        if (expired(start)) goto done;
        if (rc == ARCHIVE_EOF) {
            if (disk && archive_write_close(disk) != ARCHIVE_OK) goto write_error;
            if (expired(start)) goto done;
            result = count;
            g_error[0] = 0;
            goto done;
        }
        if (rc != ARCHIVE_OK) goto read_error;
        if (count >= UXARCHIVE_MAX_ENTRIES) {
            snprintf(g_error, sizeof(g_error), "archive entry limit exceeded");
            goto done;
        }
        count++;
        if (!disk) {
            if (archive_read_data_skip(reader) != ARCHIVE_OK) goto read_error;
            continue;
        }
        name = archive_entry_pathname(entry);
        if (unsafe_path(name) || archive_entry_hardlink(entry) || archive_entry_symlink(entry) ||
            (archive_entry_filetype(entry) != AE_IFREG && archive_entry_filetype(entry) != AE_IFDIR)) {
            snprintf(g_error, sizeof(g_error), "unsafe archive entry rejected");
            goto done;
        }
        if (archive_entry_size_is_set(entry)) {
            extent = (uint64_t)archive_entry_size(entry);
            if (extent > remaining) goto size_error;
        }
        target = join_path(destination, name);
        if (!target) {
            snprintf(g_error, sizeof(g_error), "out of memory");
            goto done;
        }
        archive_entry_set_pathname(entry, target);
        free(target);
        if (archive_write_header(disk, entry) != ARCHIVE_OK) goto write_error;
        for (;;) {
            const void *data;
            size_t bytes;
            int64_t offset;
            if (expired(start)) goto done;
            rc = archive_read_data_block(reader, &data, &bytes, &offset);
            if (rc == ARCHIVE_EOF) break;
            if (rc != ARCHIVE_OK) goto read_error;
            if (offset < 0 || (uint64_t)offset > remaining || bytes > remaining - offset)
                goto size_error;
            if ((uint64_t)offset + bytes > extent) extent = (uint64_t)offset + bytes;
            if (expired(start)) goto done;
            if (archive_write_data_block(disk, data, bytes, offset) != ARCHIVE_OK) goto write_error;
        }
        remaining -= extent;
        if (archive_write_finish_entry(disk) != ARCHIVE_OK) goto write_error;
    }
    goto done;
size_error:
    snprintf(g_error, sizeof(g_error), "archive output limit exceeded");
    goto done;
read_error:
    archive_failure(reader);
    goto done;
write_error:
    archive_failure(disk);
done:
    if (disk) archive_write_free(disk);
    archive_read_free(reader);
    return result;
}

UXB_EXPORT int64_t UXB_CALL uxarchive_count(const char *archive_path) {
    return process_archive(archive_path, NULL);
}

UXB_EXPORT int64_t UXB_CALL uxarchive_extract_all(
    const char *archive_path, const char *destination
) {
    if (!destination || !*destination) {
        snprintf(g_error, sizeof(g_error), "missing destination");
        return -1;
    }
    return process_archive(archive_path, destination);
}

UXB_EXPORT const char *UXB_CALL uxarchive_error(void) {
    return g_error;
}
