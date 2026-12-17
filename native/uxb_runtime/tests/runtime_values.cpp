// Run in a private temporary directory. The harness verifies each mode separately.
#include "../uxb_runtime.h"
#include <atomic>
#include <thread>
#include <cassert>
#include <cstdio>
#include <cstring>
#include <string>
#ifdef NDEBUG
#error Runtime contract checks require assertions
#endif

#define RT(name, ...) (std::fprintf(stderr, "@__uxb_rt_" #name "\n"), __uxb_rt_##name(__VA_ARGS__))
static void eq(const char* actual, const char* expected) {
    assert(actual && std::strcmp(actual, expected) == 0);
}

static void numbers() {
    uint64_t bits = 0;
    assert(RT(parse_num, "42", 5, 0, &bits) == 0 && bits == 42);
    assert(RT(parse_status, "abc", 5, 0) != 0);
    assert(RT(parse_i64, "-17", 5, 0) == -17);
    assert(RT(parse_f64, "1.25", 10, 0) == 1.25);
    assert(RT(val_i64, "101") == 101);
    assert(RT(val_f64, "2.5") == 2.5);
    assert(RT(sqrt_i64, 81) == 9 && RT(sqrt_i64, -1) == 0);
    assert(RT(pow_i64, 3, 4) == 81);
    assert(RT(sin_i64, 0) == 0 && RT(cos_i64, 0) == 1);
    assert(RT(tan_i64, 0) == 0 && RT(atn_i64, 0) == 0);
    assert(RT(log_i64, 1) == 0 && RT(exp_i64, 0) == 1);
    assert(RT(assert_i64, -1) == -1);
    RT(randomize, 42);
    auto integer = RT(rnd_i64);
    RT(randomize, 42);
    assert(RT(rnd_i64) == integer);
    RT(randomize_seed, 1, 31);
    double sample = RT(rnd_f64, 0, 0);
    assert(sample >= 0 && sample < 1);
    RT(randomize_seed, 1, 31);
    assert(RT(rnd_f64, 0, 0) == sample);
    auto now = RT(timer_i64);
    double seconds = RT(timer_f64);
    assert(now >= 0 && now < 86401 && seconds >= 0 && seconds < 86401);
    eq(RT(str_i64, -42), "-42");
    eq(RT(str_u64, -1), "18446744073709551615");
    eq(RT(str_f32, 1.25), "1.25");
    eq(RT(str_f64, -1.75), "-1.75");
    eq(RT(hex, 255), "FF");
    eq(RT(oct, 63), "77");
    eq(RT(bin, 10), "1010");
}

static void strings() {
    static const char literal[] = "a\0b";
    const int64_t pair[] = {reinterpret_cast<int64_t>(literal), 3};
    assert(RT(register_string_literals, pair, 1) == 1);
    assert(RT(strlen, literal) == 3);
    const char* owned = nullptr;
    assert(RT(str_store, &owned, literal) == 1);
    assert(RT(strlen, owned) == 3 && std::memcmp(owned, literal, 3) == 0);
    assert(RT(str_store, &owned, owned) == 1);
    auto copy = RT(str_temp, owned);
    assert(RT(str_release, &owned) == 1 && !owned);
    assert(RT(str_release, &owned) == 0 && RT(strlen, copy) == 3);
    eq(RT(str_concat, "one", "two"), "onetwo");
    assert(RT(str_compare, "a", "b") < 0);
    assert(RT(asc, "A") == 65);
    eq(RT(chr, 65), "A");
    eq(RT(left, "abcd", 2), "ab");
    eq(RT(right, "abcd", 2), "cd");
    eq(RT(mid, "abcd", 2, 2), "bc");
    assert(RT(instr, "abcabc", "bc", 3) == 5);
    eq(RT(lcase, "AB"), "ab");
    eq(RT(ucase, "ab"), "AB");
    eq(RT(trim, " ab "), "ab");
    eq(RT(ltrim, " ab "), "ab ");
    eq(RT(rtrim, " ab "), " ab");
    eq(RT(space, 3), "   ");
    eq(RT(string, 3, 65), "AAA");
    eq(RT(string_text, 3, "Z"), "ZZZ");
}

