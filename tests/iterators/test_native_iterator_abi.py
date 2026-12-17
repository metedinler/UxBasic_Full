"""Direct K4 native runtime ABI probe (positive and negative paths)."""
from ctypes import CDLL, c_char_p, c_int64, c_void_p, cast
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[2]
dll = (root / "linux" / "out" / "lib" / "libuxb_runtime.so" if sys.platform.startswith("linux")
       else root / "bin" / "uxb_runtime.dll")
if not dll.is_file():
    raise SystemExit(f"K4_FAIL: runtime library missing: {dll}")
rt = CDLL(str(dll))
I64 = c_int64
rt.__uxb_rt_list_new.restype = I64
rt.__uxb_rt_list_add.argtypes = [I64, I64, I64]
rt.__uxb_rt_list_add.restype = I64
rt.__uxb_rt_dict_new.restype = I64
rt.__uxb_rt_dict_set.argtypes = [I64, I64, I64, I64]
rt.__uxb_rt_dict_set.restype = I64
rt.__uxb_rt_host_call4.argtypes = [c_char_p, I64, I64, I64]
rt.__uxb_rt_host_call4.restype = I64

source = rt.__uxb_rt_list_new()
assert source > 0
assert rt.__uxb_rt_list_add(source, 1, 17) != 0
assert rt.__uxb_rt_list_add(source, 1, 29) != 0
kind = c_char_p(b"LIST")
policy = c_char_p(b"SNAPSHOT")
kind_ptr = I64(cast(kind, c_void_p).value)
policy_ptr = I64(cast(policy, c_void_p).value)
create = rt.__uxb_rt_host_call4(b"ITER_CREATE", source, kind_ptr, policy_ptr)
assert create > 0
assert rt.__uxb_rt_host_call4(b"ITER_NEXT", create, 0, 0) == 17
assert rt.__uxb_rt_host_call4(b"ITER_HASVALUE", create, 0, 0) == -1
assert rt.__uxb_rt_host_call4(b"ITER_NEXT", create, 0, 0) == 29
assert rt.__uxb_rt_host_call4(b"ITER_NEXT", create, 0, 0) == 0
assert rt.__uxb_rt_host_call4(b"ITER_HASVALUE", create, 0, 0) == 0
assert rt.__uxb_rt_host_call4(b"ITER_CLOSE", create, 0, 0) == 0
assert rt.__uxb_rt_host_call4(b"ITER_CLOSE", create, 0, 0) == 0
bad_kind = c_char_p(b"OBJECT")
bad_ptr = I64(cast(bad_kind, c_void_p).value)
assert rt.__uxb_rt_host_call4(b"ITER_CREATE", source, bad_ptr, policy_ptr) == 0

# K9 ARRAY descriptor lane: [data, lower, upper] and explicit element ABI.
data = (c_int64 * 2)(41, 59)
descriptor = (c_int64 * 3)(cast(data, c_void_p).value, 0, 1)
array_kind = c_char_p(b"ARRAY:I64:8")
array_kind_ptr = I64(cast(array_kind, c_void_p).value)
array_desc_ptr = I64(cast(descriptor, c_void_p).value)
array_it = rt.__uxb_rt_host_call4(b"ITER_CREATE", array_desc_ptr, array_kind_ptr, policy_ptr)
assert array_it > 0
assert rt.__uxb_rt_host_call4(b"ITER_NEXT", array_it, 0, 0) == 41
assert rt.__uxb_rt_host_call4(b"ITER_NEXT", array_it, 0, 0) == 59
assert rt.__uxb_rt_host_call4(b"ITER_NEXT", array_it, 0, 0) == 0
assert rt.__uxb_rt_host_call4(b"ITER_HASVALUE", array_it, 0, 0) == 0
assert rt.__uxb_rt_host_call4(b"ITER_CLOSE", array_it, 0, 0) == 0

# DICT auxiliary lane: NEXT returns the key and ITER_AUX returns the matching
# value from the same cursor position.
dict_source = rt.__uxb_rt_dict_new()
dict_key = c_char_p(b"k")
dict_key_ptr = I64(cast(dict_key, c_void_p).value)
assert rt.__uxb_rt_dict_set(dict_source, dict_key_ptr, 1, 73) != 0
dict_kind = c_char_p(b"DICT")
dict_it = rt.__uxb_rt_host_call4(b"ITER_CREATE", dict_source, I64(cast(dict_kind, c_void_p).value), policy_ptr)
assert dict_it > 0
dict_key_out = rt.__uxb_rt_host_call4(b"ITER_NEXT", dict_it, 0, 0)
assert cast(c_void_p(dict_key_out), c_char_p).value == b"k"
assert rt.__uxb_rt_host_call4(b"ITER_AUX", dict_it, 0, 0) == 73
assert rt.__uxb_rt_host_call4(b"ITER_CLOSE", dict_it, 0, 0) == 0
print("K4/K9 native iterator ABI: PASS")
