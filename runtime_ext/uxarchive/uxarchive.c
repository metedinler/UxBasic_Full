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
        out[a++] = '\\';
    }
    memcpy(out + a, entry, b + 1);
    return out;
}

UXB_EXPORT const char *UXB_CALL uxarchive_version(void) {
    return archive_version_string();
}

UXB_EXPORT int64_t UXB_CALL uxarchive_count(const char *archive_path) {
    struct archive *a;
    struct archive_entry *entry;
    int64_t count = 0;
    int rc;
    if (!archive_path) return -1;
    a = archive_read_new();
    archive_read_support_filter_all(a);
    archive_read_support_format_all(a);
    rc = archive_read_open_filename(a, archive_path, 10240);
    if (rc != ARCHIVE_OK) {
        snprintf(g_error, sizeof(g_error), "%s", archive_error_string(a));
        archive_read_free(a);
        return -1;
    }
    while ((rc = archive_read_next_header(a, &entry)) == ARCHIVE_OK) {
        count++;
        archive_read_data_skip(a);
    }
    if (rc != ARCHIVE_EOF) {
        snprintf(g_error, sizeof(g_error), "%s", archive_error_string(a));
        count = -1;
    } else {
        g_error[0] = '\0';
    }
    archive_read_close(a);
    archive_read_free(a);
    return count;
}

#ifndef UXARCHIVE_ENTRY_BYTES
#define UXARCHIVE_ENTRY_BYTES (128ULL << 20)
#endif
#ifndef UXARCHIVE_TOTAL_BYTES
#define UXARCHIVE_TOTAL_BYTES (512ULL << 20)
#endif
#ifndef UXARCHIVE_ENTRIES
#define UXARCHIVE_ENTRIES 10000
#endif
#define UXARCHIVE_RESERVE (64ULL << 20)
#define UXARCHIVE_TIME_MS 60000
#define UXARCHIVE_RATIO 256ULL

#ifdef _WIN32
#include <windows.h>
static uint64_t now_ms(void) { return GetTickCount64(); }
static int enough_space(const char *dir, uint64_t need) {
    ULARGE_INTEGER available;
    return GetDiskFreeSpaceExA(dir, &available, NULL, NULL) &&
           available.QuadPart >= need + UXARCHIVE_RESERVE;
}
#else
#include <time.h>
#include <sys/statvfs.h>
static uint64_t now_ms(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (uint64_t)ts.tv_sec * 1000 + ts.tv_nsec / 1000000;
}
static int enough_space(const char *dir, uint64_t need) {
    struct statvfs st;
    return !statvfs(dir, &st) && st.f_frsize &&
           st.f_bavail > (need + UXARCHIVE_RESERVE) / st.f_frsize;
}
#endif

/* Check both declared lengths and actual block ends, including sparse holes.
   No existing file is replaced, so cleanup can remove only this operation's files. */
UXB_EXPORT int64_t UXB_CALL uxarchive_extract_all(
    const char *archive_path, const char *destination
) {
    uint64_t start = now_ms(), total = 0, budget = UXARCHIVE_TOTAL_BYTES;
    struct archive *a = NULL, *disk = NULL;
    struct archive_entry *entry;
    char **created = NULL;
    int count = 0, files = 0, rc, success = 0;
    const char *failure = "archive extraction failed";
    if (!archive_path || !destination || !*destination) return -1;
    FILE *input = fopen(archive_path, "rb");
    if (!input) return -1;
    long length = fseek(input, 0, SEEK_END) ? -1 : ftell(input);
    fclose(input);
    if (length <= 0) return -1;
    if ((uint64_t)length <= budget / UXARCHIVE_RATIO)
        budget = (uint64_t)length * UXARCHIVE_RATIO;
    created = calloc(UXARCHIVE_ENTRIES, sizeof(*created));
    a = archive_read_new();
    disk = archive_write_disk_new();
    if (!created || !a || !disk) goto done;
    archive_read_support_filter_all(a);
    archive_read_support_format_all(a);
    if (archive_write_disk_set_options(disk, ARCHIVE_EXTRACT_TIME |
        ARCHIVE_EXTRACT_SECURE_NODOTDOT | ARCHIVE_EXTRACT_SECURE_SYMLINKS |
        ARCHIVE_EXTRACT_NO_OVERWRITE) != ARCHIVE_OK) goto done;
    if (archive_read_open_filename(a, archive_path, 10240) != ARCHIVE_OK) goto done;
    while ((rc = archive_read_next_header(a, &entry)) == ARCHIVE_OK) {
        const char *name = archive_entry_pathname(entry);
        int directory = archive_entry_filetype(entry) == AE_IFDIR;
        int64_t declared = archive_entry_size(entry);
        uint64_t used = 0;
        failure = "unsafe archive entry";
        if (unsafe_path(name) || strchr(name, ':') || archive_entry_symlink(entry) ||
            archive_entry_hardlink(entry) || (!directory && archive_entry_filetype(entry) != AE_IFREG)) goto done;
        failure = "archive extraction budget exceeded";
        if (++count > UXARCHIVE_ENTRIES || now_ms() - start >= UXARCHIVE_TIME_MS ||
            declared < 0 || (uint64_t)declared > UXARCHIVE_ENTRY_BYTES ||
            (uint64_t)declared > budget - total || !enough_space(destination, declared)) goto done;
        char *target = join_path(destination, name);
        failure = "archive output unavailable";
        if (!target) goto done;
        archive_entry_set_pathname(entry, target);
        if (!directory) {
            FILE *existing = fopen(target, "rb");
            if (existing) { fclose(existing); free(target); goto done; }
        }
        rc = archive_write_header(disk, entry);
        if (rc != ARCHIVE_OK) { free(target); goto done; }
        if (directory) free(target);
        else created[files++] = target;
        for (;;) {
            const void *data;
            size_t size;
            la_int64_t offset;
            rc = archive_read_data_block(a, &data, &size, &offset);
            if (rc == ARCHIVE_EOF) break;
            failure = "archive data invalid";
            if (rc != ARCHIVE_OK || offset < 0 || (uint64_t)offset < used) goto done;
            failure = "archive extraction budget exceeded";
            if ((uint64_t)offset > UXARCHIVE_ENTRY_BYTES || size > UXARCHIVE_ENTRY_BYTES - offset ||
                offset + size > budget - total || now_ms() - start >= UXARCHIVE_TIME_MS ||
                !enough_space(destination, offset + size - used)) goto done;
            used = offset + size;
            failure = "archive write failed";
            if (archive_write_data_block(disk, data, size, offset) != ARCHIVE_OK) goto done;
        }
        if (archive_write_finish_entry(disk) != ARCHIVE_OK) goto done;
        total += used > (uint64_t)declared ? used : (uint64_t)declared;
    }
    success = rc == ARCHIVE_EOF && now_ms() - start < UXARCHIVE_TIME_MS;
done:
    if (disk && archive_write_free(disk) != ARCHIVE_OK) success = 0;
    if (a) archive_read_free(a);
    while (files) {
        char *file = created[--files];
        if (!success) remove(file);
        free(file);
    }
    free(created);
    snprintf(g_error, sizeof(g_error), "%s", success ? "" : failure);
    return success ? count : -1;
}

UXB_EXPORT const char *UXB_CALL uxarchive_error(void) {
    return g_error;
}
