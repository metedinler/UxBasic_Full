#include "../../runtime_ext/uxdataset/uxdataset.h"
#include <assert.h>
#include <limits.h>

int main(void) {
    assert(!uxdataset_create(65536, 65536, 1));
    assert(!uxdataset_create(1, INT_MAX, 1));
    void *ds = uxdataset_create(3, 1, 0);
    assert(ds);
    uxdataset_set_x(ds, 2, 0, 42);
    void *a = uxdataset_batch_create(ds, 2, 0, 1);
    void *b = uxdataset_batch_create(ds, INT_MAX, 0, 1);
    assert(a && b);
    uxdataset_free(ds);
    assert(uxdataset_batch_next(a));
    assert(uxdataset_batch_next(a));
    assert(uxdataset_batch_get_x(a, 0, 0) == 42);
    uxdataset_batch_free(a);
    assert(uxdataset_batch_next(b));
    assert(uxdataset_batch_get_x(b, 2, 0) == 42);
    uxdataset_batch_free(b);
    return 0;
}