static void memory() {
    int64_t desc[] = {0, 0, -1};
    assert(RT(array_resize, desc, 1, 3, 8) == 3);
    auto* cells = reinterpret_cast<int64_t*>(desc[0]);
    assert(RT(poke_i64, &cells[1], 123) == 123);
    assert(RT(array_resize, desc, 2, 5, (1ULL << 32) | 8) == 4);
    cells = reinterpret_cast<int64_t*>(desc[0]);
    assert(RT(peek_i64, cells) == 123 && cells[3] == 0);
    assert(RT(array_resize, desc, 0, 0, (1ULL << 63) | 8) == 0);
    assert(desc[0] == 0 && desc[2] == -1);
    char buf[8] = {};
    assert(RT(memfill, buf, 'a', 5) == 5);
    assert(RT(memcopy, buf+1, "bc", 2) == 2);
    assert(RT(mem_write_sequence, buf+3, "de", 2) == 2);
    eq(RT(mem_read_sequence, buf, 5), "abcde");
}

static void files() {
    const char* path = "contract.tmp";
    assert(RT(file_open, path, "OUTPUT", 256, 0) == 0);
    assert(RT(file_open, path, "OUTPUT", 255, 0) == 1);
    RT(file_print_begin, 255);
    RT(file_print_text, "one", ",");
    RT(file_print_text, "two", "");
    assert(RT(file_print_end) == 1 && RT(file_close, 255) == 1);
    assert(RT(file_open, path, "INPUT", 1, 0) == 1);
    eq(RT(file_input_line, 1), "one\ttwo");
    assert(RT(file_eof, 1) == -1);
    assert(RT(file_close, 1) == 1 && RT(file_delete, path) == 1);
    assert(RT(file_open, path, "BINARY", 1, 0) == 1);
    assert(RT(file_put, 1, 0, 4, 0x12345678) == 4);
    assert(RT(file_lof, 1) == 4 && RT(file_seek, 1, 0) == 0);
    assert(RT(file_get, 1, -1, 4) == 0x12345678);
    assert(RT(file_close, 1) == 1 && RT(file_delete, path) == 1);
    std::fprintf(stderr, "@uxb_text_file_write\n");
    assert(uxb_text_file_write(path, "hello") == 1);
    assert(RT(file_open, path, "INPUT", 2, 0) == 1);
    eq(RT(file_input_line, 2), "hello");
    assert(RT(file_close, 2) == 1 && RT(file_delete, path) == 1);
}

static void collections() {
    int64_t out = 0;
    const char* key = nullptr;
    auto list = RT(list_new);
    assert(list && RT(list_add, list, 1, 9) == 1);
    assert(RT(list_len, list) == 1 && RT(list_set, list, 0, 1, 11) == 1);
    assert(RT(list_get, list, 0, &out) == 1 && out == 11);
    assert(RT(list_remove, list, 0) == 1 && RT(list_get, list, 0, &out) == 0);
    RT(list_add, list, 1, 77);
    RT(list_clear, list);
    assert(RT(list_len, list) == 0);
    auto dict = RT(dict_new);
    assert(dict && RT(dict_set, dict, "k", 1, 7) == 1);
    assert(RT(dict_has, dict, "k") == -1 && RT(dict_len, dict) == 1);
    assert(RT(dict_get, dict, "k", &out) == 1 && out == 7);
    assert(RT(dict_key_at, dict, 0, &key) == 1);
    eq(key, "k");
    RT(dict_set, dict, "k", 1, 8);
    assert(RT(dict_value_at, dict, 0, &out) == 1 && out == 8);
    RT(dict_clear, dict);
    assert(RT(dict_len, dict) == 0);
    auto set = RT(set_new);
    assert(set && RT(set_add, set, "one") == 1);
    RT(set_add, set, "one");
    assert(RT(set_len, set) == 1 && RT(set_has, set, "one") == -1);
    assert(RT(set_member_at, set, 0, &key) == 1);
    eq(key, "one");
    assert(RT(set_remove, set, "one") == 1 && RT(set_has, set, "one") == 0);
    RT(set_add, set, "two");
    RT(set_clear, set);
    assert(RT(set_len, set) == 0);
    RT(data_append, "alpha", 42);
    RT(data_append, "beta", 93);
    RT(data_restore, "beta");
    assert(RT(data_read) == 93);
    RT(data_restore, "");
    assert(RT(data_read) == 42);
}

