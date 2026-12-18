#include "uxb_runtime.h"
#include "uxb_runtime_state.h"
#include "uxb_runtime_print.h"
#include "uxb_runtime_text.h"
#include "grapheme_data.h"

#include <algorithm>
#include <array>
#include <charconv>
#include <chrono>
#include <cctype>
#include <cmath>
#include <cstdio>
#include <climits>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <iomanip>
#include <iostream>
#include <limits>
#include <memory>
#include <mutex>
#include <new>
#include <random>
#include <sstream>
#include <string>
#include <unordered_map>
#include <vector>

#if defined(_WIN32)
#include <conio.h>
#include <fcntl.h>
#include <io.h>
#include <windows.h>
#endif

namespace {

// S-776 (2026-12-12): one PRINT byte contract across engines -- the bytes of the printed text go out
// unchanged (CHR(10) stays one LF), PRINT's own line end is the platform newline (CRLF on Windows, as the
// AST interpreter writes it). stdout used to be in CRT text mode, which turned every LF -- also the ones
// inside the text -- into CRLF ("a"+CHR(13)+CHR(10)+"b" came out as a CR CR LF b).
void ensure_stdout_binary() {
#if defined(_WIN32)
    static const int once = (std::fflush(stdout), _setmode(_fileno(stdout), _O_BINARY));
    (void)once;
#endif
}
#if defined(_WIN32)
constexpr const char* kPrintNewline = "\r\n";
#else
constexpr const char* kPrintNewline = "\n";
#endif

thread_local std::array<std::string, 32> text_ring;
thread_local std::size_t text_ring_index = 0;
std::mutex file_mutex;
std::unordered_map<int64_t, std::FILE*> files;
// One-based byte positions for BINARY, one-based record numbers for RANDOM.
// Accessed under file_mutex. A zero stride denotes a byte-addressed channel.
int64_t record_width[256] = {};

bool seek_record(std::FILE* file, int64_t channel, int64_t position) {
    if (position == -1) return true;
    const auto stride = std::max<int64_t>(1, record_width[channel]);
    if (position < 1 || position - 1 > LONG_MAX / stride) return false;
    return std::fseek(file, static_cast<long>((position - 1) * stride), SEEK_SET) == 0;
}

int64_t transfer_width(int64_t channel, int64_t bytes) {
    const auto width = record_width[channel];
    if (bytes == 0) bytes = width ? width : 4;
    if (width && (bytes != width || bytes == 3)) return 0;
    return bytes > 0 && bytes <= 4 ? bytes : 0;
}
std::mutex random_mutex;
std::mt19937_64 random_engine{0x55584241534943ULL};

// R2-A1 native RATIONAL provider.  The x64 ABI carries an opaque int64 handle;
// values remain exact signed numerator/denominator pairs in this process-local
// table.  Handle 0 is reserved as invalid, so a missing provider value cannot
// silently become a valid zero.
struct UxbRational { __int128 num; __int128 den; };
std::mutex rational_mutex;
std::unordered_map<int64_t, UxbRational> rationals;
int64_t next_rational_handle = 1;

__int128 rational_abs(__int128 v) { return v < 0 ? -v : v; }
__int128 rational_gcd(__int128 a, __int128 b) {
    a = rational_abs(a); b = rational_abs(b);
    while (b != 0) { __int128 t = a % b; a = b; b = t; }
    return a == 0 ? 1 : a;
}
UxbRational rational_norm(__int128 n, __int128 d) {
    if (d == 0) return {0, 0};
    if (d < 0) { n = -n; d = -d; }
    __int128 g = rational_gcd(n, d);
    return {n / g, d / g};
}
int64_t rational_new(__int128 n, __int128 d) {
    UxbRational r = rational_norm(n, d);
    if (r.den == 0) return 0;
    std::lock_guard<std::mutex> lock(rational_mutex);
    int64_t h = next_rational_handle++;
    if (h == 0) h = next_rational_handle++;
    rationals[h] = r;
    return h;
}
bool rational_get(int64_t h, UxbRational& out) {
    std::lock_guard<std::mutex> lock(rational_mutex);
    auto it = rationals.find(h);
    if (it == rationals.end()) return false;
    out = it->second; return true;
}

// R2 DATA/READ/RESTORE native stream.  The compiler emits one append per
// DATA item, so the runtime can preserve source order while labels record the
// first item of each labelled DATA statement.
thread_local std::vector<int64_t> data_items;
thread_local std::unordered_map<std::string, std::size_t> data_labels;
thread_local std::size_t data_cursor = 0;

const char* hold_text(std::string value) {
    std::string& slot = text_ring[text_ring_index++ % text_ring.size()];
    slot = std::move(value);
    return slot.c_str();
}

std::string data_label_or_empty(const char* label) {
    return label ? std::string(label) : std::string();
}

// S-157: STRING DEGISKENLERININ SAHIPLI DEPOSU. Metin ureten fonksiyonlar sonucu yukaridaki is
// parcacigina ozel 32 yuvalik halkaya yazar (gecici deger). Bir degiskene / dizi elemanina / alana
// yazilan metin eskiden halkayi gosteriyordu ve 32 metin isleminden sonra sessizce eziliyordu.
// Artik yazim aninda kopyalanir; kopyanin sahibi YUVA ADRESIDIR. Ayni yuvaya yeni yazimda (ya da
// rutin bitisinde __uxb_rt_str_release) yalniz o yuvanin kendi kopyasi serbest birakilir -- baska
// bir degiskenin metnine (b = a; parametre) hic dokunulmaz. Kayit defteri kilitli: gorevler guvenli.
std::mutex owned_text_mutex;
struct OwnedText { void* owner; std::size_t length; };
std::unordered_map<const char*, OwnedText>& owned_texts() {
    static auto* table = new std::unordered_map<const char*, OwnedText>();
    return *table;
}
std::unordered_map<const char*, std::size_t>& literal_lengths() {
    static auto* table = new std::unordered_map<const char*, std::size_t>();
    return *table;
}

// S-630: keep the pointer ABI (including ordinary external ZSTRING inputs),
// but never infer a language STRING's length from its first zero byte.
// The ring already owns its std::string length; persistent copies carry the
// length alongside their existing owner entry. No probing before pointers.
std::string text_or_empty(const char* value) {
    if (!value) return {};
    for (const auto& slot : text_ring) {
        if (slot.c_str() == value) return slot;
    }
    {
        std::lock_guard<std::mutex> lock(owned_text_mutex);
        const auto it = owned_texts().find(value);
        // Copy while release/store is excluded, not just while looking up
        // the length. The caller still protects the source slot via Model D.
        if (it != owned_texts().end()) return std::string(value, it->second.length);
        const auto literal = literal_lengths().find(value);
        if (literal != literal_lengths().end()) return std::string(value, literal->second);
    }
    return std::string(value);  // Foreign C string: caller owns its lifetime.
}

int64_t checked_count(int64_t value) {
    return value < 0 ? 0 : value;
}

// S-019: native LIST/DICT/SET storage. A handle is (slot index + 1); 0 is
// never a valid handle. Collections are never freed individually (matches the
// language's own LIST_NEW/DICT_NEW/SET_NEW surface, which has no FREE/DISPOSE
// call at all) -- they live for the process, same as native array/file state
// elsewhere in this runtime. Values crossing the C ABI are tagged
// (kind, packed 64-bit payload): kind 1=I64 (payload is the integer itself),
// 2=F64 (payload is the double's raw bit pattern via memcpy, not a cast),
// 3=STRING (payload is a `const char*` reinterpreted as int64_t; on input the
// callee copies it into its own std::string immediately, on output it is a
// pointer into the existing thread-local `hold_text` ring, same lifetime rule
// as every other string-returning __uxb_rt_* function in this file).
struct UxbCollValue {
    int64_t kind = 0;
    int64_t i64v = 0;
    double f64v = 0.0;
    std::string strv;
};

struct UxbCollection {
    std::string kind;                 // "LIST" / "DICT" / "SET"
    std::vector<UxbCollValue> values; // LIST: items in order. DICT: values, parallel to keys. SET: unused.
    std::vector<std::string> keys;    // DICT: key text, parallel to values. SET: member text. LIST: unused.
};

std::mutex collections_mutex;
std::vector<std::unique_ptr<UxbCollection>> collections;

// K3 iterator ABI: the iterator owns a cursor and either a snapshot of the
// source values or a live collection handle. NEXT returns the packed item;
// HASVALUE is intentionally a separate call so x64 can preserve both results.
struct UxbIterator {
    std::string kind;
    std::string policy;
    int64_t source = 0;
    std::vector<UxbCollValue> snapshot;
    std::vector<UxbCollValue> aux_snapshot;
    std::vector<char> array_snapshot;
    // Slots must remain at a stable address for the STRING owner registry.
    std::vector<const char*> record_text;
    ~UxbIterator() {
        for (auto& slot : record_text) __uxb_rt_str_release(&slot);
    }
    std::size_t cursor = 0;
    bool closed = false;
    bool last_has_value = false;
    const int64_t* array_descriptor = nullptr;
    int64_t array_element_bytes = 0;
    std::string array_element_type;
    UxbCollValue last_aux;
};
std::mutex iterators_mutex;
// Keep only active iterators. Never recycle a handle still held by generated code.
std::unordered_map<int64_t, std::unique_ptr<UxbIterator>> iterators;
int64_t last_iterator_id = 0;
// ITER_FIELD reads the element selected by the last NEXT, never borrowed storage.
thread_local std::vector<char> iterator_last_aggregate_cell;
thread_local int64_t iterator_last_handle = 0;
thread_local int64_t iterator_last_aggregate_bytes = 0;

UxbCollection* collection_at(int64_t handle, const char* expectedKind);

UxbIterator* iterator_at(int64_t handle) {
    if (handle <= 0) return nullptr;
    const auto entry = iterators.find(handle);
    return entry == iterators.end() ? nullptr : entry->second.get();
}

int64_t iterator_create_native(int64_t source, const char* kindText, const char* policyText) {
    const std::string kind = text_or_empty(kindText);
    const std::string policy = text_or_empty(policyText);
    auto it = std::make_unique<UxbIterator>();
    it->kind = kind;
    it->policy = policy;
    it->source = source;
    if (kind.rfind("ARRAY:", 0) == 0) {
        // Native MIR-x64 arrays use the stable three-qword descriptor ABI:
        // [0]=data pointer, [1]=lower bound, [2]=upper bound.  The lowering
        // supplies ARRAY:<element-type>:<element-bytes> so the runtime can
        // decode cells without guessing their representation.
        const std::size_t first = kind.find(':', 6);
        if (first == std::string::npos) return 0;
        const std::string type = kind.substr(6, first - 6);
        int bytes = 0;
        // Optional native-only suffix lists owned STRING slots in each record.
        const auto separator = kind.find(':', first + 1);
        const auto width = kind.substr(first + 1, separator - (first + 1));
        if (source == 0 || type.empty() || width.empty() ||
            width.find_first_not_of("0123456789") != std::string::npos) return 0;
        try { bytes = std::stoi(width); } catch (...) { return 0; }
        if (bytes <= 0) return 0;
        std::vector<std::size_t> offsets;
        if (separator != std::string::npos) {
            if (type == "STRING") return 0;
            auto pos = separator + 1;
            for (;;) {
                auto end = kind.find(',', pos);
                if (end == std::string::npos) end = kind.size();
                std::size_t off = 0;
                const auto parsed = std::from_chars(kind.data()+pos, kind.data()+end, off);
                if (parsed.ec != std::errc{} || parsed.ptr != kind.data()+end ||
                    off > static_cast<std::size_t>(bytes) || sizeof(char*) > bytes-off ||
                    (!offsets.empty() && off < offsets.back()+sizeof(char*))) return 0;
                offsets.push_back(off);
                if (end == kind.size()) break;
                pos = end + 1;
            }
        }
        const int64_t* desc = reinterpret_cast<const int64_t*>(source);
        const int64_t data = desc[0];
        const int64_t lower = desc[1];
        const int64_t upper = desc[2];
        if (data == 0 || upper < lower) return 0;
        it->array_descriptor = desc;
        it->array_element_bytes = bytes;
        it->array_element_type = type;
        if (policy == "SNAPSHOT") {
            const uint64_t span = static_cast<uint64_t>(upper) - static_cast<uint64_t>(lower);
            if (span >= it->array_snapshot.max_size() / bytes) return 0;
            const auto count = static_cast<std::size_t>(span + 1);
            const char* base = reinterpret_cast<const char*>(data);
            if (type == "STRING") {
                if (bytes < static_cast<int>(sizeof(const char*))) return 0;
                for (std::size_t i = 0; i < count; ++i) {
                    const char* text = nullptr;
                    std::memcpy(&text, base + i * bytes, sizeof(text));
                    UxbCollValue v;
                    v.kind = 3;
                    v.strv = text_or_empty(text);
                    it->snapshot.push_back(std::move(v));
                }
            } else {
                // Keep every field, including bytes beyond the first packed word.
                it->array_snapshot.assign(base, base + count * bytes);
                if (!offsets.empty()) {
                    it->record_text.resize(count * offsets.size(), nullptr);
                    std::size_t n = 0;
                    for (std::size_t i = 0; i < count; ++i) {
                        for (auto off : offsets) {
                            auto* field = it->array_snapshot.data() + i * bytes + off;
                            const char* value = nullptr;
                            std::memcpy(&value, field, sizeof value);
                            auto& slot = it->record_text[n++];
                            __uxb_rt_str_store(&slot, value);
                            std::memcpy(field, &slot, sizeof slot);
                        }
                    }
                }
            }
            it->array_descriptor = nullptr;
        }
    } else if (kind == "LIST" || kind == "DICT" || kind == "SET") {
        std::lock_guard<std::mutex> lock(collections_mutex);
        const char* expected = kind == "LIST" ? "LIST" : (kind == "DICT" ? "DICT" : "SET");
        UxbCollection* c = collection_at(source, expected);
        if (!c) return 0;
        if (kind == "LIST") it->snapshot = c->values;
        else if (kind == "DICT") {
            for (std::size_t i = 0; i < c->keys.size(); ++i) { UxbCollValue v; v.kind = 3; v.strv = c->keys[i]; it->snapshot.push_back(std::move(v)); if (i < c->values.size()) it->aux_snapshot.push_back(c->values[i]); }
        } else {
            for (std::size_t i = 0; i < c->keys.size(); ++i) { UxbCollValue v; v.kind = 3; v.strv = c->keys[i]; it->snapshot.push_back(std::move(v)); UxbCollValue ordinal; ordinal.kind = 1; ordinal.i64v = static_cast<int64_t>(i); it->aux_snapshot.push_back(std::move(ordinal)); }
        }
    } else if (kind == "STRING") {
        const std::string text = text_or_empty(reinterpret_cast<const char*>(source));
        for (std::size_t i = 0; i < text.size();) {
            std::size_t width = 1;
            const unsigned char c = static_cast<unsigned char>(text[i]);
            if ((c & 0x80u) == 0) width = 1;
            else if ((c & 0xE0u) == 0xC0u) width = 2;
            else if ((c & 0xF0u) == 0xE0u) width = 3;
            else if ((c & 0xF8u) == 0xF0u) width = 4;
            if (i + width > text.size()) width = 1;
            UxbCollValue v; v.kind = 3; v.strv = text.substr(i, width); it->snapshot.push_back(std::move(v)); i += width;
        }
    } else {
        return 0;
    }
    std::lock_guard<std::mutex> lock(iterators_mutex);
    if (last_iterator_id == (std::numeric_limits<int64_t>::max)()) return 0;
    const auto handle = ++last_iterator_id;
    iterators.emplace(handle, std::move(it));
#ifdef UXB_TRACE_ITERATOR_LIFETIME
    std::fprintf(stderr, "ITER_OPEN %lld %zu\n", (long long)handle, iterators.size());
#endif
    return handle;
}

int64_t iterator_next_native(int64_t handle) {
    std::lock_guard<std::mutex> lock(iterators_mutex);
    iterator_last_handle = handle;
    iterator_last_aggregate_bytes = 0;
    UxbIterator* it = iterator_at(handle);
    if (!it || it->closed) { if (it) it->last_has_value = false; return 0; }
    UxbCollValue liveValue;
    const UxbCollValue* value = nullptr;
    if (it->array_descriptor || !it->array_snapshot.empty()) {
        const char* base;
        if (it->array_descriptor) {
            const int64_t* desc = it->array_descriptor;
            const auto span = static_cast<uint64_t>(desc[2]) - static_cast<uint64_t>(desc[1]);
            if (!desc[0] || desc[2] < desc[1] || it->cursor > span) {
                it->last_has_value = false;
                return 0;
            }
            base = reinterpret_cast<const char*>(desc[0]);
        } else {
            if (it->cursor >= it->array_snapshot.size() / it->array_element_bytes) {
                it->last_has_value = false;
                return 0;
            }
            base = it->array_snapshot.data();
        }
        const auto stride = static_cast<std::size_t>(it->array_element_bytes);
        if (it->cursor >= iterator_last_aggregate_cell.max_size() / stride) {
            it->last_has_value = false;
            return 0;
        }
        const char* cell = base + it->cursor * stride;
        iterator_last_aggregate_cell.assign(cell, cell + stride);
        iterator_last_aggregate_bytes = it->array_element_bytes;
        if (it->array_element_type == "STRING" && it->array_element_bytes >= static_cast<int64_t>(sizeof(const char*))) {
            const char* text = nullptr;
            std::memcpy(&text, cell, sizeof(text));
            liveValue.kind = 3;
            liveValue.strv = text_or_empty(text);
        } else if (it->array_element_type == "F64" && it->array_element_bytes >= 8) { liveValue.kind = 2; std::memcpy(&liveValue.f64v, cell, sizeof(double)); }
        else { liveValue.kind = 1; std::memcpy(&liveValue.i64v, cell, static_cast<std::size_t>(std::min<int64_t>(it->array_element_bytes, 8))); }
        ++it->cursor; it->last_has_value = true; value = &liveValue;
    } else if (it->policy != "SNAPSHOT" && (it->kind == "LIST" || it->kind == "DICT" || it->kind == "SET")) {
        std::lock_guard<std::mutex> collectionsLock(collections_mutex);
        UxbCollection* c = collection_at(it->source, it->kind.c_str());
        if (!c || it->cursor >= (it->kind == "LIST" ? c->values.size() : c->keys.size())) { it->last_has_value = false; return 0; }
        if (it->kind == "LIST") liveValue = c->values[it->cursor];
        else { if (it->kind == "DICT") it->last_aux = c->values[it->cursor]; else { it->last_aux.kind = 1; it->last_aux.i64v = static_cast<int64_t>(it->cursor); } liveValue.kind = 3; liveValue.strv = c->keys[it->cursor]; }
        ++it->cursor;
        value = &liveValue;
    } else {
        if (it->cursor >= it->snapshot.size()) { it->last_has_value = false; return 0; }
        const std::size_t n = it->cursor++;
        value = &it->snapshot[n];
        if ((it->kind == "DICT" || it->kind == "SET") && n < it->aux_snapshot.size()) it->last_aux = it->aux_snapshot[n];
    }
    it->last_has_value = true;
    const UxbCollValue& v = *value;
    if (v.kind == 1) return v.i64v;
    if (v.kind == 2) { int64_t bits = 0; std::memcpy(&bits, &v.f64v, sizeof(bits)); return bits; }
    return reinterpret_cast<int64_t>(hold_text(v.strv));
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_iter_field(int64_t offset, int64_t width) {
    if (offset < 0 || width <= 0 || width > iterator_last_aggregate_bytes || offset > iterator_last_aggregate_bytes - width) return 0;
    int64_t value = 0;
    std::memcpy(&value, iterator_last_aggregate_cell.data() + offset,
                static_cast<std::size_t>(std::min<int64_t>(width, sizeof(value))));
    return value;
}

int64_t iterator_aux_native(int64_t handle) {
    std::lock_guard<std::mutex> lock(iterators_mutex);
    const UxbIterator* it = iterator_at(handle);
    if (!it || it->closed) return 0;
    const UxbCollValue& v = it->last_aux;
    if (v.kind == 1) return v.i64v;
    if (v.kind == 2) { int64_t bits = 0; std::memcpy(&bits, &v.f64v, sizeof(bits)); return bits; }
    if (v.kind == 3) return reinterpret_cast<int64_t>(hold_text(v.strv));
    return 0;
}

int64_t iterator_has_value_native(int64_t handle) {
    std::lock_guard<std::mutex> lock(iterators_mutex);
    const UxbIterator* it = iterator_at(handle);
    return it && it->last_has_value ? -1 : 0;
}

int64_t iterator_close_native(int64_t handle) {
    std::lock_guard<std::mutex> lock(iterators_mutex);
    UxbIterator* it = iterator_at(handle);
    if (!it) return 0;
    if (iterator_last_handle == handle) iterator_last_aggregate_bytes = 0;
    iterators.erase(handle);
#ifdef UXB_TRACE_ITERATOR_LIFETIME
    std::fprintf(stderr, "ITER_CLOSE %lld %zu\n", (long long)handle, iterators.size());
#endif
    return 0;
}

// Caller must hold collections_mutex. Returns null on an invalid/out-of-range
// handle or a handle/expectedKind kind mismatch -- both are ordinary,
// expected failure modes here (not a fatal condition), so callers translate a
// null return into a plain 0/-1 status return, never an abort/exit.
UxbCollection* collection_at(int64_t handle, const char* expectedKind) {
    if (handle <= 0) return nullptr;
    const std::size_t idx = static_cast<std::size_t>(handle - 1);
    if (idx >= collections.size()) return nullptr;
    UxbCollection* c = collections[idx].get();
    if (expectedKind && c->kind != expectedKind) return nullptr;
    return c;
}

int64_t collection_new(const char* kindTag) {
    std::lock_guard<std::mutex> lock(collections_mutex);
    collections.push_back(std::make_unique<UxbCollection>());
    collections.back()->kind = kindTag;
    return static_cast<int64_t>(collections.size());
}

void collection_value_from_packed(UxbCollValue& v, int64_t kind, int64_t packedValue) {
    v.kind = kind;
    if (kind == 1) {
        v.i64v = packedValue;
    } else if (kind == 2) {
        std::memcpy(&v.f64v, &packedValue, sizeof(double));
    } else if (kind == 3) {
        v.strv = text_or_empty(reinterpret_cast<const char*>(packedValue));
    }
}

int64_t collection_value_to_packed_out(const UxbCollValue& v, int64_t* out_value) {
    switch (v.kind) {
    case 1:
        if (out_value) *out_value = v.i64v;
        return 1;
    case 2:
        if (out_value) std::memcpy(out_value, &v.f64v, sizeof(double));
        return 2;
    case 3:
        if (out_value) *out_value = reinterpret_cast<int64_t>(hold_text(v.strv));
        return 3;
    default:
        return 0;
    }
}

std::FILE* channel_file(int64_t channel) {
    const auto it = files.find(channel);
    return it == files.end() ? nullptr : it->second;
}

bool rational_operand(int64_t value, UxbRational& out) {
    if (rational_get(value, out)) return true;
    out = {static_cast<__int128>(value), 1};
    return true;
}

int64_t native_rational_call(const std::string& name, int64_t a, int64_t b) {
    if (name == "RATIONAL.DROP" || name == "RATIONAL.RELEASE") {
        std::lock_guard<std::mutex> lock(rational_mutex);
        rationals.erase(a);
        return 0;
    }
    if (name == "RATIONAL.FROM_I64") return rational_new(static_cast<__int128>(a), 1);
    if (name == "RATIONAL.FROM_PAIR") {
        int64_t h = rational_new(static_cast<__int128>(a), static_cast<__int128>(b));
        return h ? h : __uxb_rt_runtime_error_exit("RATIONAL.FROM_PAIR divide by zero");
    }
    UxbRational x{}, y{};
    rational_operand(a, x); rational_operand(b, y);
    if (name == "RATIONAL.ADD") return rational_new(x.num * y.den + y.num * x.den, x.den * y.den);
    if (name == "RATIONAL.SUB") return rational_new(x.num * y.den - y.num * x.den, x.den * y.den);
    if (name == "RATIONAL.MUL") return rational_new(x.num * y.num, x.den * y.den);
    if (name == "RATIONAL.DIV") {
        if (y.num == 0) return __uxb_rt_runtime_error_exit("RATIONAL.DIV divide by zero");
        return rational_new(x.num * y.den, x.den * y.num);
    }
    if (name == "RATIONAL.EQ") return (x.num == y.num && x.den == y.den) ? -1 : 0;
    if (name == "RATIONAL.NE") return (x.num != y.num || x.den != y.den) ? -1 : 0;
    if (name == "RATIONAL.LT") return (x.num * y.den < y.num * x.den) ? -1 : 0;
    if (name == "RATIONAL.LE") return (x.num * y.den <= y.num * x.den) ? -1 : 0;
    if (name == "RATIONAL.GT") return (x.num * y.den > y.num * x.den) ? -1 : 0;
    if (name == "RATIONAL.GE") return (x.num * y.den >= y.num * x.den) ? -1 : 0;
    return __uxb_rt_runtime_error_exit((std::string("UXB_RUNTIME_HOST_UNBOUND: ") + name).c_str());
}

int64_t host_task_call(const std::string& name, int64_t slot, int64_t input) {
    int output = 0;
    int rc = UXB_RT_FAILURE;
    if (name.rfind("RATIONAL.", 0) == 0) return native_rational_call(name, slot, input);
    if (name == "THREAD") rc = uxb_thread_start(static_cast<int>(slot), static_cast<int>(input), &output);
    else if (name == "PIPE") rc = uxb_pipe_run(static_cast<int>(slot), static_cast<int>(input), &output);
    else if (name == "PARALEL" || name == "PARALLEL") rc = uxb_parallel_run(static_cast<int>(slot), static_cast<int>(input), &output);
    else if (name == "TRIGGER" || name == "EVENT") rc = uxb_task_trigger(static_cast<int>(slot), static_cast<int>(input), &output);
    else if (name == "ON") rc = uxb_slot_on(static_cast<int>(slot));
    else if (name == "OFF") rc = uxb_slot_off(static_cast<int>(slot));
    else if (name == "SLOT") rc = uxb_slot_bind(static_cast<int>(slot), static_cast<int>(input), "MIR_SLOT");
    else {
        const std::string error = "UXB_RUNTIME_HOST_UNBOUND: MIR host call is not bound: " + name;
        uxb::RuntimeState::instance().set_error(error);
        // An absent implementation is not a status-valued language operation.
        // Use the same controlled exit as emitted bounds/collection failures.
        return __uxb_rt_runtime_error_exit(error.c_str());
    }
    return rc == UXB_RT_SUCCESS ? static_cast<int64_t>(output) : -1;
}

// S-142b: the language's floating-point text rule, identical on every engine
// (src/common/float_text.fbs is the FreeBASIC-side twin): as many significant
// digits as the type carries (F64: 16, F32: 7), no padding zeros ("%g" trims
// them), exponent always at least two digits, "INF" / "-INF" / "NAN" (K-A), and
// negative zero reads "0".
std::string format_float_text(double value, int significant_digits) {
    if (value == 0.0) return "0";
    if (std::isnan(value)) return "NAN";
    if (std::isinf(value)) return value < 0 ? "-INF" : "INF";
    char buf[64];
    std::snprintf(buf, sizeof(buf), "%.*g", significant_digits, value);
    std::string text(buf);
    const std::size_t exp_pos = text.find('e');
    if (exp_pos != std::string::npos && exp_pos + 2 < text.size()) {
        // Some Windows C runtimes write three exponent digits ("1e+020").
        std::size_t digits_at = exp_pos + 2;
        while (text.size() - digits_at > 2 && text[digits_at] == '0') text.erase(digits_at, 1);
    }
    return text;
}

std::string format_f64_text(double value) { return format_float_text(value, 16); }

std::string format_f32_text(double value) {
    return format_float_text(static_cast<double>(static_cast<float>(value)), 7);
}

}  // namespace

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_register_string_literals(const int64_t* pairs, int64_t count) {
    if (count < 0 || count > 268435455 || (!pairs && count))
        return __uxb_rt_runtime_error_exit("invalid string literal table");
    std::lock_guard<std::mutex> lock(owned_text_mutex);
    for (int64_t i = 0; i < count; ++i) {
        const char* data = reinterpret_cast<const char*>(pairs[i * 2]);
        const int64_t length = pairs[i * 2 + 1];
        if (!data || length < 0 || length > INT32_MAX)
            return __uxb_rt_runtime_error_exit("invalid string literal span");
        literal_lengths()[data] = static_cast<std::size_t>(length);
    }
    return count;
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_str_store(const char** slot, const char* src) {
    if (!slot) return __uxb_rt_runtime_error_exit("STRING destination slot is null");
    {
        std::lock_guard<std::mutex> lock(owned_text_mutex);
        const char* old = *slot;
        const auto it = owned_texts().find(old);
        if (src && src == old && it != owned_texts().end() && it->second.owner == static_cast<void*>(slot)) return 1;
    }
    std::string snapshot;
    try {
        snapshot = text_or_empty(src);
    } catch (const std::bad_alloc&) {
        return __uxb_rt_runtime_error_exit("STRING snapshot allocation failed");
    }
    const std::size_t n = snapshot.size();
    char* copy = static_cast<char*>(std::malloc(n + 1));
    if (!copy) return __uxb_rt_runtime_error_exit("STRING memory allocation failed");
    if (n) std::memcpy(copy, snapshot.data(), n);
    copy[n] = '\0';
    try {
        std::lock_guard<std::mutex> lock(owned_text_mutex);
        auto& table = owned_texts();
        const char* old = *slot;
        // Register before retiring the old owner: unordered_map growth may
        // allocate. A failed registration must not leave *slot dangling or
        // leak the replacement across the C runtime boundary (S-030).
        table.emplace(copy, OwnedText{static_cast<void*>(slot), n});
        if (old) {
            auto it = table.find(old);
            if (it != table.end() && it->second.owner == static_cast<void*>(slot)) {
                std::free(const_cast<char*>(old));
                table.erase(it);
            }
        }
        *slot = copy;
    } catch (const std::bad_alloc&) {
        // Release the registry mutex before fatal-exit handlers can run.
        std::free(copy);
        return __uxb_rt_runtime_error_exit("STRING ownership registration failed");
    }
    return 1;
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_str_release(const char** slot) {
    if (!slot) return 0;
    std::lock_guard<std::mutex> lock(owned_text_mutex);
    if (!*slot) return 0;
    auto& table = owned_texts();
    auto it = table.find(*slot);
    if (it == table.end() || it->second.owner != static_cast<void*>(slot)) return 0;
    std::free(const_cast<char*>(*slot));
    table.erase(it);
    *slot = nullptr;
    return 1;
}

// Rutin donusu: yerel yuvanin kopyasi serbest birakilmadan once metin gecici halkaya alinir.
UXB_RT_API const char* UXB_RT_CDECL __uxb_rt_str_temp(const char* value) { return hold_text(text_or_empty(value)); }

// S-030 Faz 2A / K9: konsol ciktisinin tek yolu (bkz. uxb_runtime_print.h).
namespace {
std::mutex console_mutex;
struct TaskConsoleState {
    std::string line;
    std::size_t column = 0;
    int64_t row = 1;
};
// A waiting worker (including MAIN) can execute another task on the same OS
// thread. TLS alone merges the suspended task's unfinished PRINT with it.
thread_local std::unordered_map<int64_t, TaskConsoleState> console_states;
TaskConsoleState& current_console() { return console_states[uxb::current_task_key()]; }
struct ConsoleAccess {
    const int64_t id = 2147483647; // semantic UXB_CONSOLE_LOCK_ID
    bool locked = uxb::task_pool_active();
    ConsoleAccess() {
        if (locked) __uxb_rt_sync_enter(&id, 1, "CONSOLE", 0);
    }
    ~ConsoleAccess() {
        if (locked) __uxb_rt_sync_leave(&id, 1, 0);
    }
};
}  // namespace

namespace uxb {

std::string copy_text(const char* text) { return text_or_empty(text); }
const char* hold_text_span(const std::string& text) { return hold_text(text); }
void register_persistent_text(const char* text, std::size_t length) {
    std::lock_guard<std::mutex> lock(owned_text_mutex);
    literal_lengths()[text] = length;
}

void console_write(const std::string& text) {
    ensure_stdout_binary();
    ConsoleAccess access;
    auto& state = current_console();
    for (unsigned char ch : text) {
        if (ch == '\n') { ++state.row; state.column = 0; }
        else if (ch == '\r') state.column = 0;
        else if (ch == '\t') state.column += 8 - state.column % 8;
        else if (ch == '\b') { if (state.column) --state.column; }
        else if (ch >= 32 && ch != 127 && (ch & 0xc0) != 0x80) ++state.column;
    }
    if (!task_pool_active() && state.line.empty()) {
        std::fwrite(text.data(), 1, text.size(), stdout);
        std::fflush(stdout);
        return;
    }
    state.line += text;
    const std::size_t lastNewline = state.line.rfind('\n');
    if (lastNewline == std::string::npos) return;
    {
        std::lock_guard<std::mutex> lock(console_mutex);
        std::fwrite(state.line.data(), 1, lastNewline + 1, stdout);
        std::fflush(stdout);
    }
    state.line.erase(0, lastNewline + 1);
}

void console_flush_current_thread() {
    auto& state = current_console();
    if (state.line.empty()) return;
    std::lock_guard<std::mutex> lock(console_mutex);
    std::fwrite(state.line.data(), 1, state.line.size(), stdout);
    std::fflush(stdout);
    state.line.clear();
}

void console_finish_current_task() {
    const auto key = current_task_key();
    auto entry = console_states.find(key);
    if (entry == console_states.end()) return;
    if (!entry->second.line.empty()) {
        ConsoleAccess access;
        console_flush_current_thread();
    }
    if (key != 0) console_states.erase(key);
}

}  // namespace uxb

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_print_i64(int64_t value) {
    uxb::console_write(std::to_string(static_cast<long long>(value)));
    return value;
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_print_rational(int64_t handle) {
    UxbRational r{};
    if (!rational_get(handle, r)) return __uxb_rt_runtime_error_exit("RATIONAL handle missing");
    auto text128 = [](__int128 v) {
        if (v == 0) return std::string("0");
        bool neg = v < 0; if (neg) v = -v;
        std::string s;
        while (v) { s.push_back(static_cast<char>('0' + v % 10)); v /= 10; }
        if (neg) s.push_back('-');
        std::reverse(s.begin(), s.end());
        return s;
    };
    uxb::console_write(text128(r.num) + "/" + text128(r.den));
    return handle;
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_print_cstr(const char* value) {
    const std::string text = text_or_empty(value);
    uxb::console_write(text);
    return static_cast<int64_t>(text.size());
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_print_newline(void) {
    uxb::console_write(kPrintNewline);
    return 1;
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_print_separator(int64_t kind) {
    if (kind == 2) uxb::console_write(std::string(14 - (current_console().column % 14), ' '));
    else if (kind == 1) uxb::console_write(" ");
    return 0;
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_print_f64(double value) {
    // S-142b: same digits rule as the interpreters (see format_float_text).
    uxb::console_write(format_f64_text(value));
    return 0;
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_print_f32(double value) {
    uxb::console_write(format_f32_text(value));
    return 0;
}

UXB_RT_API const char* UXB_RT_CDECL __uxb_rt_str_f32(double value) {
    return hold_text(format_f32_text(value));
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_input_i64(void) {
    ConsoleAccess access;
    uxb::console_flush_current_thread();   // yarim satir istem (PRINT "Sayi: ";) girdiden once gorunmeli
    int64_t value = 0;
    if (!(std::cin >> value)) {
        uxb::RuntimeState::instance().set_error("INPUT expected an integer value");
        std::cin.clear();
        return 0;
    }
    return value;
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_cls(void) {
    ConsoleAccess access;
    uxb::console_flush_current_thread();
    current_console().row = 1;
    current_console().column = 0;
#if defined(_WIN32)
    HANDLE out = GetStdHandle(STD_OUTPUT_HANDLE);
    CONSOLE_SCREEN_BUFFER_INFO info{};
    DWORD written = 0;
    if (out == INVALID_HANDLE_VALUE || !GetConsoleScreenBufferInfo(out, &info)) return 0;
    const DWORD cells = static_cast<DWORD>(info.dwSize.X) * static_cast<DWORD>(info.dwSize.Y);
    const COORD home{0, 0};
    if (!FillConsoleOutputCharacterA(out, ' ', cells, home, &written)) return 0;
    if (!FillConsoleOutputAttribute(out, info.wAttributes, cells, home, &written)) return 0;
    return SetConsoleCursorPosition(out, home) ? 1 : 0;
#else
    std::fputs("\033[2J\033[H", stdout);
    return 1;
#endif
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_locate(int64_t row, int64_t column) {
    ConsoleAccess access;
    uxb::console_flush_current_thread();
    current_console().row = std::max<int64_t>(1, row);
    current_console().column = std::max<int64_t>(1, column) - 1;
#if defined(_WIN32)
    COORD position{static_cast<SHORT>(std::max<int64_t>(1, column) - 1), static_cast<SHORT>(std::max<int64_t>(1, row) - 1)};
    return SetConsoleCursorPosition(GetStdHandle(STD_OUTPUT_HANDLE), position) ? 1 : 0;
#else
    std::printf("\033[%lld;%lldH", static_cast<long long>(row), static_cast<long long>(column));
    return 1;
#endif
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_csrlin(void) {
    ConsoleAccess access;
    return current_console().row;
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_pos(void) {
    ConsoleAccess access;
    return static_cast<int64_t>(current_console().column + 1);
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_color(int64_t foreground, int64_t background) {
    ConsoleAccess access;
    uxb::console_flush_current_thread();
#if defined(_WIN32)
    const WORD attributes = static_cast<WORD>((foreground & 15) | ((background & 15) << 4));
    return SetConsoleTextAttribute(GetStdHandle(STD_OUTPUT_HANDLE), attributes) ? 1 : 0;
#else
    std::printf("\033[%lld;%lldm", 30LL + (foreground & 7), 40LL + (background & 7));
    return 1;
#endif
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_getkey_i64(void) {
    ConsoleAccess access;
    uxb::console_flush_current_thread();
#if defined(_WIN32)
    return static_cast<unsigned char>(_getch());
#else
    return std::getchar();
#endif
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_inkey_i64(void) {
    ConsoleAccess access;
    uxb::console_flush_current_thread();
#if defined(_WIN32)
    return _kbhit() ? static_cast<unsigned char>(_getch()) : 0;
#else
    return 0;
#endif
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_timer_i64(void) {
    const std::time_t now = std::time(nullptr);
    std::tm local{};
#if defined(_WIN32)
    localtime_s(&local, &now);
#else
    localtime_r(&now, &local);
#endif
    return local.tm_hour * 3600LL + local.tm_min * 60LL + local.tm_sec;
}

// S-624: TIMER = YEREL saatle gece yarisindan beri gecen saniye, kesirli (F64, XMM0). AST/MIR/JS/WASM
// ile ayni tanim (src/common/uxb_clock.fbs). Tamsayi surumu (__uxb_rt_timer_i64) ABI uyumu icin korunur.
UXB_RT_API double UXB_RT_CDECL __uxb_rt_timer_f64(void) {
#if defined(_WIN32)
    SYSTEMTIME st{};
    GetLocalTime(&st);
    return st.wHour * 3600.0 + st.wMinute * 60.0 + st.wSecond + st.wMilliseconds / 1000.0;
#else
    const auto now = std::chrono::system_clock::now();
    const std::time_t secs = std::chrono::system_clock::to_time_t(now);
    std::tm local{};
    localtime_r(&secs, &local);
    const auto micros = std::chrono::duration_cast<std::chrono::microseconds>(now.time_since_epoch()).count() % 1000000LL;
    return local.tm_hour * 3600.0 + local.tm_min * 60.0 + local.tm_sec + micros / 1000000.0;
#endif
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_rnd_i64(void) {
    std::lock_guard<std::mutex> lock(random_mutex);
    return static_cast<int64_t>(random_engine() & 0x7fffffffffffffffULL);
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_randomize(int64_t seed) {
    std::lock_guard<std::mutex> lock(random_mutex);
    random_engine.seed(static_cast<uint64_t>(seed));
    return seed;
}

enum class LengthMode { Grapheme, Scalar, Ascii, Utf16 };

static int64_t unicode_length(const char* value, LengthMode mode, std::u16string* wide = nullptr) {
    const auto text = text_or_empty(value);
    const auto* p = reinterpret_cast<const unsigned char*>(text.data());
    const auto* end = p + text.size();
    unsigned state = 0;
    int64_t count = 0;
    while (p != end) {
        const unsigned lead = *p++;
        if (lead >= 0x80 && (lead < 0xc2 || lead > 0xf4)) return __uxb_rt_runtime_error_exit("UXB_LEN_UTF8: invalid UTF-8");
        const unsigned extra = lead < 0x80 ? 0 : lead < 0xe0 ? 1 : lead < 0xf0 ? 2 : 3;
        unsigned cp = lead & (0x7f >> (extra ? extra + 1 : 0));
        for (unsigned i = 0; i < extra; ++i) {
            if (p == end || (*p & 0xc0) != 0x80) return __uxb_rt_runtime_error_exit("UXB_LEN_UTF8: invalid UTF-8");
            cp = (cp << 6) | (*p++ & 63);
        }
        if ((extra == 2 && cp < 0x800) || (extra == 3 && cp < 0x10000) ||
            (cp >= 0xd800 && cp <= 0xdfff) || cp > 0x10ffff) return __uxb_rt_runtime_error_exit("UXB_LEN_UTF8: invalid UTF-8");
        if (wide) {
            if (cp <= 0xffff) {
                wide->push_back(static_cast<char16_t>(cp));
            } else {
                wide->push_back(static_cast<char16_t>(0xd800 + ((cp - 0x10000) >> 10)));
                wide->push_back(static_cast<char16_t>(0xdc00 + (cp & 1023)));
            }
        }
        if (mode == LengthMode::Ascii && cp > 127)
            return __uxb_rt_runtime_error_exit("UXB_LEN_ASCII: LEN invalid selector or text encoding: ASCII");
        if (mode != LengthMode::Grapheme) {
            count += 1 + (mode == LengthMode::Utf16 && cp > 0xffff);
            continue;
        }
        size_t lo = 0, hi = sizeof(gcbRanges) / sizeof(gcbRanges[0]);
        while (lo + 1 < hi) {
            const size_t mid = (lo + hi) / 2;
            if ((gcbRanges[mid] >> 5) <= cp) lo = mid; else hi = mid;
        }
        const auto transition = gcbSteps[state * gcb_width + (gcbRanges[lo] & 31)];
        count += transition & 1;
        state = transition >> 1;
    }
    return count;
}

UXB_RT_API const void* UXB_RT_CDECL __uxb_rt_wstrptr(const char* value) {
    // Node storage keeps references stable across rehashes. Never mutate a pinned string.
    static std::mutex lock;
    static std::unordered_map<std::string, std::u16string> pins;
    std::lock_guard<std::mutex> guard(lock);
    auto key = text_or_empty(value);
    auto entry = pins.find(key);
    if (entry == pins.end()) {
        if (pins.size() >= 8192) {
            __uxb_rt_runtime_error_exit("WSTRPTR: pin limit exceeded");
            return nullptr;
        }
        std::u16string units;
        unicode_length(value, LengthMode::Utf16, &units);
        entry = pins.emplace(std::move(key), std::move(units)).first;
    }
    return entry->second.c_str();
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_graphemes(const char* value) {
    return unicode_length(value, LengthMode::Grapheme);
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_cplen(const char* value) {
    return unicode_length(value, LengthMode::Scalar);
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_asciilen(const char* value) {
    return unicode_length(value, LengthMode::Ascii);
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_utf16len(const char* value) {
    return unicode_length(value, LengthMode::Utf16);
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_cpwidth(const char* value, int64_t offset) {
    const auto text = text_or_empty(value);
    if (offset < 0 || static_cast<size_t>(offset) >= text.size()) return 1;
    const unsigned char lead = text[offset];
    return lead < 192 ? 1 : lead < 224 ? 2 : lead < 240 ? 3 : 4;
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_strlen(const char* value) { return static_cast<int64_t>(text_or_empty(value).size()); }
// S-737: VAL metnin BASIC sayi onekini okur. Eskiden strtod/strtoll kullaniliyordu: "&H1F" 0 cikiyor,
// "0x1F" 31 cikiyor ("0x" BASIC sayisi degil), "1d2" 1 cikiyordu; AST/MIR yorumlayicilari (FreeBASIC Val)
// "&H1F" -> 31, "0x1F" -> 0, "1d2" -> 100 veriyor. Tek kural seti: bastaki bosluklar atlanir; "&H/&O/&B"
// (buyuk/kucuk harf) sonrasi gecerli basamaklar 64 bitte biriktirilir ve isaretli okunur (&HFFFFFFFFFFFFFFFF = -1,
// &HFFFFFFFF = 4294967295); basamak yoksa 0; "&" onekinden once isaret yok sayilmaz, "-&H1F" 0'dir. Aksi halde
// [+-] rakamlar [.rakamlar] ve (e|E|d|D)[+-]rakamlar -- hicbir rakam yoksa 0; "inf"/"nan"/"0x" sayi degildir.
namespace {
struct UxbValResult {
    bool radix = false;
    int64_t bits = 0;
    double number = 0.0;
};

// TIP-P0 (Mete 2026-11-06/07, D1 + D8): S-737 korunur; iki fark:
//  D1: hic rakam okunamazsa sonuc 0 degil NaN ("sayi degil" yoklugu). K9: "inf"/"nan" metni rakam
//      tasimadigi icin NaN olur (metin anahtar sozcuk sayilmaz).
//  D8: 0x/0o/0b onekleri de okunur (yalniz isaretsiz, &H/&O/&B ailesi gibi). "0x"/"0xZ" -> ondalik "0".
// Rakam okunan her girdinin sonucu S-737 ile bit-bit aynidir (tests/claude_val_ref_20261117 esligi).
// Heap yok: anlamli 800 basamaktan sonrasi sticky basamakla kisaltilir (dogru yuvarlama korunur).
static int uxb_val_hex(int c) {
    if (c >= '0' && c <= '9') return c - '0';
    if (c >= 'a' && c <= 'f') return c - 'a' + 10;
    if (c >= 'A' && c <= 'F') return c - 'A' + 10;
    return -1;
}
static int uxb_val_radix(const char* q, int base, int64_t* bits) {
    uint64_t acc = 0;
    int nd = 0;
    for (; *q; ++q) {
        const int d = uxb_val_hex(static_cast<unsigned char>(*q));
        if (d < 0 || d >= base) break;
        acc = acc * static_cast<uint64_t>(base) + static_cast<uint64_t>(d);
        ++nd;
    }
    *bits = static_cast<int64_t>(acc);
    return nd;
}
UxbValResult uxb_val_parse(const char* value) {
    UxbValResult r;
    r.number = std::numeric_limits<double>::quiet_NaN();
    if (!value) return r;
    const char* p = value;
    while (*p == ' ' || *p == '\t' || *p == '\n' || *p == '\r' || *p == '\v' || *p == '\f') ++p;
    if (*p == '&') {
        int base = 0;
        switch (p[1]) {
            case 'H': case 'h': base = 16; break;
            case 'O': case 'o': base = 8; break;
            case 'B': case 'b': base = 2; break;
            default: break;
        }
        if (base == 0) return r;
        int64_t bits = 0;
        if (uxb_val_radix(p + 2, base, &bits) == 0) return r;
        r.radix = true;
        r.bits = bits;
        r.number = static_cast<double>(bits);
        return r;
    }
    if (p[0] == '0') {
        int base = 0;
        switch (p[1]) {
            case 'x': case 'X': base = 16; break;
            case 'o': case 'O': base = 8; break;
            case 'b': case 'B': base = 2; break;
            default: break;
        }
        int64_t bits = 0;
        if (base != 0 && uxb_val_radix(p + 2, base, &bits) > 0) {
            r.radix = true;
            r.bits = bits;
            r.number = static_cast<double>(bits);
            return r;
        }
    }
    enum { kSigMax = 800 };
    char buf[kSigMax + 64];
    std::size_t k = 0;
    const char* q = p;
    bool neg = false;
    if (*q == '+' || *q == '-') { neg = (*q == '-'); ++q; }
    long long dexp = 0;
    int nsig = 0, nd = 0;
    bool sticky = false, leading = true;
    while (*q >= '0' && *q <= '9') {
        ++nd;
        if (leading && *q == '0') { ++q; continue; }
        leading = false;
        if (nsig < kSigMax) { buf[k++] = *q; ++nsig; }
        else { ++dexp; if (*q != '0') sticky = true; }
        ++q;
    }
    if (*q == '.') {
        ++q;
        while (*q >= '0' && *q <= '9') {
            ++nd;
            if (leading && *q == '0') { --dexp; ++q; continue; }
            leading = false;
            if (nsig < kSigMax) { buf[k++] = *q; ++nsig; --dexp; }
            else if (*q != '0') sticky = true;
            ++q;
        }
    }
    if (nd == 0) return r;
    if (*q == 'e' || *q == 'E' || *q == 'd' || *q == 'D') {
        const char* x = q + 1;
        bool eneg = false;
        long long ev = 0;
        int ed = 0;
        if (*x == '+' || *x == '-') { eneg = (*x == '-'); ++x; }
        while (*x >= '0' && *x <= '9') { if (ev < 100000000LL) ev = ev * 10 + (*x - '0'); ++x; ++ed; }
        if (ed > 0) dexp += eneg ? -ev : ev;
    }
    if (nsig == 0) { r.number = neg ? -0.0 : 0.0; return r; }
    if (sticky) { buf[k++] = '1'; --dexp; }
    if (dexp > 100000000LL) dexp = 100000000LL;
    if (dexp < -100000000LL) dexp = -100000000LL;
    std::snprintf(buf + k, sizeof(buf) - k, "e%lld", dexp);
    const double v = std::strtod(buf, nullptr);
    r.number = neg ? -v : v;
    return r;
}

// TIP-P2: tipli parse cekirdegi (VALI8..VALU64, VALF32, VALF64; P3 ile +16 = N turleri).
// Tek kural kaynagi: doc/tasarim/UXB_TIP_P2_P6_TASARIM_VE_UYGULAMA_PLANI_20261118.md §2.2-2.3.
// Heap yok, sabit yigin tamponu (kUxbParseSig + 64 bayt). Tamsayilar F64'e ugramaz.
// F64 strtod; F32 = F64 + orta nokta kesin karsilastirmasi (libc strtof kullanilmaz). 800 anlamli basamaktan sonrasi sticky basamak.
// Donus: 0 OK, 6101 bos, 6102 sozdizimi, 6103 aralik. bits: isaretli tamsayi 64 bite isaret genisletilmis,
// F32 binary32 bitleri (ust 32 bit 0), F64 binary64 bitleri. Hata durumunda *bits = 0.
enum { kUxbParseOk = 0, kUxbParseEmpty = 6101, kUxbParseSyntax = 6102, kUxbParseRange = 6103 };
enum { kUxbParseLax = 1 };
enum { kUxbParseSig = 800 };

static inline bool uxb_parse_ws(char c) {
    return c == ' ' || c == '\t' || c == '\n' || c == '\r' || c == '\v' || c == '\f';
}

// F32 tek dogru yuvarlama, C kutuphanesinden bagimsiz. ucrtbase strtof tam orta noktalarda (ornek 75894.36328125)
// cifte degil yukari yuvarliyor; F64->F32 donusumu ise yalniz F64 sonucu tam orta noktaya dustugunde yanilabilir.
// Bu durumda ondalik metin (digits x 10^dexp) ile F64 deger (M x 2^E) sabit yigin buyuk sayisiyla kesin karsilastirilir.
enum { kUxbBigLimbs = 128 };   // 4096 bit: orta nokta durumunda gereken en buyuk ~2900 bit
struct UxbBig { uint32_t w[kUxbBigLimbs]; int n; };
static void uxb_big_mul_small(UxbBig& b, uint32_t m) {
    uint64_t carry = 0;
    for (int i = 0; i < b.n; ++i) { const uint64_t t = uint64_t(b.w[i]) * m + carry; b.w[i] = uint32_t(t); carry = t >> 32; }
    if (carry && b.n < kUxbBigLimbs) b.w[b.n++] = uint32_t(carry);
}
static void uxb_big_add_small(UxbBig& b, uint32_t a) {
    uint64_t carry = a;
    for (int i = 0; i < b.n && carry; ++i) { const uint64_t t = uint64_t(b.w[i]) + carry; b.w[i] = uint32_t(t); carry = t >> 32; }
    if (carry && b.n < kUxbBigLimbs) b.w[b.n++] = uint32_t(carry);
}
static void uxb_big_pow10(UxbBig& b, long long e) {
    while (e >= 9) { uxb_big_mul_small(b, 1000000000u); e -= 9; }
    static const uint32_t p10[9] = {1u, 10u, 100u, 1000u, 10000u, 100000u, 1000000u, 10000000u, 100000000u};
    if (e > 0) uxb_big_mul_small(b, p10[e]);
}
static void uxb_big_shl(UxbBig& b, long long bits) {
    while (bits >= 31) { uxb_big_mul_small(b, 0x80000000u); bits -= 31; }
    if (bits > 0) uxb_big_mul_small(b, 1u << bits);
}
static int uxb_big_cmp(const UxbBig& a, const UxbBig& b) {
    if (a.n != b.n) return a.n < b.n ? -1 : 1;
    for (int i = a.n - 1; i >= 0; --i) if (a.w[i] != b.w[i]) return a.w[i] < b.w[i] ? -1 : 1;
    return 0;
}
// digits[0..nd) * 10^dexp  <=>  d (d > 0, sonlu). Donus -1 / 0 / 1.
static int uxb_parse_cmp_dec_bin(const char* digits, std::size_t nd, long long dexp, double d) {
    int e2 = 0;
    const double m = std::frexp(d, &e2);
    const uint64_t M = static_cast<uint64_t>(std::ldexp(m, 53));
    const long long E = static_cast<long long>(e2) - 53;
    UxbBig L; L.n = 1; L.w[0] = 0;
    for (std::size_t i = 0; i < nd; ++i) { uxb_big_mul_small(L, 10u); uxb_big_add_small(L, uint32_t(digits[i] - '0')); }
    UxbBig R; R.n = 2; R.w[0] = uint32_t(M); R.w[1] = uint32_t(M >> 32); if (R.w[1] == 0) R.n = 1;
    if (dexp >= 0) uxb_big_pow10(L, dexp); else uxb_big_pow10(R, -dexp);
    if (E >= 0) uxb_big_shl(R, E); else uxb_big_shl(L, -E);
    return uxb_big_cmp(L, R);
}
// d = ondaligin dogru yuvarlanmis F64 (d >= 0). Donus: dogru yuvarlanmis F32 (tasmada +Inf).
static float uxb_parse_f32_exact(const char* digits, std::size_t nd, long long dexp, double d) {
    float f = static_cast<float>(d);
    if (static_cast<double>(f) == d || d == 0.0) return f;
    float g;
    if (std::isinf(f)) g = std::numeric_limits<float>::max();
    else g = std::nextafter(f, static_cast<double>(f) < d ? std::numeric_limits<float>::infinity() : 0.0f);
    const double hi_f = std::isinf(f) ? std::ldexp(1.0, 128) : static_cast<double>(f);
    const double mid = (hi_f + static_cast<double>(g)) * 0.5;   // iki binary32 komsunun ortasi F64'te tam
    if (mid != d) return f;                                     // orta nokta degil: F64->F32 zaten dogru
    const int c = uxb_parse_cmp_dec_bin(digits, nd, dexp, d);
    if (c == 0) return f;                                       // gercek esitlik: donanim cifte yuvarladi
    const float lo = (static_cast<double>(g) < hi_f) ? g : f;
    const float hi = (static_cast<double>(g) < hi_f) ? f : g;
    return c > 0 ? hi : lo;
}

static int uxb_parse_num(const char* s, std::size_t n, int kind, int flags, uint64_t* bits) {
    *bits = 0;
    if (!s) n = 0;
    if (kind < 1 || kind > 10) return kUxbParseSyntax;
    const bool lax = (flags & kUxbParseLax) != 0;
    const char* p = s;
    const char* e = s + n;
    while (p < e && uxb_parse_ws(*p)) ++p;
    if (p == e) return kUxbParseEmpty;
    while (e > p && uxb_parse_ws(e[-1])) --e;
    const bool is_int = kind <= 8;
    const int width = is_int ? (8 << ((kind - 1) >> 1)) : 64;
    const bool is_signed = is_int && (kind & 1);
    auto finish = [&](const char* q) { return (lax || q == e) ? kUxbParseOk : kUxbParseSyntax; };

    // Tabanli yazim: &H &O &B (rakam sart) veya 0x 0o 0b (rakam yoksa ondalik "0" yoluna duser).
    int base = 0;
    const char* q = p;
    if (*p == '&' && p + 1 < e) {
        switch (p[1]) { case 'H': case 'h': base = 16; break; case 'O': case 'o': base = 8; break;
                        case 'B': case 'b': base = 2; break; default: break; }
        if (base == 0) return kUxbParseSyntax;
        q = p + 2;
    } else if (*p == '&') {
        return kUxbParseSyntax;
    } else if (*p == '0' && p + 2 < e) {
        int b = 0;
        switch (p[1]) { case 'x': case 'X': b = 16; break; case 'o': case 'O': b = 8; break;
                        case 'b': case 'B': b = 2; break; default: break; }
        if (b != 0 && p + 2 < e && uxb_val_hex(static_cast<unsigned char>(p[2])) >= 0 &&
            uxb_val_hex(static_cast<unsigned char>(p[2])) < b) { base = b; q = p + 2; }
    }
    if (base != 0) {
        uint64_t acc = 0;
        int nd = 0;
        bool over = false;
        const int shift = base == 16 ? 4 : base == 8 ? 3 : 1;
        for (; q < e; ++q) {
            const int d = uxb_val_hex(static_cast<unsigned char>(*q));
            if (d < 0 || d >= base) break;
            if (acc >> (64 - shift)) over = true;
            acc = (acc << shift) | static_cast<uint64_t>(d);
            ++nd;
        }
        if (nd == 0) return kUxbParseSyntax;
        const int st = finish(q);
        if (st) return st;
        if (over || (width < 64 && (acc >> width) != 0)) return kUxbParseRange;
        if (is_int) {
            if (is_signed && width < 64 && (acc >> (width - 1)) & 1u) acc |= ~uint64_t(0) << width;
            *bits = acc;
            return kUxbParseOk;
        }
        const int64_t sv = static_cast<int64_t>(acc);
        if (kind == 9) { const float f = static_cast<float>(sv); uint32_t u; std::memcpy(&u, &f, 4); *bits = u; }
        else { const double d = static_cast<double>(sv); std::memcpy(bits, &d, 8); }
        return kUxbParseOk;
    }

    q = p;
    bool neg = false;
    if (*q == '+' || *q == '-') { neg = (*q == '-'); ++q; }
    if (is_int) {
        uint64_t mag = 0;
        int nd = 0;
        bool over = false;
        for (; q < e && *q >= '0' && *q <= '9'; ++q, ++nd) {
            const uint64_t d = static_cast<uint64_t>(*q - '0');
            if (mag > (~uint64_t(0) - d) / 10) over = true; else mag = mag * 10 + d;
        }
        if (nd == 0) return kUxbParseSyntax;
        const int st = finish(q);
        if (st) return st;
        const uint64_t pos_max = is_signed ? (width == 64 ? uint64_t(INT64_MAX) : (uint64_t(1) << (width - 1)) - 1)
                                           : (width == 64 ? ~uint64_t(0) : (uint64_t(1) << width) - 1);
        const uint64_t neg_max = is_signed ? pos_max + 1 : 0;
        if (over || mag > (neg ? neg_max : pos_max)) return kUxbParseRange;
        *bits = neg ? uint64_t(0) - mag : mag;
        return kUxbParseOk;
    }

    char buf[kUxbParseSig + 64];
    std::size_t k = 0;
    long long dexp = 0;
    int nsig = 0, nd = 0;
    bool sticky = false, leading = true;
    for (; q < e && *q >= '0' && *q <= '9'; ++q) {
        ++nd;
        if (leading && *q == '0') continue;
        leading = false;
        if (nsig < kUxbParseSig) { buf[k++] = *q; ++nsig; } else { ++dexp; if (*q != '0') sticky = true; }
    }
    if (q < e && *q == '.') {
        for (++q; q < e && *q >= '0' && *q <= '9'; ++q) {
            ++nd;
            if (leading && *q == '0') { --dexp; continue; }
            leading = false;
            if (nsig < kUxbParseSig) { buf[k++] = *q; ++nsig; --dexp; } else if (*q != '0') sticky = true;
        }
    }
    if (nd == 0) return kUxbParseSyntax;
    if (q < e && (*q == 'e' || *q == 'E' || *q == 'd' || *q == 'D')) {
        const char* x = q + 1;
        bool eneg = false;
        long long ev = 0;
        int ed = 0;
        if (x < e && (*x == '+' || *x == '-')) { eneg = (*x == '-'); ++x; }
        for (; x < e && *x >= '0' && *x <= '9'; ++x, ++ed) if (ev < 100000000LL) ev = ev * 10 + (*x - '0');
        if (ed > 0) { dexp += eneg ? -ev : ev; q = x; }
    }
    const int st = finish(q);
    if (st) return st;
    if (nsig == 0) {
        if (kind == 9) { const float f = neg ? -0.0f : 0.0f; uint32_t u; std::memcpy(&u, &f, 4); *bits = u; }
        else { const double d = neg ? -0.0 : 0.0; std::memcpy(bits, &d, 8); }
        return kUxbParseOk;
    }
    if (sticky) { buf[k++] = '1'; --dexp; }
    if (dexp > 100000000LL) dexp = 100000000LL;
    if (dexp < -100000000LL) dexp = -100000000LL;
    const std::size_t ndig = k;
    std::snprintf(buf + k, sizeof(buf) - k, "e%lld", dexp);
    if (kind == 9) {
        const double d = std::strtod(buf, nullptr);
        float f = std::isinf(d) ? std::numeric_limits<float>::infinity() : uxb_parse_f32_exact(buf, ndig, dexp, d);
        if (std::isinf(f)) return kUxbParseRange;
        if (neg) f = -f;
        uint32_t u; std::memcpy(&u, &f, 4); *bits = u;
    } else {
        double d = std::strtod(buf, nullptr);
        if (std::isinf(d)) return kUxbParseRange;
        if (neg) d = -d;
        std::memcpy(bits, &d, 8);
    }
    return kUxbParseOk;
}
}  // namespace

// TIP-P2: VALI8..VALU64 / VALF32 / VALF64 ortak cekirdegi. Donus 0/6101/6102/6103; *bits tip bit deseni.
// Motor baglantisi (P2b) bu tek giris noktasini kullanir; NUL sonlu metin (VAL ile ayni sozlesme).
UXB_RT_API int32_t UXB_RT_CDECL __uxb_rt_parse_num(const char* text, int32_t kind, int32_t flags, uint64_t* bits) {
    uint64_t local = 0;
    const int st = uxb_parse_num(text, text ? std::strlen(text) : 0, kind, flags, &local);
    if (bits) *bits = local;
    return st;
}

// TIP-P2b: x64 MIR ve AST-x64 icin; kind 1..10, flags bit0 = LAX. Durum 0/6101/6102/6103.
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_parse_status(const char* text, int64_t kind, int64_t flags) {
    uint64_t bits = 0;
    return uxb_parse_num(text, text ? std::strlen(text) : 0, static_cast<int>(kind), static_cast<int>(flags), &bits);
}

// TIP-P2b: tamsayi turleri (1..8): isaret/sifir genisletilmis 64 bit desen RAX'ta; basarisizlikta 0.
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_parse_i64(const char* text, int64_t kind, int64_t flags) {
    uint64_t bits = 0;
    if (uxb_parse_num(text, text ? std::strlen(text) : 0, static_cast<int>(kind), static_cast<int>(flags), &bits) != 0) return 0;
    return static_cast<int64_t>(bits);
}

// TIP-P2b: F32 (9) / F64 (10) degeri XMM0'da double olarak; F32 degeri double'da tam temsil edilir
// (cagiran F32 hedefe cvtsd2ss ile kayipsiz yazar). Basarisizlikta 0.0.
UXB_RT_API double UXB_RT_CDECL __uxb_rt_parse_f64(const char* text, int64_t kind, int64_t flags) {
    uint64_t bits = 0;
    if (uxb_parse_num(text, text ? std::strlen(text) : 0, static_cast<int>(kind), static_cast<int>(flags), &bits) != 0) return 0.0;
    if (kind == 9) { float f; const uint32_t u = static_cast<uint32_t>(bits); std::memcpy(&f, &u, 4); return static_cast<double>(f); }
    double d; std::memcpy(&d, &bits, 8); return d;
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_val_i64(const char* value) {
    const UxbValResult r = uxb_val_parse(value);
    if (r.radix) return r.bits;
    // TIP-P0: NaN -> int64 donusumu C++'ta tanimsiz davranistir (static_cast). Sessiz deger uretilmez;
    // K-F requires an explicit 61xx error for invalid integer conversion (P4).
    // This retained integer adapter is not the public VAL F64 path; INT64_MIN is temporary, not that error contract.
    if (r.number != r.number) return INT64_MIN;
    if (r.number >= 9223372036854775807.0) return INT64_MAX;
    if (r.number <= -9223372036854775808.0) return INT64_MIN;
    return static_cast<int64_t>(r.number);
}
// S-179: the language's VAL() returns a Double (VAL("2.75") = 2.75, S-137's own AST fix already does
// this), not the truncated integer __uxb_rt_val_i64 gives. Native/legacy called __uxb_rt_val_i64 for
// VAL while the type registry (correctly) stamps VAL's result F64: the result's raw int64 bits then
// got read back through XMM0 as if they were already a double's bit pattern -- a silent wrong value
// (VAL("40") printed as the tiny denormal 40 decodes to, ~1.976e-322).
UXB_RT_API double UXB_RT_CDECL __uxb_rt_val_f64(const char* value) {
    return uxb_val_parse(value).number;  // S-737: "&H/&O/&B" ve "d" ussu dahil tek kural seti (yukarida)
}
UXB_RT_API const char* UXB_RT_CDECL __uxb_rt_str_i64(int64_t value) { return hold_text(std::to_string(value)); }
UXB_RT_API const char* UXB_RT_CDECL __uxb_rt_str_u64(int64_t value) { return hold_text(std::to_string(static_cast<uint64_t>(value))); }
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_asc(const char* value) {
    const std::string bytes = text_or_empty(value);
    if (bytes.empty()) return __uxb_rt_runtime_error_exit("ASC empty string");
    return static_cast<unsigned char>(bytes.front());
}
UXB_RT_API const char* UXB_RT_CDECL __uxb_rt_chr(int64_t value) {
    if (value < 0 || value > 255) {
        __uxb_rt_runtime_error_exit("CHR range error");
        return nullptr;
    }
    return hold_text(std::string(1, static_cast<char>(value)));
}
UXB_RT_API const char* UXB_RT_CDECL __uxb_rt_left(const char* value, int64_t count) {
    const std::string text = text_or_empty(value);
    return hold_text(text.substr(0, static_cast<std::size_t>(std::min<int64_t>(checked_count(count), text.size()))));
}
UXB_RT_API const char* UXB_RT_CDECL __uxb_rt_right(const char* value, int64_t count) {
    const std::string text = text_or_empty(value);
    const std::size_t length = static_cast<std::size_t>(std::min<int64_t>(checked_count(count), text.size()));
    return hold_text(text.substr(text.size() - length));
}
UXB_RT_API const char* UXB_RT_CDECL __uxb_rt_mid(const char* value, int64_t start, int64_t count) {
    const std::string text = text_or_empty(value);
    const std::size_t offset = static_cast<std::size_t>(std::max<int64_t>(1, start) - 1);
    if (offset >= text.size()) return hold_text("");
    if (count < 0) return hold_text(text.substr(offset));
    return hold_text(text.substr(offset, static_cast<std::size_t>(count)));
}
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_instr(const char* value, const char* needle, int64_t start) {
    const std::string text = text_or_empty(value);
    const std::string wanted = text_or_empty(needle);
    const std::size_t offset = static_cast<std::size_t>(std::max<int64_t>(1, start) - 1);
    const std::size_t found = text.find(wanted, offset);
    return found == std::string::npos ? 0 : static_cast<int64_t>(found + 1);
}
UXB_RT_API const char* UXB_RT_CDECL __uxb_rt_lcase(const char* value) {
    std::string text = text_or_empty(value);
    std::transform(text.begin(), text.end(), text.begin(), [](unsigned char c) { return static_cast<char>(std::tolower(c)); });
    return hold_text(std::move(text));
}
UXB_RT_API const char* UXB_RT_CDECL __uxb_rt_ucase(const char* value) {
    std::string text = text_or_empty(value);
    std::transform(text.begin(), text.end(), text.begin(), [](unsigned char c) { return static_cast<char>(std::toupper(c)); });
    return hold_text(std::move(text));
}
UXB_RT_API const char* UXB_RT_CDECL __uxb_rt_ltrim(const char* value) {
    std::string text = text_or_empty(value);
    text.erase(text.begin(), std::find_if(text.begin(), text.end(), [](unsigned char c) { return !std::isspace(c); }));
    return hold_text(std::move(text));
}
UXB_RT_API const char* UXB_RT_CDECL __uxb_rt_rtrim(const char* value) {
    std::string text = text_or_empty(value);
    text.erase(std::find_if(text.rbegin(), text.rend(), [](unsigned char c) { return !std::isspace(c); }).base(), text.end());
    return hold_text(std::move(text));
}
UXB_RT_API const char* UXB_RT_CDECL __uxb_rt_trim(const char* value) { return __uxb_rt_ltrim(__uxb_rt_rtrim(value)); }
UXB_RT_API const char* UXB_RT_CDECL __uxb_rt_space(int64_t count) { return hold_text(std::string(static_cast<std::size_t>(checked_count(count)), ' ')); }
UXB_RT_API const char* UXB_RT_CDECL __uxb_rt_string(int64_t count, int64_t code) {
    if (count < 0) __uxb_rt_runtime_error_exit("STRING count must be >= 0");
    if (count > 65535) __uxb_rt_runtime_error_exit("STRING count too large");
    if (code < 0 || code > 255) __uxb_rt_runtime_error_exit("STRING char code range error");
    return hold_text(std::string(static_cast<std::size_t>(count), static_cast<char>(code)));
}
UXB_RT_API const char* UXB_RT_CDECL __uxb_rt_string_text(int64_t count, const char* text) {
    const std::string snapshot = text_or_empty(text);
    if (snapshot.empty()) __uxb_rt_runtime_error_exit("STRING char arg empty");
    return __uxb_rt_string(count, static_cast<unsigned char>(snapshot[0]));
}
UXB_RT_API const char* UXB_RT_CDECL __uxb_rt_hex(int64_t value) { std::ostringstream out; out << std::uppercase << std::hex << value; return hold_text(out.str()); }
UXB_RT_API const char* UXB_RT_CDECL __uxb_rt_oct(int64_t value) { std::ostringstream out; out << std::oct << value; return hold_text(out.str()); }
UXB_RT_API const char* UXB_RT_CDECL __uxb_rt_bin(int64_t value) {
    uint64_t bits = static_cast<uint64_t>(value);
    if (bits == 0) return hold_text("0");
    std::string out;
    while (bits) { out.push_back((bits & 1) ? '1' : '0'); bits >>= 1; }
    std::reverse(out.begin(), out.end());
    return hold_text(std::move(out));
}
UXB_RT_API const char* UXB_RT_CDECL __uxb_rt_str_concat(const char* left, const char* right) { return hold_text(text_or_empty(left) + text_or_empty(right)); }
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_str_compare(const char* left, const char* right) {
    const int result = text_or_empty(left).compare(text_or_empty(right));
    return result < 0 ? -1 : (result > 0 ? 1 : 0);
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_memcopy(void* dst, const void* src, int64_t bytes) {
    if (!dst || !src || bytes < 0) return 0;
    std::memmove(dst, src, static_cast<std::size_t>(bytes));
    return bytes;
}
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_memfill(void* dst, int64_t value, int64_t bytes) {
    if (!dst || bytes < 0) return 0;
    std::memset(dst, static_cast<unsigned char>(value), static_cast<std::size_t>(bytes));
    return bytes;
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_array_resize(int64_t* descriptor, int64_t lower, int64_t upper, uint64_t flags) {
    // Compiler-private release/reset mode. Epilog callers already dropped
    // cells using their layout; bit 62 additionally retires remaining owners
    // for repeated empty DIM. Free in this allocator module in both modes.
    if (flags & (1ULL << 63)) {
        const uint64_t stride = flags & 0xffffffffULL;
        if (!descriptor || !stride) return __uxb_rt_runtime_error_exit("array invalid release descriptor or stride");
        void* old = reinterpret_cast<void*>(descriptor[0]);
        if ((flags & (1ULL << 62)) && old && descriptor[2] >= descriptor[1]) {
            try {
                std::lock_guard<std::mutex> lock(owned_text_mutex);
                const auto oldBase = reinterpret_cast<uintptr_t>(old);
                const uint64_t oldCount = static_cast<uint64_t>(descriptor[2] - descriptor[1]) + 1;
                auto& table = owned_texts();
                for (auto it = table.begin(); it != table.end();) {
                    const auto owner = reinterpret_cast<uintptr_t>(it->second.owner);
                    if (owner >= oldBase && (owner - oldBase) / stride < oldCount) {
                        std::free(const_cast<char*>(it->first));
                        it = table.erase(it);
                    } else {
                        ++it;
                    }
                }
            } catch (const std::bad_alloc&) {
                return __uxb_rt_runtime_error_exit("array ownership registration failed");
            }
        }
        std::free(old);
        descriptor[0] = 0;
        descriptor[1] = 0;
        descriptor[2] = -1;
        return 0;
    }
    const uint64_t stride = flags & 0xffffffffULL;
    if (!descriptor || !stride || lower < INT32_MIN || upper > INT32_MAX || upper < lower)
        return __uxb_rt_runtime_error_exit("array invalid bounds or descriptor");
    const uint64_t count = static_cast<uint64_t>(upper - lower) + 1;
    if (count > 0x7fffffffULL / stride)
        return __uxb_rt_runtime_error_exit("array byte size overflow");
    void* block = std::calloc(static_cast<std::size_t>(count), static_cast<std::size_t>(stride));
    if (!block) return __uxb_rt_runtime_error_exit("array memory allocation failed");
    void* old = reinterpret_cast<void*>(descriptor[0]);
    if (old && (flags & (1ULL << 32))) {
        const int64_t lo = std::max(lower, descriptor[1]);
        const int64_t hi = std::min(upper, descriptor[2]);
        if (hi >= lo) std::memcpy(static_cast<char*>(block) + (lo - lower) * stride,
                                 static_cast<const char*>(old) + (lo - descriptor[1]) * stride,
                                 static_cast<std::size_t>((hi - lo + 1) * stride));
    }
    // STRING owners are addresses inside the old element block. PRESERVE
    // moves those cells: rebind surviving owners, retire discarded cells.
    // Numeric/reference arrays have no matching entries and are unchanged.
    if (old && descriptor[2] >= descriptor[1]) {
        try {
            std::lock_guard<std::mutex> lock(owned_text_mutex);
            const auto oldBase = reinterpret_cast<uintptr_t>(old);
            const uint64_t oldCount = static_cast<uint64_t>(descriptor[2] - descriptor[1]) + 1;
            auto& table = owned_texts();
            for (auto it = table.begin(); it != table.end();) {
                const auto owner = reinterpret_cast<uintptr_t>(it->second.owner);
                if (owner >= oldBase && (owner - oldBase) / stride < oldCount) {
                    const uint64_t offset = owner - oldBase;
                    const int64_t index = descriptor[1] + static_cast<int64_t>(offset / stride);
                    if ((flags & (1ULL << 32)) && index >= lower && index <= upper) {
                        it->second.owner = static_cast<char*>(block) + (index - lower) * stride + offset % stride;
                        ++it;
                    } else {
                        std::free(const_cast<char*>(it->first));
                        it = table.erase(it);
                    }
                } else {
                    ++it;
                }
            }
        } catch (const std::bad_alloc&) {
            std::free(block);
            return __uxb_rt_runtime_error_exit("array ownership registration failed");
        }
    }
    descriptor[0] = reinterpret_cast<int64_t>(block);
    descriptor[1] = lower;
    descriptor[2] = upper;
    std::free(old);
    return static_cast<int64_t>(count);
}
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_peek_i64(const int64_t* address) { return address ? *address : 0; }
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_poke_i64(int64_t* address, int64_t value) { if (!address) return 0; *address = value; return value; }
UXB_RT_API const char* UXB_RT_CDECL __uxb_rt_mem_read_sequence(const void* address, int64_t length) {
    if (!address || length < 0) return nullptr;
    const auto* bytes = static_cast<const unsigned char*>(address);
    return hold_text(std::string(reinterpret_cast<const char*>(bytes), static_cast<std::size_t>(length)));
}
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_mem_write_sequence(void* address, const char* source, int64_t length) {
    if (!address || !source || length < 0) return 0;
    std::memcpy(address, source, static_cast<std::size_t>(length));
    return length;
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_file_open(const char* path, const char* mode, int64_t channel, int64_t recordLength) {
    // BASIC file channels are a closed public range: 1..255.  Accepting 0 or
    // an arbitrary positive key here made native x64 silently succeed where
    // AST/MIR correctly report UXB_FILE_ERR_BAD_CHANNEL (S-625).
    if (!path || !mode || channel < 1 || channel > 255) return 0;
    std::lock_guard<std::mutex> lock(file_mutex);
    if (std::FILE* old = channel_file(channel)) std::fclose(old);
    // S-146 adim 2: BASIC kip sozcukleri C fopen kiplerine cevrilir (onceden "OUTPUT" dogrudan fopen'a
    // gidiyor, dosya hic acilmiyordu). C kipi ("w", "rb" ...) verilmisse oldugu gibi kullanilir.
    const std::string m = text_or_empty(mode);
    std::string mu;
    for (char c : m) mu.push_back(static_cast<char>(std::toupper(static_cast<unsigned char>(c))));
    std::FILE* file = nullptr;
    if (mu == "OUTPUT" || mu == "O") file = std::fopen(path, "w");
    else if (mu == "INPUT" || mu == "I" || mu == "IN") file = std::fopen(path, "r");
    else if (mu == "APPEND" || mu == "A") file = std::fopen(path, "a");
    else if (mu == "BINARY" || mu == "B" || mu == "RANDOM" || mu == "R") {
        file = std::fopen(path, "r+b");
        if (!file) file = std::fopen(path, "w+b");
    } else {
        file = std::fopen(path, mode);
    }
    if (!file) { files.erase(channel); return 0; }
    record_width[channel] = (mu == "RANDOM" || mu == "R") ? (recordLength > 0 ? recordLength : 4) : 0;
    files[channel] = file;
    return 1;
}
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_file_close(int64_t channel) {
    std::lock_guard<std::mutex> lock(file_mutex);
    std::FILE* file = channel_file(channel);
    if (!file) return 0;
    const int result = std::fclose(file);
    files.erase(channel);
    return result == 0 ? 1 : 0;
}
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_file_seek(int64_t channel, int64_t position) {
    std::lock_guard<std::mutex> lock(file_mutex);
    std::FILE* file = channel_file(channel);
    if (!file) return -1;
    if (!seek_record(file, channel, position)) return -1;
    return static_cast<int64_t>(std::ftell(file));
}
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_file_eof(int64_t channel) {
    std::lock_guard<std::mutex> lock(file_mutex);
    std::FILE* file = channel_file(channel);
    if (!file) return -1;
    const int ch = std::fgetc(file);
    if (ch == EOF) return -1;
    std::ungetc(ch, file);
    return 0;
}
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_file_lof(int64_t channel) {
    std::lock_guard<std::mutex> lock(file_mutex);
    std::FILE* file = channel_file(channel);
    if (!file) return -1;
    const long current = std::ftell(file);
    if (std::fseek(file, 0, SEEK_END) != 0) return -1;
    const long length = std::ftell(file);
    std::fseek(file, current, SEEK_SET);
    return static_cast<int64_t>(length);
}
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_file_get(int64_t channel, int64_t position, int64_t bytes) {
    std::lock_guard<std::mutex> lock(file_mutex);
    std::FILE* file = channel_file(channel);
    if (!file) return -1;
    if (!seek_record(file, channel, position)) return -1;
    const auto count = static_cast<std::size_t>(transfer_width(channel, bytes));
    int32_t value = 0;
    if (!count || std::fread(&value, 1, count, file) != count) return -1;
    return value;
}
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_file_put(int64_t channel, int64_t position, int64_t bytes, int64_t value) {
    std::lock_guard<std::mutex> lock(file_mutex);
    std::FILE* file = channel_file(channel);
    if (!file) return 0;
    if (!seek_record(file, channel, position)) return 0;
    const auto count = static_cast<std::size_t>(transfer_width(channel, bytes));
    return std::fwrite(&value, 1, count, file) == count ? static_cast<int64_t>(count) : 0;
}
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_file_delete(const char* path) { return path && std::remove(path) == 0 ? 1 : 0; }
// S-146 adim 2: metin dosyasi PRINT # / INPUT # (yorumlayicilarla ayni bicim). Satir, is parcacigina
// ozel tamponda birlesir ve dosyaya TEK kilit altinda yazilir: gorevlerin satirlari karismaz.
// Ayrac: ";" hicbir sey, "," sekme, " " bosluk; son ayrac ";" ya da "," degilse satir sonu yazilir.
namespace {
thread_local std::string tl_filePrintBuffer;
thread_local int64_t tl_filePrintChannel = -1;
thread_local std::string tl_filePrintLastSep;
}  // namespace

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_file_print_begin(int64_t channel) {
    tl_filePrintBuffer.clear();
    tl_filePrintChannel = channel;
    tl_filePrintLastSep.clear();
    return 0;
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_file_print_text(const char* text, const char* sep) {
    tl_filePrintBuffer += text_or_empty(text);
    tl_filePrintLastSep = text_or_empty(sep);
    if (tl_filePrintLastSep == ",") tl_filePrintBuffer += '\t';
    else if (tl_filePrintLastSep == " ") tl_filePrintBuffer += ' ';
    return 0;
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_file_print_end(void) {
    const bool raw = (tl_filePrintLastSep == ";" || tl_filePrintLastSep == ",");
    std::lock_guard<std::mutex> lock(file_mutex);
    std::FILE* file = channel_file(tl_filePrintChannel);
    tl_filePrintChannel = -1;
    if (!file) return 0;
    if (!tl_filePrintBuffer.empty()) std::fwrite(tl_filePrintBuffer.data(), 1, tl_filePrintBuffer.size(), file);
    if (!raw) std::fputc('\n', file);
    tl_filePrintBuffer.clear();
    return 1;
}

// INPUT #: bir satir (satir sonu olmadan); dosya sonunda bos metin.
UXB_RT_API const char* UXB_RT_CDECL __uxb_rt_file_input_line(int64_t channel) {
    std::string line;
    {
        std::lock_guard<std::mutex> lock(file_mutex);
        std::FILE* file = channel_file(channel);
        if (file) {
            int ch;
            while ((ch = std::fgetc(file)) != EOF) {
                if (ch == '\n') break;
                if (ch != '\r') line.push_back(static_cast<char>(ch));
            }
        }
    }
    return hold_text(line);
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_sqrt_i64(int64_t value) { return value < 0 ? 0 : static_cast<int64_t>(std::sqrt(static_cast<double>(value))); }
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_sin_i64(int64_t value) { return static_cast<int64_t>(std::sin(static_cast<double>(value))); }
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_cos_i64(int64_t value) { return static_cast<int64_t>(std::cos(static_cast<double>(value))); }
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_tan_i64(int64_t value) { return static_cast<int64_t>(std::tan(static_cast<double>(value))); }
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_atn_i64(int64_t value) { return static_cast<int64_t>(std::atan(static_cast<double>(value))); }
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_log_i64(int64_t value) { return value <= 0 ? 0 : static_cast<int64_t>(std::log(static_cast<double>(value))); }
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_exp_i64(int64_t value) { return static_cast<int64_t>(std::exp(static_cast<double>(value))); }
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_pow_i64(int64_t left, int64_t right) { return static_cast<int64_t>(std::pow(static_cast<double>(left), static_cast<double>(right))); }
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_assert_i64(int64_t condition) {
    if (condition) return condition;
    std::fputs("uXBasic ASSERT failed\n", stderr);
    std::fflush(stderr);
    std::abort();
}
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_host_call(const char* name) { return __uxb_rt_host_call4(name, 0, 0, 0); }
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_host_call4(const char* name, int64_t a, int64_t b, int64_t c) {
    std::string normalized = text_or_empty(name);
    std::transform(normalized.begin(), normalized.end(), normalized.begin(), [](unsigned char c) { return static_cast<char>(std::toupper(c)); });
    if (normalized == "ITER_CREATE") return iterator_create_native(a, reinterpret_cast<const char*>(b), reinterpret_cast<const char*>(c));
    if (normalized == "ITER_NEXT") return iterator_next_native(a);
    if (normalized == "ITER_HASVALUE") return iterator_has_value_native(a);
    if (normalized == "ITER_AUX") return iterator_aux_native(a);
    if (normalized == "ITER_CLOSE") return iterator_close_native(a);
    return host_task_call(normalized, a, b);
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_data_append(const char* label, int64_t value) {
    const std::string key = data_label_or_empty(label);
    if (!key.empty() && data_labels.find(key) == data_labels.end()) data_labels.emplace(key, data_items.size());
    data_items.push_back(value);
    return value;
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_data_read(void) {
    if (data_cursor >= data_items.size()) return __uxb_rt_runtime_error_exit("UXB_DATA_EXHAUSTED");
    return data_items[data_cursor++];
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_data_restore(const char* label) {
    const std::string key = data_label_or_empty(label);
    if (key.empty()) { data_cursor = 0; return 0; }
    const auto it = data_labels.find(key);
    if (it == data_labels.end()) return __uxb_rt_runtime_error_exit((std::string("UXB_DATA_LABEL_UNKNOWN: ") + key).c_str());
    data_cursor = it->second;
    return 0;
}

// S-019 native LIST/DICT/SET C ABI. Every function here is a pure library
// call: it never prints, never exits, never aborts -- on failure (invalid
// handle, wrong-kind handle, out-of-range index, missing key) it returns a
// plain 0/-1 status and leaves the collection untouched. The emitted x64 code
// is responsible for checking that status and, on failure, calling
// __uxb_rt_runtime_error_exit itself with a message naming the failed
// operation -- this keeps "how a runtime error is reported" a single,
// generic, compiler-owned concern instead of duplicating print+exit logic
// inside every collection accessor.
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_list_new(void) { return collection_new("LIST"); }
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_dict_new(void) { return collection_new("DICT"); }
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_set_new(void) { return collection_new("SET"); }

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_list_len(int64_t handle) {
    std::lock_guard<std::mutex> lock(collections_mutex);
    UxbCollection* c = collection_at(handle, "LIST");
    return c ? static_cast<int64_t>(c->values.size()) : -1;
}
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_dict_len(int64_t handle) {
    std::lock_guard<std::mutex> lock(collections_mutex);
    UxbCollection* c = collection_at(handle, "DICT");
    return c ? static_cast<int64_t>(c->keys.size()) : -1;
}
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_set_len(int64_t handle) {
    std::lock_guard<std::mutex> lock(collections_mutex);
    UxbCollection* c = collection_at(handle, "SET");
    return c ? static_cast<int64_t>(c->keys.size()) : -1;
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_list_get(int64_t handle, int64_t index, int64_t* out_value) {
    std::lock_guard<std::mutex> lock(collections_mutex);
    UxbCollection* c = collection_at(handle, "LIST");
    if (!c || index < 0 || static_cast<std::size_t>(index) >= c->values.size()) return 0;
    return collection_value_to_packed_out(c->values[static_cast<std::size_t>(index)], out_value);
}
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_list_set(int64_t handle, int64_t index, int64_t kind, int64_t packed_value) {
    std::lock_guard<std::mutex> lock(collections_mutex);
    UxbCollection* c = collection_at(handle, "LIST");
    if (!c || index < 0 || static_cast<std::size_t>(index) >= c->values.size() || kind < 1 || kind > 3) return 0;
    collection_value_from_packed(c->values[static_cast<std::size_t>(index)], kind, packed_value);
    return 1;
}
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_list_add(int64_t handle, int64_t kind, int64_t packed_value) {
    std::lock_guard<std::mutex> lock(collections_mutex);
    UxbCollection* c = collection_at(handle, "LIST");
    if (!c || kind < 1 || kind > 3) return 0;
    UxbCollValue v;
    collection_value_from_packed(v, kind, packed_value);
    c->values.push_back(std::move(v));
    return 1;
}
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_list_remove(int64_t handle, int64_t index) {
    std::lock_guard<std::mutex> lock(collections_mutex);
    UxbCollection* c = collection_at(handle, "LIST");
    if (!c || index < 0 || static_cast<std::size_t>(index) >= c->values.size()) return 0;
    c->values.erase(c->values.begin() + static_cast<std::ptrdiff_t>(index));
    return 1;
}
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_list_clear(int64_t handle) {
    std::lock_guard<std::mutex> lock(collections_mutex);
    UxbCollection* c = collection_at(handle, "LIST");
    if (!c) return 0;
    c->values.clear();
    return 1;
}

namespace {
// -1 when not found. Caller must hold collections_mutex.
std::ptrdiff_t collection_key_index(const UxbCollection& c, const std::string& key) {
    for (std::size_t i = 0; i < c.keys.size(); ++i) {
        if (c.keys[i] == key) return static_cast<std::ptrdiff_t>(i);
    }
    return -1;
}
}  // namespace

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_dict_has(int64_t handle, const char* key) {
    std::lock_guard<std::mutex> lock(collections_mutex);
    UxbCollection* c = collection_at(handle, "DICT");
    if (!c) return 0;
    // -1, not 1: matches the interpreters' own BOOL(true) representation
    // (FreeBASIC's native boolean TRUE is -1, all bits set), which is what a
    // BASIC program actually observes from e.g. CINT(DICTHAS(...)).
    return collection_key_index(*c, text_or_empty(key)) >= 0 ? -1 : 0;
}
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_dict_get(int64_t handle, const char* key, int64_t* out_value) {
    std::lock_guard<std::mutex> lock(collections_mutex);
    UxbCollection* c = collection_at(handle, "DICT");
    if (!c) return 0;
    const std::ptrdiff_t idx = collection_key_index(*c, text_or_empty(key));
    if (idx < 0) return 0;
    return collection_value_to_packed_out(c->values[static_cast<std::size_t>(idx)], out_value);
}
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_dict_set(int64_t handle, const char* key, int64_t kind, int64_t packed_value) {
    std::lock_guard<std::mutex> lock(collections_mutex);
    UxbCollection* c = collection_at(handle, "DICT");
    if (!c || kind < 1 || kind > 3) return 0;
    const std::string keyText = text_or_empty(key);
    const std::ptrdiff_t idx = collection_key_index(*c, keyText);
    if (idx >= 0) {
        // DICTSET on an existing key overwrites in place -- it does not move
        // the key to the end of insertion order (matches
        // mir_interp_collections.fbs's DICTSET exactly).
        collection_value_from_packed(c->values[static_cast<std::size_t>(idx)], kind, packed_value);
        return 1;
    }
    UxbCollValue v;
    collection_value_from_packed(v, kind, packed_value);
    c->keys.push_back(keyText);
    c->values.push_back(std::move(v));
    return 1;
}
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_dict_clear(int64_t handle) {
    std::lock_guard<std::mutex> lock(collections_mutex);
    UxbCollection* c = collection_at(handle, "DICT");
    if (!c) return 0;
    c->keys.clear();
    c->values.clear();
    return 1;
}
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_dict_key_at(int64_t handle, int64_t index, const char** out_key) {
    std::lock_guard<std::mutex> lock(collections_mutex);
    UxbCollection* c = collection_at(handle, "DICT");
    if (!c || index < 0 || static_cast<std::size_t>(index) >= c->keys.size()) return 0;
    if (out_key) *out_key = hold_text(c->keys[static_cast<std::size_t>(index)]);
    return 1;
}
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_dict_value_at(int64_t handle, int64_t index, int64_t* out_value) {
    std::lock_guard<std::mutex> lock(collections_mutex);
    UxbCollection* c = collection_at(handle, "DICT");
    if (!c || index < 0 || static_cast<std::size_t>(index) >= c->values.size()) return 0;
    return collection_value_to_packed_out(c->values[static_cast<std::size_t>(index)], out_value);
}

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_set_has(int64_t handle, const char* member) {
    std::lock_guard<std::mutex> lock(collections_mutex);
    UxbCollection* c = collection_at(handle, "SET");
    if (!c) return 0;
    // -1, not 1: see __uxb_rt_dict_has's comment.
    return collection_key_index(*c, text_or_empty(member)) >= 0 ? -1 : 0;
}
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_set_add(int64_t handle, const char* member) {
    std::lock_guard<std::mutex> lock(collections_mutex);
    UxbCollection* c = collection_at(handle, "SET");
    if (!c) return 0;
    const std::string memberText = text_or_empty(member);
    if (collection_key_index(*c, memberText) < 0) c->keys.push_back(memberText);
    return 1;
}
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_set_remove(int64_t handle, const char* member) {
    std::lock_guard<std::mutex> lock(collections_mutex);
    UxbCollection* c = collection_at(handle, "SET");
    if (!c) return 0;
    // Matches mir_interp_collections.fbs's SETREMOVE: removing an absent
    // member is a successful no-op, not an error.
    const std::ptrdiff_t idx = collection_key_index(*c, text_or_empty(member));
    if (idx >= 0) c->keys.erase(c->keys.begin() + idx);
    return 1;
}
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_set_clear(int64_t handle) {
    std::lock_guard<std::mutex> lock(collections_mutex);
    UxbCollection* c = collection_at(handle, "SET");
    if (!c) return 0;
    c->keys.clear();
    return 1;
}
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_set_member_at(int64_t handle, int64_t index, const char** out_member) {
    std::lock_guard<std::mutex> lock(collections_mutex);
    UxbCollection* c = collection_at(handle, "SET");
    if (!c || index < 0 || static_cast<std::size_t>(index) >= c->keys.size()) return 0;
    if (out_member) *out_member = hold_text(c->keys[static_cast<std::size_t>(index)]);
    return 1;
}

// STR() / concatenation / DICT-SET key text of an F64 value: the language's
// floating text rule (format_float_text, S-142b), identical to what the
// interpreters print. S-047 (Codex) fixed a 6-digit "%g" here that made distinct
// keys such as 1.0000001 and 1.0000002 collide; 16 significant digits keep
// them apart and match the interpreters' own key text. Negative zero reads "0",
// so -0.0 and 0.0 can never be two different keys.
UXB_RT_API const char* UXB_RT_CDECL __uxb_rt_str_f64(double value) {
    return hold_text(format_f64_text(value));
}

// Generic controlled-error exit for emitted x64 code: prints a message (the
// TR/EN diagnostic text the compiler already generates at the call site) and
// exits cleanly with a non-zero code. Deliberately NOT called by any of the
// collection accessors above -- only the emitter calls this, after it has
// already checked a 0/-1 status for itself. Uses std::exit (unwinds C++
// destructors, flushes streams), not std::abort (SIGABRT / no cleanup), since
// this is an ordinary, expected language-level runtime error, not a fatal
// internal-invariant violation.
UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_runtime_error_exit(const char* message) {
    uxb::console_flush_current_thread();
    std::fputs(message ? message : "uXBasic runtime error", stderr);
    std::fputc('\n', stderr);
    std::fflush(stderr);
    std::exit(1);
}
