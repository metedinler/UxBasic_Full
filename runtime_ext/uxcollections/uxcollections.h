#ifndef UXCOLLECTIONS_H
#define UXCOLLECTIONS_H
#include <stdint.h>
#if defined(_WIN32)
#define UXC_API __declspec(dllimport)
#else
#define UXC_API
#endif
#ifdef __cplusplus
extern "C" {
#endif
UXC_API int uxcollections_version(void);
UXC_API int uxcollections_uses_glib(void);

/* LIST */
UXC_API void* uxc_list_new(void);
UXC_API void uxc_list_free(void*);
UXC_API int64_t uxc_list_count(void*);
UXC_API void uxc_list_clear(void*);
UXC_API void uxc_list_push_i64(void*,int64_t);
UXC_API void uxc_list_push_f64(void*,double);
UXC_API void uxc_list_push_str(void*,const char*);
UXC_API int uxc_list_remove_at(void*,int64_t);
UXC_API int64_t uxc_list_get_i64(void*,int64_t);
UXC_API double uxc_list_get_f64(void*,int64_t);
UXC_API const char* uxc_list_get_str(void*,int64_t);
UXC_API int uxc_list_set_i64(void*,int64_t,int64_t);
UXC_API int uxc_list_set_f64(void*,int64_t,double);
UXC_API int uxc_list_set_str(void*,int64_t,const char*);
UXC_API int uxc_list_get_kind(void*,int64_t);

/* LIST: sorting */
UXC_API void uxc_list_sort(void*);
UXC_API void uxc_list_sort_alpha(void*);
UXC_API void uxc_list_reverse(void*);

/* LIST: statistics */
UXC_API double uxc_list_sum(void*);
UXC_API double uxc_list_average(void*);
UXC_API double uxc_list_min(void*);
UXC_API double uxc_list_max(void*);
UXC_API double uxc_list_range(void*);
UXC_API double uxc_list_median(void*);
UXC_API double uxc_list_percentile(void*,double);
UXC_API double uxc_list_variance(void*);
UXC_API double uxc_list_stddev(void*);
UXC_API double uxc_list_stderr(void*);
UXC_API double uxc_list_mode(void*);

/* LIST: text */
UXC_API const char* uxc_list_join(void*,const char*);
UXC_API void* uxc_list_split_to_list(const char*,const char*);
UXC_API void* uxc_list_to_upper(void*);
UXC_API void* uxc_list_to_lower(void*);
UXC_API void* uxc_list_capitalize(void*);
UXC_API void* uxc_list_trim(void*);
UXC_API void* uxc_list_filter_by_prefix(void*,const char*);
UXC_API void* uxc_list_filter_by_suffix(void*,const char*);
UXC_API void* uxc_list_filter_contains(void*,const char*);

/* LIST: search / structural */
UXC_API int64_t uxc_list_index_of_i64(void*,int64_t);
UXC_API int64_t uxc_list_index_of_f64(void*,double);
UXC_API int64_t uxc_list_index_of_str(void*,const char*);
UXC_API int uxc_list_contains_i64(void*,int64_t);
UXC_API int uxc_list_contains_f64(void*,double);
UXC_API int uxc_list_contains_str(void*,const char*);
UXC_API int64_t uxc_list_count_value_i64(void*,int64_t);
UXC_API int64_t uxc_list_count_value_f64(void*,double);
UXC_API int64_t uxc_list_count_value_str(void*,const char*);
UXC_API void* uxc_list_slice(void*,int64_t,int64_t);
UXC_API void uxc_list_extend(void*,void*);
UXC_API int uxc_list_insert_at_i64(void*,int64_t,int64_t);
UXC_API int uxc_list_insert_at_f64(void*,int64_t,double);
UXC_API int uxc_list_insert_at_str(void*,int64_t,const char*);
UXC_API void* uxc_list_unique(void*);
UXC_API void* uxc_list_clone(void*);

/* STACK */
UXC_API void* uxc_stack_new(void);
UXC_API void uxc_stack_free(void*);
UXC_API int64_t uxc_stack_count(void*);
UXC_API void uxc_stack_push_i64(void*,int64_t);
UXC_API void uxc_stack_push_f64(void*,double);
UXC_API void uxc_stack_push_str(void*,const char*);
UXC_API int64_t uxc_stack_pop_i64(void*);
UXC_API double uxc_stack_pop_f64(void*);
UXC_API const char* uxc_stack_pop_str(void*);
UXC_API int uxc_stack_peek_kind(void*);
UXC_API int64_t uxc_stack_peek_i64(void*);
UXC_API double uxc_stack_peek_f64(void*);
UXC_API const char* uxc_stack_peek_str(void*);
UXC_API int uxc_stack_is_empty(void*);
UXC_API void uxc_stack_clear(void*);
UXC_API void* uxc_stack_clone(void*);
UXC_API int uxc_stack_contains_i64(void*,int64_t);
UXC_API int uxc_stack_contains_f64(void*,double);
UXC_API int uxc_stack_contains_str(void*,const char*);
UXC_API void* uxc_stack_to_list(void*);
UXC_API void uxc_stack_push_range(void*,void*);

/* QUEUE */
UXC_API void* uxc_queue_new(void);
UXC_API void uxc_queue_free(void*);
UXC_API int64_t uxc_queue_count(void*);
UXC_API void uxc_queue_push_i64(void*,int64_t);
UXC_API void uxc_queue_push_f64(void*,double);
UXC_API void uxc_queue_push_str(void*,const char*);
UXC_API int64_t uxc_queue_pop_i64(void*);
UXC_API double uxc_queue_pop_f64(void*);
UXC_API const char* uxc_queue_pop_str(void*);
UXC_API int uxc_queue_peek_kind(void*);
UXC_API int64_t uxc_queue_peek_i64(void*);
UXC_API double uxc_queue_peek_f64(void*);
UXC_API const char* uxc_queue_peek_str(void*);
UXC_API int uxc_queue_is_empty(void*);
UXC_API void uxc_queue_clear(void*);
UXC_API void* uxc_queue_clone(void*);
UXC_API int uxc_queue_contains_i64(void*,int64_t);
UXC_API int uxc_queue_contains_f64(void*,double);
UXC_API int uxc_queue_contains_str(void*,const char*);
UXC_API void* uxc_queue_to_list(void*);
UXC_API void uxc_queue_push_range(void*,void*);

/* DEQUE */
UXC_API void* uxc_deque_new(void);
UXC_API void uxc_deque_free(void*);
UXC_API int64_t uxc_deque_count(void*);
UXC_API void uxc_deque_push_front_i64(void*,int64_t);
UXC_API void uxc_deque_push_back_i64(void*,int64_t);
UXC_API void uxc_deque_push_front_f64(void*,double);
UXC_API void uxc_deque_push_back_f64(void*,double);
UXC_API void uxc_deque_push_front_str(void*,const char*);
UXC_API void uxc_deque_push_back_str(void*,const char*);
UXC_API int64_t uxc_deque_pop_front_i64(void*);
UXC_API int64_t uxc_deque_pop_back_i64(void*);
UXC_API double uxc_deque_pop_front_f64(void*);
UXC_API double uxc_deque_pop_back_f64(void*);
UXC_API const char* uxc_deque_pop_front_str(void*);
UXC_API const char* uxc_deque_pop_back_str(void*);
UXC_API int uxc_deque_peek_front_kind(void*);
UXC_API int uxc_deque_peek_back_kind(void*);
UXC_API int64_t uxc_deque_peek_front_i64(void*);
UXC_API double uxc_deque_peek_front_f64(void*);
UXC_API const char* uxc_deque_peek_front_str(void*);
UXC_API int64_t uxc_deque_peek_back_i64(void*);
UXC_API double uxc_deque_peek_back_f64(void*);
UXC_API const char* uxc_deque_peek_back_str(void*);
UXC_API int uxc_deque_is_empty(void*);
UXC_API void uxc_deque_clear(void*);
UXC_API void* uxc_deque_clone(void*);
UXC_API int uxc_deque_contains_i64(void*,int64_t);
UXC_API int uxc_deque_contains_f64(void*,double);
UXC_API int uxc_deque_contains_str(void*,const char*);
UXC_API void* uxc_deque_to_list(void*);
UXC_API void uxc_deque_push_range_front(void*,void*);
UXC_API void uxc_deque_push_range_back(void*,void*);
UXC_API void uxc_deque_rotate(void*,int64_t);

/* DICT (insertion-ordered) */
UXC_API void* uxc_dict_new(void);
UXC_API void uxc_dict_free(void*);
UXC_API int64_t uxc_dict_count(void*);
UXC_API void uxc_dict_set_i64(void*,const char*,int64_t);
UXC_API void uxc_dict_set_f64(void*,const char*,double);
UXC_API void uxc_dict_set_str(void*,const char*,const char*);
UXC_API int uxc_dict_has(void*,const char*);
UXC_API int uxc_dict_remove(void*,const char*);
UXC_API int64_t uxc_dict_get_i64(void*,const char*);
UXC_API double uxc_dict_get_f64(void*,const char*);
UXC_API const char* uxc_dict_get_str(void*,const char*);
UXC_API int uxc_dict_get_kind(void*,const char*);
UXC_API const char* uxc_dict_key_at(void*,int64_t);
UXC_API void* uxc_dict_keys_as_list(void*);
UXC_API void* uxc_dict_values_as_list(void*);
UXC_API int64_t uxc_dict_get_or_default_i64(void*,const char*,int64_t);
UXC_API double uxc_dict_get_or_default_f64(void*,const char*,double);
UXC_API const char* uxc_dict_get_or_default_str(void*,const char*,const char*);
UXC_API int64_t uxc_dict_set_default_i64(void*,const char*,int64_t);
UXC_API double uxc_dict_set_default_f64(void*,const char*,double);
UXC_API const char* uxc_dict_set_default_str(void*,const char*,const char*);
UXC_API int64_t uxc_dict_pop_i64(void*,const char*);
UXC_API double uxc_dict_pop_f64(void*,const char*);
UXC_API const char* uxc_dict_pop_str(void*,const char*);
UXC_API const char* uxc_dict_first_key(void*);
UXC_API const char* uxc_dict_last_key(void*);
UXC_API int uxc_dict_pop_first(void*);
UXC_API int uxc_dict_pop_last(void*);
UXC_API int uxc_dict_is_empty(void*);
UXC_API int uxc_dict_contains_value_i64(void*,int64_t);
UXC_API int uxc_dict_contains_value_f64(void*,double);
UXC_API int uxc_dict_contains_value_str(void*,const char*);
UXC_API void* uxc_dict_clone(void*);
UXC_API void uxc_dict_update(void*,void*);
UXC_API void* uxc_dict_merge(void*,void*);
UXC_API void* uxc_dict_invert(void*);
UXC_API int uxc_dict_equals(void*,void*);

/* SET (insertion-ordered) */
UXC_API void* uxc_set_new(void);
UXC_API void uxc_set_free(void*);
UXC_API int64_t uxc_set_count(void*);
UXC_API void uxc_set_add(void*,const char*);
UXC_API int uxc_set_contains(void*,const char*);
UXC_API int uxc_set_remove(void*,const char*);
UXC_API const char* uxc_set_key_at(void*,int64_t);
UXC_API void* uxc_set_union(void*,void*);
UXC_API void* uxc_set_intersect(void*,void*);
UXC_API void* uxc_set_difference(void*,void*);
UXC_API void* uxc_set_symmetric_difference(void*,void*);
UXC_API int uxc_set_is_superset_of(void*,void*);
UXC_API int uxc_set_is_subset_of(void*,void*);
UXC_API int uxc_set_is_disjoint(void*,void*);
UXC_API int uxc_set_equals(void*,void*);
UXC_API int uxc_set_is_empty(void*);
UXC_API void* uxc_set_to_list(void*);
UXC_API void* uxc_set_clone(void*);
UXC_API void uxc_set_add_range(void*,void*);
UXC_API void uxc_set_remove_range(void*,void*);
UXC_API const char* uxc_set_pop(void*);

/* SORTED TREE */
UXC_API void* uxc_tree_new(void);
UXC_API void uxc_tree_free(void*);
UXC_API int64_t uxc_tree_count(void*);
UXC_API int64_t uxc_tree_height(void*);
UXC_API void uxc_tree_set_i64(void*,const char*,int64_t);
UXC_API void uxc_tree_set_f64(void*,const char*,double);
UXC_API void uxc_tree_set_str(void*,const char*,const char*);
UXC_API int uxc_tree_has(void*,const char*);
UXC_API int64_t uxc_tree_get_i64(void*,const char*);
UXC_API double uxc_tree_get_f64(void*,const char*);
UXC_API const char* uxc_tree_get_str(void*,const char*);
UXC_API int uxc_tree_get_kind(void*,const char*);
UXC_API int uxc_tree_remove(void*,const char*);

/* N-ARY NODE TREE */
UXC_API void* uxc_node_new_str(const char*);
UXC_API void uxc_node_free(void*);
UXC_API void* uxc_node_append_child_str(void*,const char*);
UXC_API int64_t uxc_node_child_count(void*);
UXC_API int64_t uxc_node_depth(void*);
UXC_API int64_t uxc_node_max_height(void*);
UXC_API const char* uxc_node_get_str(void*);

/* Separate module availability */
UXC_API int uxc_graph_backend_available(void);
UXC_API int uxc_dataframe_backend_available(void);
#undef UXC_API
#ifdef __cplusplus
}
#endif
#endif