static void iteration() {
    struct Row { int64_t id; const char *title, *tag; };
    Row item{42, nullptr, "tag"};
    RT(str_store, &item.title, "old");
    int64_t named[] = {reinterpret_cast<int64_t>(&item), 0, 0};
    auto capture = [&](const char* kind) {
        return RT(host_call4, "ITER_CREATE", reinterpret_cast<int64_t>(named),
                  reinterpret_cast<int64_t>(kind), reinterpret_cast<int64_t>("SNAPSHOT"));
    };
    assert(!capture("ARRAY:ROW:24:17"));
    assert(!capture("ARRAY:ROW:24:8,9"));
    auto owner = capture("ARRAY:ROW:24:8,16");
    assert(owner);
    RT(str_release, &item.title);
    item.tag = "new";
    assert(RT(host_call4, "ITER_NEXT", owner, 0, 0) == 42);
    eq(reinterpret_cast<const char*>(RT(iter_field, 8, 8)), "old");
    eq(reinterpret_cast<const char*>(RT(iter_field, 16, 8)), "tag");
    RT(host_call4, "ITER_CLOSE", owner, 0, 0);

    int64_t row[] = {7, 11};
    int64_t desc[] = {reinterpret_cast<int64_t>(row), 1, 1};
    auto iterator = [&](const char* policy) {
        return RT(host_call4, "ITER_CREATE", reinterpret_cast<int64_t>(desc),
                  reinterpret_cast<int64_t>("ARRAY:PAIR:16"), reinterpret_cast<int64_t>(policy));
    };
    auto snapshot = iterator("SNAPSHOT");
    auto live = iterator("LIVE");
    assert(snapshot && live);
    row[0] = 17;
    row[1] = 23;
    assert(RT(host_call4, "ITER_NEXT", snapshot, 0, 0) == 7);
    assert(RT(iter_field, 8, 8) == 11);
    assert(RT(iter_field, 9, 8) == 0);
    RT(host_call4, "ITER_CLOSE", snapshot, 0, 0);
    assert(RT(iter_field, 8, 8) == 0);
    assert(RT(host_call4, "ITER_NEXT", live, 0, 0) == 17);
    assert(RT(iter_field, 8, 8) == 23);
    RT(host_call4, "ITER_NEXT", live, 0, 0);
    assert(RT(host_call4, "ITER_HASVALUE", live, 0, 0) == 0);
    assert(RT(iter_field, 8, 8) == 0);
    RT(host_call4, "ITER_CLOSE", live, 0, 0);

    int64_t wide[] = {1, 2, 3, 4, 5, 6};
    desc[0] = reinterpret_cast<int64_t>(wide);
    desc[2] = 2;
    auto wide_iter = [&](const char* policy) {
        return RT(host_call4, "ITER_CREATE", reinterpret_cast<int64_t>(desc),
                  reinterpret_cast<int64_t>("ARRAY:TRIPLE:24"), reinterpret_cast<int64_t>(policy));
    };
    snapshot = wide_iter("SNAPSHOT");
    live = wide_iter("LIVE");
    assert(snapshot && live);
    wide[5] = 77;
    for (auto h : {snapshot, live}) {
        assert(RT(host_call4, "ITER_NEXT", h, 0, 0) == 1);
        assert(RT(iter_field, 16, 8) == 3);
        assert(RT(host_call4, "ITER_NEXT", h, 0, 0) == 4);
        assert(RT(iter_field, 16, 8) == (h == snapshot ? 6 : 77));
        assert(RT(iter_field, 17, 8) == 0);
        RT(host_call4, "ITER_CLOSE", h, 0, 0);
    }
}

static void locks() {
    const auto mark = RT(lock_mark);
    int64_t mutex = RT(mutex_new);
    assert(mutex > 0);
    RT(sync_enter, &mutex, 1, "m", 1);
    assert(RT(lock_mark) == mark+1);
    RT(lock_release_to, mark);
    assert(RT(lock_mark) == mark);
    RT(sync_enter, &mutex, 1, "m", 0);
    RT(sync_leave, &mutex, 1, 0);
}

