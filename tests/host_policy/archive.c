#include <assert.h>
#include <direct.h>
#define UXARCHIVE_ENTRY_BYTES 16
#define UXARCHIVE_TOTAL_BYTES 20
#define UXARCHIVE_ENTRIES 2
#include "../../runtime_ext/uxarchive/uxarchive.c"

static void pack(int count, int size) {
    struct archive *w = archive_write_new();
    assert(archive_write_set_format_zip(w) == ARCHIVE_OK);
    assert(archive_write_open_filename(w, "sample.zip") == ARCHIVE_OK);
    for (int i = 0; i < count; i++) {
        struct archive_entry *entry = archive_entry_new();
        char name[] = "a.txt";
        name[0] += i;
        archive_entry_set_pathname(entry, name);
        archive_entry_set_filetype(entry, AE_IFREG);
        archive_entry_set_perm(entry, 0644);
        archive_entry_set_size(entry, size);
        assert(archive_write_header(w, entry) == ARCHIVE_OK);
        assert(archive_write_data(w, "01234567890123456", size) == size);
        archive_entry_free(entry);
    }
    assert(archive_write_free(w) == ARCHIVE_OK);
}

int main(void) {
    assert(_mkdir("out") == 0);
    pack(2, 10);
    assert(uxarchive_extract_all("sample.zip", "out") == 2);
    assert(!remove("out/a.txt") && !remove("out/b.txt"));
    for (int i = 0; i < 3; ++i) {
        pack(i+1, i == 0 ? 17 : i == 1 ? 11 : 1);
        assert(uxarchive_extract_all("sample.zip", "out") == -1);
        assert(strstr(uxarchive_error(), "budget"));
        assert(GetFileAttributesA("out/a.txt") == INVALID_FILE_ATTRIBUTES);
    }
    puts("180 PASS");
}
