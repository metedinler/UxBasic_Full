// Test-only runtime translation unit. Compile this instead of mir.cpp, never
// alongside it: both language STRING operations and probes use the same map.
// The production source and DLL ABI remain unchanged.
#define __uxb_rt_array_resize ProbeProductionArrayResize
#include "../../../native/uxb_runtime/uxb_runtime_mir.cpp"
#undef __uxb_rt_array_resize

// Observe actual production array allocations/releases, without adding a
// registry or counters to the production DLL. The wrapper serializes only
// this test build; it is not a concurrency-performance measurement.
static std::mutex probe_array_mutex;
static std::unordered_map<void*, uint64_t> probe_array_blocks;

UXB_RT_API int64_t UXB_RT_CDECL __uxb_rt_array_resize(int64_t* descriptor, int64_t lower, int64_t upper, uint64_t flags) {
    std::lock_guard<std::mutex> lock(probe_array_mutex);
    void* old = descriptor ? reinterpret_cast<void*>(descriptor[0]) : nullptr;
    const int64_t result = ProbeProductionArrayResize(descriptor, lower, upper, flags);
    if (old) probe_array_blocks.erase(old);
    if (descriptor && descriptor[0]) {
        const auto count = static_cast<uint64_t>(descriptor[2] - descriptor[1]) + 1;
        probe_array_blocks[reinterpret_cast<void*>(descriptor[0])] = count * (flags & 0xffffffffULL);
    }
    return result;
}

UXB_RT_API int64_t UXB_RT_CDECL ProbeArrayCount(void) {
    std::lock_guard<std::mutex> lock(probe_array_mutex);
    return static_cast<int64_t>(probe_array_blocks.size());
}

UXB_RT_API int64_t UXB_RT_CDECL ProbeArrayBytes(void) {
    std::lock_guard<std::mutex> lock(probe_array_mutex);
    uint64_t bytes = 0;
    for (const auto& block : probe_array_blocks) bytes += block.second;
    return static_cast<int64_t>(bytes);
}

UXB_RT_API int64_t UXB_RT_CDECL ProbeOwnedCount(void) {
    std::lock_guard<std::mutex> lock(owned_text_mutex);
    return static_cast<int64_t>(owned_texts().size());
}

UXB_RT_API int64_t UXB_RT_CDECL ProbeOwnedBytes(void) {
    std::lock_guard<std::mutex> lock(owned_text_mutex);
    std::size_t bytes = 0;
    for (const auto& entry : owned_texts()) {
        // Count the allocation payload, including the trailing C ABI zero.
        // Embedded zeros are already covered by the recorded STRING length.
        bytes += entry.second.length + 1;
    }
    return static_cast<int64_t>(bytes);
}