static void exceptions() {
    assert(RT(exc_active) == 0);
    RT(exc_set_active, 1);
    assert(RT(exc_active) == 1);
    RT(exc_set_value, 73, 0);
    RT(exc_info_set, 0, 13, 0);
    assert(RT(exc_info_get, 0) == 13);
    RT(exc_info_set, 1, reinterpret_cast<int64_t>("detail"), 1);
    eq(RT(exc_info_get_text, 1), "detail");
    auto mark = RT(exc_value_mark);
    auto saved = RT(exc_value_save);
    RT(exc_set_value, 12, 0);
    RT(exc_value_save_into, &saved);
    assert(RT(exc_value_mark) == mark+2);
    RT(exc_value_discard_to, mark+1);
    RT(exc_value_restore, saved);
    assert(RT(exc_value_mark) == mark);
    assert(RT(exc_uncaught, 0) == 1 && RT(exc_active) == 0);
}

static void console() {
    assert(RT(input_i64) == 42);
    assert(RT(getkey_i64) == 'X');
    assert(RT(inkey_i64) == 0);
    RT(cls);
    RT(color, 7, 0);
    RT(locate, 2, 3);
    assert(RT(csrlin) == 2 && RT(pos) == 3);
    RT(print_cstr, "value=");
    RT(print_i64, -5);
    RT(print_separator, 1);
    RT(print_f32, 1.25);
    RT(print_separator, 1);
    RT(print_f64, 2.5);
    RT(print_separator, 1);
    auto r = RT(host_call4, "RATIONAL.FROM_PAIR", 4, 6, 0);
    RT(print_rational, r);
    RT(host_call4, "RATIONAL.DROP", r, 0, 0);
    RT(print_newline);
    assert(RT(host_call, "ITER_HASVALUE") == 0);
    RT(program_end);
}

static std::atomic<bool> ready{false}, resume_task{false};
static int64_t UXB_RT_CDECL task_body(void* block) {
    int64_t input;
    std::memcpy(&input, static_cast<char*>(block)+8, sizeof(input));
    if (input == -1) return RT(task_fail_i64, 17);
    if (input == -2) return RT(task_fail_cstr, "bad input");
    if (input == -3) {
        auto depth = RT(task_cancel_defer_enter);
        ready.store(true);
        while (!resume_task.load()) std::this_thread::yield();
        assert(RT(task_cancel_point) == 0);
        RT(task_cancel_defer_restore, depth);
        assert(RT(task_cancel_point) == 1);
        return 0;
    }
    input *= 2;
    std::memcpy(block, &input, sizeof(input));
    return 0;
}

static void tasks() {
    RT(task_set_workers, 2);
    assert(RT(task_worker_count) == 2);
    auto spawn = [](int64_t arg) {
        int64_t block[] = {0, arg};
        return RT(task_spawn, reinterpret_cast<void*>(&task_body), block, sizeof(block), "twice", 1, 0);
    };
    auto group = RT(task_group_create);
    auto first = spawn(21), second = spawn(31);
    RT(task_group_add, group, first);
    RT(task_group_add, group, second);
    RT(task_group_join, group);
    assert(RT(task_join, first) == 42 && RT(task_result, second) == 62);
    eq(RT(task_status, first), "DONE");
    eq(RT(task_error, first), "");
    for (int n : {-1, -2}) {
        auto error = spawn(n);
        RT(task_wait, error);
        eq(RT(task_status, error), "ERROR");
        eq(RT(task_error, error), n == -1 ? "native: uncaught THROW 17" : "native: uncaught THROW bad input");
    }
    auto pending = spawn(-3);
    while (!ready.load()) std::this_thread::yield();
    RT(task_cancel, pending);
    resume_task.store(true);
    RT(task_wait, pending);
    eq(RT(task_status, pending), "CANCELLED");
    eq(RT(task_error, pending), "CANCELLED");
    assert(RT(task_shutdown, 1) == 0);
}

int main(int argc, char** argv) {
    assert(argc == 2);
    std::string mode = argv[1];
    if (mode == "numbers") numbers();
    else if (mode == "strings") strings();
    else if (mode == "memory") memory();
    else if (mode == "files") files();
    else if (mode == "collections") collections();
    else if (mode == "iteration") iteration();
    else if (mode == "locks") locks();
    else if (mode == "exceptions") exceptions();
    else if (mode == "console") console();
    else if (mode == "fatal") RT(runtime_error_exit, "expected error");
    else if (mode == "tasks") tasks();
    else return 2;
}
