#include <assert.h>
#define UXFFI_SQLITE_QUOTA 2
#include "../../runtime_ext/uxffi/uxffi.c"

static uint64_t call(const char *name, int kind, int argc, uint64_t first, int ok) {
    int kinds[] = {UXFFI_PTR, UXFFI_STRPTR};
    uint64_t args[] = {first, (uintptr_t)"SELECT 1"};
    double nums[2] = {0};
    uint64_t result = 0;
    char err[256];
    int rc = uxffi_invoke10("uxsqlite.dll", name, kind, argc, kinds, args, nums,
                            &result, NULL, err, sizeof err);
    if (rc != ok) fprintf(stderr, "%s rc=%d %s\n", name, rc, err);
    assert(rc == ok);
    return result;
}
int main(void) {
    uint64_t db = call("uxsqlite_open_memory", UXFFI_PTR, 0, 0, 1);
    assert(db);
    for (int i = 0; i < 65536; ++i) {
        uint64_t stmt = call("uxsqlite_prepare", UXFFI_PTR, 2, db, 1);
        assert(stmt && call("uxsqlite_step", UXFFI_I32, 1, stmt, 1) == 100);
        call("uxsqlite_prepare", UXFFI_PTR, 2, db, 0);
        call("uxsqlite_stmt_finalize", UXFFI_VOID, 1, stmt, 1);
        assert(!uxffi_release_handle(stmt));
    }
    uint64_t stmt = call("uxsqlite_prepare", UXFFI_PTR, 2, db, 1);
    call("uxsqlite_close", UXFFI_VOID, 1, db, 1);
    assert(!uxffi_release_handle(stmt) && !g_sqlite_count);
    db = call("uxsqlite_open_memory", UXFFI_PTR, 0, 0, 1);
    call("uxsqlite_prepare", UXFFI_PTR, 2, db, 1);
    uxffi_clear_handles();
    assert(!g_sqlite_count);
    uxffi_shutdown();
    puts("184 PASS");
}
