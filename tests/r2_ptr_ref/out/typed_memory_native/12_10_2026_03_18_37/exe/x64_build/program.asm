bits 64
default rel
section .text
extern printf
extern scanf
extern sprintf
extern atoi
extern atof
extern exit
extern calloc
extern free
extern fopen
extern fclose
extern fflush
extern fread
extern fwrite
extern fscanf
extern fgets
extern __uxb_rt_hex
extern __uxb_rt_oct
extern __uxb_rt_bin
extern uxb_f80_zero
extern uxb_f80_from_str
extern uxb_f80_to_str
extern uxb_f80_copy
extern uxb_f80_neg
extern uxb_f80_add
extern uxb_f80_sub
extern uxb_f80_mul
extern uxb_f80_div
extern uxb_f80_cmp
extern uxb_f128_zero
extern uxb_f128_from_str
extern uxb_f128_to_str
extern uxb_f128_copy
extern uxb_f128_add
extern uxb_f128_sub
extern uxb_f128_mul
extern uxb_f128_div
extern uxb_f128_cmp
extern fseek
extern ftell
extern feof
extern fgetc
extern ungetc
extern memmove
extern memset
extern strlen
extern __uxb_rt_rnd_f64
extern __uxb_rt_val_f64
extern __uxb_rt_parse_status
extern __uxb_rt_parse_i64
extern __uxb_rt_parse_f64
extern __uxb_rt_randomize_seed
extern sin
extern cos
extern tan
extern atan
extern exp
extern log
extern pow
extern GetTickCount64
extern __uxb_rt_timer_f64
extern __uxb_rt_biginit_text
extern __uxb_rt_str_i64
extern __uxb_rt_str_store
extern __uxb_rt_str_release
extern __uxb_rt_str_temp
extern __uxb_rt_array_resize
extern __uxb_rt_str_concat
extern __uxb_rt_trim
extern __uxb_rt_string
extern __uxb_rt_string_text
extern __uxb_rt_print_cstr
extern __uxb_rt_print_separator
extern __uxb_rt_print_newline
extern __uxb_rt_cls
extern __uxb_rt_csrlin
extern __uxb_rt_pos
extern __uxb_rt_locate
extern __uxb_rt_color
extern __uxb_rt_getkey_i64
extern __uxb_rt_inkey_i64
extern __uxb_rt_instr
extern __uxb_rt_lcase
extern __uxb_rt_ucase
extern __uxb_rt_rtrim
extern __uxb_rt_ltrim
extern __uxb_rt_str_compare
extern __uxb_rt_chr
extern __uxb_rt_strlen
extern __uxb_rt_left
extern __uxb_rt_right
extern __uxb_rt_mid
extern __uxb_rt_program_end
extern __uxb_rt_sync_enter
extern __uxb_rt_sync_leave
extern __uxb_rt_lock_mark
extern __uxb_rt_lock_release_to
extern __uxb_rt_mutex_new
extern __uxb_rt_exc_active
extern __uxb_rt_exc_set_value
extern __uxb_rt_exc_set_active
extern __uxb_rt_exc_uncaught
extern __uxb_rt_str_f32
extern __uxb_rt_str_f64
extern __uxb_rt_str_u64
extern __uxb_rt_list_new
extern __uxb_rt_list_len
extern __uxb_rt_list_get
extern __uxb_rt_list_set
extern __uxb_rt_list_add
extern __uxb_rt_dict_new
extern __uxb_rt_dict_len
extern __uxb_rt_dict_key_at
extern __uxb_rt_dict_value_at
extern __uxb_rt_dict_set
extern __uxb_rt_set_len
extern __uxb_rt_set_new
extern __uxb_rt_set_member_at
extern __uxb_rt_set_add
extern __uxb_rt_val_i64
extern __uxb_rt_str_i64

__uxb_runtime_cls:
    jmp __uxb_rt_cls

__uxb_runtime_locate:
    jmp __uxb_rt_locate

__uxb_runtime_color:
    jmp __uxb_rt_color

__uxb_runtime_randomize_auto:
    xor ecx, ecx
    xor edx, edx
    sub rsp, 40
    call __uxb_rt_randomize_seed
    add rsp, 40
    ret

__uxb_runtime_randomize_seed:
    mov rdx, rcx
    mov ecx, 1
    sub rsp, 40
    call __uxb_rt_randomize_seed
    add rsp, 40
    ret

__uxb_builtin_getkey:
    jmp __uxb_rt_getkey_i64

__uxb_builtin_inkey:
    jmp __uxb_rt_inkey_i64

__uxb_mem_resolve_mode:
    cmp rdx, 1
    je .mem_resolve_virtual
    cmp rdx, 2
    je .mem_resolve_native
.mem_resolve_virtual:
    cmp rcx, 1048576
    jae .mem_resolve_fail
    lea rax, [rel __uxb_mem_space]
    add rax, rcx
    ret
.mem_resolve_native:
    mov rax, rcx
    ret
.mem_resolve_fail:
    xor eax, eax
    ret

__uxb_mem_loadb_mode:
    call __uxb_mem_resolve_mode
    test rax, rax
    jz .mem_loadb_fail
    movzx eax, byte [rax]
    ret
.mem_loadb_fail:
    xor eax, eax
    ret

__uxb_mem_loadw_mode:
    cmp rdx, 2
    je .mem_loadw_resolve
    cmp rcx, 1048575
    ja .mem_loadw_fail
.mem_loadw_resolve:
    call __uxb_mem_resolve_mode
    test rax, rax
    jz .mem_loadw_fail
    movzx eax, word [rax]
    ret
.mem_loadw_fail:
    xor eax, eax
    ret

__uxb_mem_loadd_mode:
    cmp rdx, 2
    je .mem_loadd_resolve
    cmp rcx, 1048571
    ja .mem_loadd_fail
.mem_loadd_resolve:
    call __uxb_mem_resolve_mode
    test rax, rax
    jz .mem_loadd_fail
    mov eax, dword [rax]
    ret
.mem_loadd_fail:
    xor eax, eax
    ret

__uxb_mem_loadq_mode:
    cmp rdx, 2
    je .mem_loadq_resolve
    cmp rcx, 1048568
    ja .mem_loadq_fail
.mem_loadq_resolve:
    call __uxb_mem_resolve_mode
    test rax, rax
    jz .mem_loadq_fail
    mov rax, qword [rax]
    ret
.mem_loadq_fail:
    xor eax, eax
    ret

__uxb_mem_storeb_mode:
    mov r10, rdx
    mov rdx, r8
    cmp rdx, 2
    je .mem_storeb_resolve
    cmp rcx, 1048575
    ja .mem_storeb_fail
.mem_storeb_resolve:
    call __uxb_mem_resolve_mode
    test rax, rax
    jz .mem_storeb_fail
    mov byte [rax], r10b
    mov eax, 1
    ret
.mem_storeb_fail:
    xor eax, eax
    ret

__uxb_mem_storew_mode:
    mov r10, rdx
    mov rdx, r8
    cmp rdx, 2
    je .mem_storew_resolve
    cmp rcx, 1048575
    ja .mem_storew_fail
.mem_storew_resolve:
    call __uxb_mem_resolve_mode
    test rax, rax
    jz .mem_storew_fail
    mov word [rax], r10w
    mov eax, 1
    ret
.mem_storew_fail:
    xor eax, eax
    ret

__uxb_mem_stored_mode:
    mov r10, rdx
    mov rdx, r8
    cmp rdx, 2
    je .mem_stored_resolve
    cmp rcx, 1048571
    ja .mem_stored_fail
.mem_stored_resolve:
    call __uxb_mem_resolve_mode
    test rax, rax
    jz .mem_stored_fail
    mov dword [rax], r10d
    mov eax, 1
    ret
.mem_stored_fail:
    xor eax, eax
    ret

__uxb_mem_storeq_mode:
    mov r10, rdx
    mov rdx, r8
    cmp rdx, 2
    je .mem_storeq_resolve
    cmp rcx, 1048568
    ja .mem_storeq_fail
.mem_storeq_resolve:
    call __uxb_mem_resolve_mode
    test rax, rax
    jz .mem_storeq_fail
    mov qword [rax], r10
    mov eax, 1
    ret
.mem_storeq_fail:
    xor eax, eax
    ret

__uxb_mem_copy_mode:
    test r8, r8
    jz .mem_copy_mode_done
    mov r10, rcx
    mov r11, rdx
    cmp r9, 2
    je .mem_copy_mode_native_or_auto
    mov rax, 1048576
    sub rax, r8
    cmp r10, rax
    ja .mem_copy_mode_fail
    cmp r11, rax
    ja .mem_copy_mode_fail
.mem_copy_mode_native_or_auto:
    mov rcx, r10
    mov rdx, r9
    call __uxb_mem_resolve_mode
    test rax, rax
    jz .mem_copy_mode_fail
    mov r10, rax
    mov rcx, r11
    mov rdx, r9
    call __uxb_mem_resolve_mode
    test rax, rax
    jz .mem_copy_mode_fail
    mov rcx, rax
    mov rdx, r10
    sub rsp, 32
    call memmove
    add rsp, 32
.mem_copy_mode_done:
    mov eax, 1
    ret
.mem_copy_mode_fail:
    xor eax, eax
    ret

__uxb_mem_fill_mode:
    test r8, r8
    jz .mem_fill_mode_done
    mov r11, r10
    imul r11, r8
    jo .mem_fill_mode_fail
    cmp r9, 2
    je .mem_fill_mode_resolve
    mov rax, 1048576
    sub rax, r11
    cmp rcx, rax
    ja .mem_fill_mode_fail
.mem_fill_mode_resolve:
    push r12
    mov r12, r10
    mov r11, rdx
    mov rdx, r9
    call __uxb_mem_resolve_mode
    test rax, rax
    jz .mem_fill_mode_fail_pop
    mov r10, rax
    xor rax, rax
.mem_fill_mode_loop:
    cmp rax, r8
    jae .mem_fill_mode_done_pop
    cmp r12, 1
    je .mem_fill_mode_b
    cmp r12, 2
    je .mem_fill_mode_w
    cmp r12, 8
    je .mem_fill_mode_q
    mov dword [r10 + rax * 4], r11d
    jmp .mem_fill_mode_next
.mem_fill_mode_b:
    mov byte [r10 + rax], r11b
    jmp .mem_fill_mode_next
.mem_fill_mode_w:
    mov word [r10 + rax * 2], r11w
    jmp .mem_fill_mode_next
.mem_fill_mode_q:
    mov qword [r10 + rax * 8], r11
.mem_fill_mode_next:
    inc rax
    jmp .mem_fill_mode_loop
.mem_fill_mode_done_pop:
    pop r12
.mem_fill_mode_done:
    mov eax, 1
    ret
.mem_fill_mode_fail_pop:
    pop r12
.mem_fill_mode_fail:
    xor eax, eax
    ret

__uxb_mem_peeks_mode:
    cmp rdx, 65535
    ja .mem_peeks_fail
    test rdx, rdx
    jz .mem_peeks_empty
    cmp r8, 2
    je .mem_peeks_resolve
    mov rax, 1048576
    sub rax, rdx
    cmp rcx, rax
    ja .mem_peeks_fail
.mem_peeks_resolve:
    mov r10, rcx
    mov r11, rdx
    mov rdx, r8
    mov rcx, r10
    call __uxb_mem_resolve_mode
    test rax, rax
    jz .mem_peeks_fail
    mov r10, rax
    lea rax, [rel __uxb_memory_seq_buf]
    xor r8, r8
.mem_peeks_loop:
    cmp r8, r11
    jae .mem_peeks_done
    mov dl, [r10 + r8]
    mov [rax + r8], dl
    inc r8
    jmp .mem_peeks_loop
.mem_peeks_done:
    mov byte [rax + r11], 0
    ret
.mem_peeks_empty:
    lea rax, [rel __uxb_empty_text]
    ret
.mem_peeks_fail:
    xor eax, eax
    ret

__uxb_mem_pokes_mode:
    test r8, r8
    jz .mem_pokes_mode_done
    cmp r9, 2
    je .mem_pokes_mode_resolve
    mov rax, 1048576
    sub rax, r8
    cmp rcx, rax
    ja .mem_pokes_mode_fail
.mem_pokes_mode_resolve:
    mov r10, rcx
    mov r11, rdx
    mov rdx, r9
    mov rcx, r10
    call __uxb_mem_resolve_mode
    test rax, rax
    jz .mem_pokes_mode_fail
    mov r10, rax
    xor rax, rax
.mem_pokes_mode_loop:
    cmp rax, r8
    jae .mem_pokes_mode_done
    mov dl, [r11 + rax]
    mov [r10 + rax], dl
    inc rax
    jmp .mem_pokes_mode_loop
.mem_pokes_mode_done:
    mov eax, 1
    ret
.mem_pokes_mode_fail:
    xor eax, eax
    ret

__uxb_set_new_offset:
    test rcx, rcx
    jz .set_new_offset_fail
    test rdx, rdx
    js .set_new_offset_fail
    mov [rcx], rdx
    mov r11, rdx
    mov rcx, rdx
    mov rdx, 1
    call __uxb_mem_resolve_mode
    test rax, rax
    jz .set_new_offset_fail
    mov edx, r11d
    mov dword [rax], edx
    mov eax, 1
    ret
.set_new_offset_fail:
    xor eax, eax
    ret

__uxb_runtime_input_prompt:
    test rcx, rcx
    jz .input_prompt_done
    mov [rel __uxb_file_io_tmp], rcx
    lea rcx, [rel __uxb_prompt_fmt]
    mov rdx, [rel __uxb_file_io_tmp]
    sub rsp, 40
    call printf
    add rsp, 40
    xor rcx, rcx
    sub rsp, 40
    call fflush
    add rsp, 40
.input_prompt_done:
    mov eax, 1
    ret

__uxb_runtime_print:
    sub rsp, 40
    call __uxb_rt_print_cstr
    add rsp, 40
    ret

__uxb_runtime_print_sep_comma:
    mov ecx, 2
    sub rsp, 40
    call __uxb_rt_print_separator
    add rsp, 40
    ret

__uxb_runtime_print_sep_semicolon:
    ret

__uxb_runtime_print_newline:
    sub rsp, 40
    call __uxb_rt_print_newline
    add rsp, 40
    ret

__uxb_runtime_input_i32:
    test rcx, rcx
    jz .input_i32_fail
    mov [rel __uxb_file_io_tmp], rcx
    lea rcx, [rel __uxb_scan_int]
    mov rdx, [rel __uxb_file_io_tmp]
    sub rsp, 40
    call scanf
    add rsp, 40
    cmp eax, 1
    jne .input_i32_fail
    mov eax, 1
    ret
.input_i32_fail:
    xor eax, eax
    ret

__uxb_runtime_input_f64:
    test rcx, rcx
    jz .input_f64_fail
    mov [rel __uxb_file_io_tmp], rcx
    lea rcx, [rel __uxb_scan_f64]
    lea rdx, [rel __uxb_input_f64_tmp]
    sub rsp, 40
    call scanf
    add rsp, 40
    cmp eax, 1
    jne .input_f64_fail
    mov rcx, [rel __uxb_file_io_tmp]
    mov rax, [rel __uxb_input_f64_tmp]
    mov [rcx], rax
    mov eax, 1
    ret
.input_f64_fail:
    xor eax, eax
    ret

__uxb_runtime_input_f32:
    test rcx, rcx
    jz .input_f32_fail
    mov [rel __uxb_file_io_tmp], rcx
    lea rcx, [rel __uxb_scan_f32]
    lea rdx, [rel __uxb_input_f32_tmp]
    sub rsp, 40
    call scanf
    add rsp, 40
    cmp eax, 1
    jne .input_f32_fail
    mov rcx, [rel __uxb_file_io_tmp]
    mov eax, dword [rel __uxb_input_f32_tmp]
    mov dword [rcx], eax
    mov eax, 1
    ret
.input_f32_fail:
    xor eax, eax
    ret

__uxb_runtime_input_str:
    test rcx, rcx
    jz .input_str_fail
    mov [rel __uxb_file_tmp_dest], rcx
    mov rcx, 1
    mov rdx, 4096
    sub rsp, 40
    call calloc
    add rsp, 40
    test rax, rax
    jz .input_str_fail
    mov [rel __uxb_file_io_tmp], rax
    lea rcx, [rel __uxb_scan_str]
    mov rdx, rax
    sub rsp, 40
    call scanf
    add rsp, 40
    cmp eax, 1
    jne .input_str_free_fail
    mov rcx, [rel __uxb_file_tmp_dest]
    mov rax, [rel __uxb_file_io_tmp]
    mov [rcx], rax
    mov eax, 1
    ret
.input_str_free_fail:
    mov rcx, [rel __uxb_file_io_tmp]
    sub rsp, 40
    call free
    add rsp, 40
.input_str_fail:
    xor eax, eax
    ret

__uxb_file_open:
    mov [rel __uxb_file_tmp_path], rcx
    cmp r8, 1
    jl .file_open_fail
    cmp r8, 255
    jg .file_open_fail
    mov eax, edx
    lea r10, [rel __uxb_mode_rb]
    lea r11, [rel __uxb_mode_rplusb]
    lea r11, [rel __uxb_file_can_read]
    mov dword [r11 + r8*4], 0
    lea r11, [rel __uxb_file_can_write]
    mov dword [r11 + r8*4], 0
    lea r11, [rel __uxb_file_allow_seek]
    mov dword [r11 + r8*4], 0
    lea r11, [rel __uxb_file_record_len]
    mov dword [r11 + r8*4], 4
    cmp eax, 1
    jne .file_open_chk_output
    lea r11, [rel __uxb_file_can_read]
    mov dword [r11 + r8*4], 1
    jmp .file_open_call
.file_open_chk_output:
    cmp eax, 2
    jne .file_open_chk_append
    lea r10, [rel __uxb_mode_wb]
    lea r11, [rel __uxb_file_can_write]
    mov dword [r11 + r8*4], 1
    jmp .file_open_call
.file_open_chk_append:
    cmp eax, 3
    jne .file_open_chk_binary
    lea r10, [rel __uxb_mode_ab]
    lea r11, [rel __uxb_file_can_write]
    mov dword [r11 + r8*4], 1
    jmp .file_open_call
.file_open_chk_binary:
    cmp eax, 4
    je .file_open_binary
    cmp eax, 5
    jne .file_open_fail
    lea r10, [rel __uxb_mode_wplusb]
    lea r11, [rel __uxb_file_can_read]
    mov dword [r11 + r8*4], 1
    lea r11, [rel __uxb_file_can_write]
    mov dword [r11 + r8*4], 1
    lea r11, [rel __uxb_file_allow_seek]
    mov dword [r11 + r8*4], 1
    cmp r9d, 0
    jg .file_open_store_random_len
    mov r9d, 4
.file_open_store_random_len:
    lea r11, [rel __uxb_file_record_len]
    mov dword [r11 + r8*4], r9d
    jmp .file_open_call
.file_open_binary:
    lea r10, [rel __uxb_mode_rplusb]
    lea r11, [rel __uxb_file_can_read]
    mov dword [r11 + r8*4], 1
    lea r11, [rel __uxb_file_can_write]
    mov dword [r11 + r8*4], 1
    lea r11, [rel __uxb_file_allow_seek]
    mov dword [r11 + r8*4], 1
.file_open_call:
    mov [rel __uxb_file_tmp_handle], r8
    mov rdx, r10
    sub rsp, 40
    call fopen
    add rsp, 40
    test rax, rax
    jnz .file_open_store
    mov r8, [rel __uxb_file_tmp_handle]
    lea r11, [rel __uxb_file_allow_seek]
    mov eax, dword [r11 + r8*4]
    test eax, eax
    jz .file_open_fail
    mov rcx, [rel __uxb_file_tmp_path]
    lea rdx, [rel __uxb_mode_wplusb]
    sub rsp, 40
    call fopen
    add rsp, 40
    test rax, rax
    jz .file_open_fail
.file_open_store:
    mov r8, [rel __uxb_file_tmp_handle]
    lea r11, [rel __uxb_file_handles]
    mov [r11 + r8*8], rax
    mov eax, 1
    ret
.file_open_fail:
    xor eax, eax
    ret

__uxb_file_close:
    cmp rcx, 1
    jl .file_close_fail
    cmp rcx, 255
    jg .file_close_fail
    lea r11, [rel __uxb_file_handles]
    mov rax, [r11 + rcx*8]
    test rax, rax
    jz .file_close_fail
    mov [rel __uxb_file_tmp_handle], rcx
    mov rcx, rax
    sub rsp, 40
    call fclose
    add rsp, 40
    mov rcx, [rel __uxb_file_tmp_handle]
    lea r11, [rel __uxb_file_handles]
    mov qword [r11 + rcx*8], 0
    mov eax, 1
    ret
.file_close_fail:
    xor eax, eax
    ret

__uxb_file_close_all:
    sub rsp, 8
    mov qword [rel __uxb_file_closeall_i], 1
.file_close_all_loop:
    mov rcx, [rel __uxb_file_closeall_i]
    call __uxb_file_close
    inc qword [rel __uxb_file_closeall_i]
    cmp qword [rel __uxb_file_closeall_i], 255
    jle .file_close_all_loop
    add rsp, 8
    ret

__uxb_file_seek:
    cmp rcx, 1
    jl .file_seek_fail
    cmp rcx, 255
    jg .file_seek_fail
    lea r11, [rel __uxb_file_handles]
    mov rax, [r11 + rcx*8]
    test rax, rax
    jz .file_seek_fail
    lea r11, [rel __uxb_file_allow_seek]
    cmp dword [r11 + rcx*4], 0
    je .file_seek_fail
    cmp rdx, -1
    je .file_seek_ok
    dec rdx
    mov [rel __uxb_file_tmp_handle], rcx
    mov rcx, rax
    xor r8d, r8d
    sub rsp, 40
    call fseek
    add rsp, 40
    test eax, eax
    jne .file_seek_fail
.file_seek_ok:
    mov eax, 1
    ret
.file_seek_fail:
    xor eax, eax
    ret

__uxb_file_lof:
    cmp rcx, 1
    jl .file_lof_fail
    cmp rcx, 255
    jg .file_lof_fail
    lea r11, [rel __uxb_file_handles]
    mov rax, [r11 + rcx*8]
    test rax, rax
    jz .file_lof_fail
    mov [rel __uxb_file_tmp_fileptr], rax
    mov rcx, rax
    sub rsp, 40
    call ftell
    add rsp, 40
    mov [rel __uxb_file_tmp_value], rax
    mov rcx, [rel __uxb_file_tmp_fileptr]
    xor rdx, rdx
    mov r8d, 2
    sub rsp, 40
    call fseek
    add rsp, 40
    mov rcx, [rel __uxb_file_tmp_fileptr]
    sub rsp, 40
    call ftell
    add rsp, 40
    mov [rel __uxb_file_tmp_result], rax
    mov rcx, [rel __uxb_file_tmp_fileptr]
    mov rdx, [rel __uxb_file_tmp_value]
    xor r8d, r8d
    sub rsp, 40
    call fseek
    add rsp, 40
    mov rax, [rel __uxb_file_tmp_result]
    ret
.file_lof_fail:
    mov rax, -1
    ret

__uxb_builtin_lof:
    jmp __uxb_file_lof

__uxb_builtin_eof:
    cmp rcx, 1
    jl .file_eof_fail
    cmp rcx, 255
    jg .file_eof_fail
    lea r11, [rel __uxb_file_handles]
    mov rcx, [r11 + rcx*8]
    test rcx, rcx
    jz .file_eof_fail
    sub rsp, 40
    mov [rsp+32], rcx
    call fgetc
    cmp eax, -1
    je .file_eof_true
    mov rdx, [rsp+32]
    mov ecx, eax
    call ungetc
    xor eax, eax
    add rsp, 40
    ret
.file_eof_true:
    add rsp, 40
.file_eof_fail:
    mov rax, -1
    ret

__uxb_file_get_i32:
    cmp rcx, 1
    jl .file_get_fail
    cmp rcx, 255
    jg .file_get_fail
    lea r11, [rel __uxb_file_handles]
    mov r10, [r11 + rcx*8]
    test r10, r10
    jz .file_get_fail
    lea r11, [rel __uxb_file_can_read]
    cmp dword [r11 + rcx*4], 0
    je .file_get_fail
    cmp r8d, 0
    jg .file_get_have_bytes
    lea r11, [rel __uxb_file_record_len]
    mov r8d, dword [r11 + rcx*4]
.file_get_have_bytes:
    mov [rel __uxb_file_tmp_result], r8
    mov qword [rel __uxb_file_io_tmp], 0
    mov [rel __uxb_file_tmp_dest], r9
    cmp rdx, -1
    je .file_get_read
    mov [rel __uxb_file_tmp_handle], rcx
    mov rcx, r10
    dec rdx
    xor r8d, r8d
    sub rsp, 40
    call fseek
    add rsp, 40
    test eax, eax
    jne .file_get_fail
    mov rcx, [rel __uxb_file_tmp_handle]
    lea r11, [rel __uxb_file_handles]
    mov r10, [r11 + rcx*8]
.file_get_read:
    lea rcx, [rel __uxb_file_io_tmp]
    mov rdx, 1
    mov r8, [rel __uxb_file_tmp_result]
    mov r9, r10
    sub rsp, 40
    call fread
    add rsp, 40
    cmp rax, [rel __uxb_file_tmp_result]
    jne .file_get_fail
    mov r9, [rel __uxb_file_tmp_dest]
    mov eax, dword [rel __uxb_file_io_tmp]
    mov [r9], eax
    mov eax, 1
    ret
.file_get_fail:
    xor eax, eax
    ret

__uxb_file_input_i32:
    cmp rcx, 1
    jl .file_input_i32_fail
    cmp rcx, 255
    jg .file_input_i32_fail
    lea r11, [rel __uxb_file_handles]
    mov r10, [r11 + rcx*8]
    test r10, r10
    jz .file_input_i32_fail
    lea r11, [rel __uxb_file_can_read]
    cmp dword [r11 + rcx*4], 0
    je .file_input_i32_fail
    test r9, r9
    jz .file_input_i32_fail
    mov rcx, r10
    lea rdx, [rel __uxb_scan_file_i32]
    mov r8, r9
    sub rsp, 40
    call fscanf
    add rsp, 40
    cmp eax, 1
    jne .file_input_i32_fail
    mov eax, 1
    ret
.file_input_i32_fail:
    xor eax, eax
    ret

__uxb_file_input_f64:
    cmp rcx, 1
    jl .file_input_f64_fail
    cmp rcx, 255
    jg .file_input_f64_fail
    lea r11, [rel __uxb_file_handles]
    mov r10, [r11 + rcx*8]
    test r10, r10
    jz .file_input_f64_fail
    lea r11, [rel __uxb_file_can_read]
    cmp dword [r11 + rcx*4], 0
    je .file_input_f64_fail
    test r9, r9
    jz .file_input_f64_fail
    mov rcx, r10
    lea rdx, [rel __uxb_scan_f64]
    mov r8, r9
    sub rsp, 40
    call fscanf
    add rsp, 40
    cmp eax, 1
    jne .file_input_f64_fail
    mov eax, 1
    ret
.file_input_f64_fail:
    xor eax, eax
    ret

__uxb_file_input_f32:
    cmp rcx, 1
    jl .file_input_f32_fail
    cmp rcx, 255
    jg .file_input_f32_fail
    lea r11, [rel __uxb_file_handles]
    mov r10, [r11 + rcx*8]
    test r10, r10
    jz .file_input_f32_fail
    lea r11, [rel __uxb_file_can_read]
    cmp dword [r11 + rcx*4], 0
    je .file_input_f32_fail
    test r9, r9
    jz .file_input_f32_fail
    mov rcx, r10
    lea rdx, [rel __uxb_scan_f32]
    mov r8, r9
    sub rsp, 40
    call fscanf
    add rsp, 40
    cmp eax, 1
    jne .file_input_f32_fail
    mov eax, 1
    ret
.file_input_f32_fail:
    xor eax, eax
    ret

__uxb_file_input_str:
    cmp rcx, 1
    jl .file_input_str_fail
    cmp rcx, 255
    jg .file_input_str_fail
    lea r11, [rel __uxb_file_handles]
    mov r10, [r11 + rcx*8]
    test r10, r10
    jz .file_input_str_fail
    lea r11, [rel __uxb_file_can_read]
    cmp dword [r11 + rcx*4], 0
    je .file_input_str_fail
    test r9, r9
    jz .file_input_str_fail
    mov [rel __uxb_file_tmp_fileptr], r10
    mov [rel __uxb_file_tmp_dest], r9
    mov rcx, 1
    mov rdx, 4096
    sub rsp, 40
    call calloc
    add rsp, 40
    test rax, rax
    jz .file_input_str_fail
    mov [rel __uxb_file_io_tmp], rax
    mov rcx, rax
    mov edx, 4096
    mov r8, [rel __uxb_file_tmp_fileptr]
    sub rsp, 40
    call fgets
    add rsp, 40
    test rax, rax
    jz .file_input_str_free_fail
    mov rcx, rax
    sub rsp, 40
    call strlen
    add rsp, 40
    mov r10, [rel __uxb_file_io_tmp]
.file_input_str_trim:
    test rax, rax
    jz .file_input_str_done
    cmp byte [r10+rax-1], 10
    je .file_input_str_strip
    cmp byte [r10+rax-1], 13
    jne .file_input_str_done
.file_input_str_strip:
    dec rax
    mov byte [r10+rax], 0
    jmp .file_input_str_trim
.file_input_str_done:
    mov r9, [rel __uxb_file_tmp_dest]
    mov rax, [rel __uxb_file_io_tmp]
    mov [r9], rax
    mov eax, 1
    ret
.file_input_str_free_fail:
    mov rcx, [rel __uxb_file_io_tmp]
    sub rsp, 40
    call free
    add rsp, 40
.file_input_str_fail:
    xor eax, eax
    ret

__uxb_exception_format_throw:
    mov [rel __uxb_exc_format_value], rcx
    mov rcx, 1
    mov rdx, 96
    sub rsp, 40
    call calloc
    add rsp, 40
    test rax, rax
    jz .exception_format_throw_fallback
    mov [rel __uxb_exc_format_dest], rax
    mov rcx, rax
    lea rdx, [rel __uxb_exc_fmt_throw_i64]
    mov r8, [rel __uxb_exc_format_value]
    sub rsp, 40
    call sprintf
    add rsp, 40
    mov rax, [rel __uxb_exc_format_dest]
    ret
.exception_format_throw_fallback:
    lea rax, [rel __uxb_exc_message_throw]
    ret

__uxb_exception_format_assert:
    mov [rel __uxb_exc_format_value], rcx
    mov rcx, 1
    mov rdx, 4160
    sub rsp, 40
    call calloc
    add rsp, 40
    test rax, rax
    jz .exception_format_assert_fallback
    mov [rel __uxb_exc_format_dest], rax
    mov rcx, rax
    lea rdx, [rel __uxb_exc_fmt_assert_str]
    mov r8, [rel __uxb_exc_format_value]
    sub rsp, 40
    call sprintf
    add rsp, 40
    mov rax, [rel __uxb_exc_format_dest]
    ret
.exception_format_assert_fallback:
    lea rax, [rel __uxb_exc_message_assert]
    ret

__uxb_exception_format_throw_text:
    mov [rel __uxb_exc_format_value], rcx
    mov rcx, 1
    mov rdx, 4160
    sub rsp, 40
    call calloc
    add rsp, 40
    test rax, rax
    jz .exception_format_throw_text_fallback
    mov [rel __uxb_exc_format_dest], rax
    mov rcx, rax
    lea rdx, [rel __uxb_exc_fmt_throw_str]
    mov r8, [rel __uxb_exc_format_value]
    sub rsp, 40
    call sprintf
    add rsp, 40
    mov rax, [rel __uxb_exc_format_dest]
    ret
.exception_format_throw_text_fallback:
    lea rax, [rel __uxb_exc_message_throw]
    ret

__uxb_file_write_text:
    cmp rcx, 1
    jl .file_write_text_fail
    cmp rcx, 255
    jg .file_write_text_fail
    lea r11, [rel __uxb_file_handles]
    mov r10, [r11 + rcx*8]
    test r10, r10
    jz .file_write_text_fail
    lea r11, [rel __uxb_file_can_write]
    cmp dword [r11 + rcx*4], 0
    je .file_write_text_fail
    test rdx, rdx
    jz .file_write_text_fail
    mov [rel __uxb_file_tmp_fileptr], r10
    mov [rel __uxb_file_tmp_dest], rdx
    mov [rel __uxb_file_tmp_value], r8
    xor eax, eax
.file_write_text_len:
    cmp byte [rdx + rax], 0
    je .file_write_text_have_len
    inc rax
    jmp .file_write_text_len
.file_write_text_have_len:
    mov [rel __uxb_file_tmp_result], rax
    test rax, rax
    jz .file_write_text_newline
    mov rcx, [rel __uxb_file_tmp_dest]
    mov rdx, 1
    mov r8, rax
    mov r9, [rel __uxb_file_tmp_fileptr]
    sub rsp, 40
    call fwrite
    add rsp, 40
    cmp rax, [rel __uxb_file_tmp_result]
    jne .file_write_text_fail
.file_write_text_newline:
    cmp qword [rel __uxb_file_tmp_value], 0
    je .file_write_text_flush
    lea rcx, [rel __uxb_file_newline]
    mov rdx, 1
    mov r8, 2
    mov r9, [rel __uxb_file_tmp_fileptr]
    sub rsp, 40
    call fwrite
    add rsp, 40
    cmp rax, 2
    jne .file_write_text_fail
.file_write_text_flush:
    mov rcx, [rel __uxb_file_tmp_fileptr]
    sub rsp, 40
    call fflush
    add rsp, 40
    test eax, eax
    jne .file_write_text_fail
    mov eax, 1
    ret
.file_write_text_fail:
    xor eax, eax
    ret

__uxb_file_put_i32:
    cmp rcx, 1
    jl .file_put_fail
    cmp rcx, 255
    jg .file_put_fail
    lea r11, [rel __uxb_file_handles]
    mov r10, [r11 + rcx*8]
    test r10, r10
    jz .file_put_fail
    lea r11, [rel __uxb_file_can_write]
    cmp dword [r11 + rcx*4], 0
    je .file_put_fail
    cmp r8d, 0
    jg .file_put_have_bytes
    lea r11, [rel __uxb_file_record_len]
    mov r8d, dword [r11 + rcx*4]
.file_put_have_bytes:
    mov [rel __uxb_file_tmp_result], r8
    mov dword [rel __uxb_file_io_tmp], r9d
    cmp rdx, -1
    je .file_put_write
    mov [rel __uxb_file_tmp_handle], rcx
    mov rcx, r10
    dec rdx
    xor r8d, r8d
    sub rsp, 40
    call fseek
    add rsp, 40
    test eax, eax
    jne .file_put_fail
    mov rcx, [rel __uxb_file_tmp_handle]
    lea r11, [rel __uxb_file_handles]
    mov r10, [r11 + rcx*8]
.file_put_write:
    lea rcx, [rel __uxb_file_io_tmp]
    mov rdx, 1
    mov r8, [rel __uxb_file_tmp_result]
    mov r9, r10
    mov [rel __uxb_file_tmp_fileptr], r10
    sub rsp, 40
    call fwrite
    add rsp, 40
    cmp rax, [rel __uxb_file_tmp_result]
    jne .file_put_fail
    mov rcx, [rel __uxb_file_tmp_fileptr]
    sub rsp, 40
    call fflush
    add rsp, 40
    mov eax, 1
    ret
.file_put_fail:
    xor eax, eax
    ret

__uxb_builtin_abs:
    mov rax, rcx
    test rax, rax
    jns .abs_done
    neg rax
.abs_done:
    ret

__uxb_builtin_str_compare:
    jmp __uxb_rt_str_compare

__uxb_builtin_int:
    mov rax, rcx
    ret

__uxb_builtin_fix:
    mov rax, rcx
    ret

__uxb_builtin_sgn:
    xor rax, rax
    test rcx, rcx
    jz .sgn_done
    mov rax, 1
    jg .sgn_done
    mov rax, -1
.sgn_done:
    ret

__uxb_builtin_asc:
    xor rax, rax
    test rcx, rcx
    jz .asc_done
    movzx eax, byte [rcx]
.asc_done:
    ret

__uxb_builtin_val:
    sub rsp, 40
    call __uxb_rt_val_f64
    add rsp, 40
    ret

__uxb_builtin_rnd:
    xor ecx, ecx
    pxor xmm1, xmm1
    sub rsp, 40
    call __uxb_rt_rnd_f64
    add rsp, 40
    ret

__uxb_builtin_timer:
    test rdx, rdx
    jz .timer_now
    test r8, r8
    jz .timer_now
    mov rax, rdx
    sub rax, rcx
    ret
.timer_now:
    sub rsp, 40
    call GetTickCount64
    add rsp, 40
    ret

__uxb_builtin_sqr:
    ; expects double in xmm0, returns double in xmm0
    sqrtsd xmm0, xmm0
    ret

__uxb_builtin_sin:
    ; expects double in xmm0, returns double in xmm0
    sub rsp, 40
    call sin
    add rsp, 40
    ret

__uxb_builtin_cos:
    ; expects double in xmm0, returns double in xmm0
    sub rsp, 40
    call cos
    add rsp, 40
    ret

__uxb_builtin_tan:
    ; expects double in xmm0, returns double in xmm0
    sub rsp, 40
    call tan
    add rsp, 40
    ret

__uxb_builtin_atn:
    ; expects double in xmm0, returns double in xmm0
    sub rsp, 40
    call atan
    add rsp, 40
    ret

__uxb_builtin_exp:
    ; expects double in xmm0, returns double in xmm0
    sub rsp, 40
    call exp
    add rsp, 40
    ret

__uxb_builtin_log:
    ; expects double in xmm0, returns double in xmm0
    sub rsp, 40
    call log
    add rsp, 40
    ret

__uxb_builtin_len:
    jmp __uxb_rt_strlen

__uxb_builtin_chr:
    jmp __uxb_rt_chr

__uxb_builtin_str:
    mov r8, rcx
    lea rcx, [rel __uxb_str_buf]
    lea rdx, [rel __uxb_fmt_num]
    sub rsp, 40
    call sprintf
    add rsp, 40
    lea rax, [rel __uxb_str_buf]
    ret

__uxb_builtin_ltrim:
    jmp __uxb_rt_ltrim

__uxb_builtin_rtrim:
    jmp __uxb_rt_rtrim

__uxb_builtin_ucase:
    jmp __uxb_rt_ucase

__uxb_builtin_lcase:
    jmp __uxb_rt_lcase

__uxb_builtin_space:
    lea rax, [rel __uxb_space_buf]
    xor r8, r8
    cmp rcx, 4095
    jle .space_loop
    mov rcx, 4095
.space_loop:
    cmp r8, rcx
    jge .space_done
    mov byte [rax + r8], 32
    inc r8
    jmp .space_loop
.space_done:
    mov byte [rax + r8], 0
    lea rax, [rel __uxb_space_buf]
    ret

__uxb_builtin_string:
    cmp rdx, 255
    jg __uxb_rt_string_text
    jmp __uxb_rt_string

__uxb_builtin_left:
    lea rax, [rel __uxb_mid_buf]
    xor r8, r8
    test rcx, rcx
    jz .left_done
    cmp rdx, 0
    jge .left_loop
    xor rdx, rdx
.left_loop:
    cmp r8, rdx
    jge .left_done
    cmp r8, 4095
    jge .left_done
    mov r9b, [rcx + r8]
    cmp r9b, 0
    je .left_done
    mov [rax + r8], r9b
    inc r8
    jmp .left_loop
.left_done:
    mov byte [rax + r8], 0
    lea rax, [rel __uxb_mid_buf]
    ret

__uxb_builtin_right:
    lea rax, [rel __uxb_mid_buf]
    test rcx, rcx
    jz .right_empty
    cmp rdx, 0
    jg .right_len
    jmp .right_empty
.right_len:
    xor r8, r8
.right_len_loop:
    cmp byte [rcx + r8], 0
    je .right_have_len
    inc r8
    jmp .right_len_loop
.right_have_len:
    mov r9, r8
    sub r9, rdx
    jge .right_start_ok
    xor r9, r9
.right_start_ok:
    xor r10, r10
.right_copy:
    cmp r10, 4095
    jge .right_done
    mov r11b, [rcx + r9]
    cmp r11b, 0
    je .right_done
    mov [rax + r10], r11b
    inc r9
    inc r10
    jmp .right_copy
.right_done:
    mov byte [rax + r10], 0
    lea rax, [rel __uxb_mid_buf]
    ret
.right_empty:
    mov byte [rel __uxb_mid_buf], 0
    lea rax, [rel __uxb_mid_buf]
    ret

__uxb_builtin_mid:
    lea rax, [rel __uxb_mid_buf]
    mov r9, 0
    cmp rdx, 1
    jge .mid_seek
    mov rdx, 1
.mid_seek:
    dec rdx
    cmp r9, rdx
    jge .mid_copy_prep
    cmp byte [rcx], 0
    je .mid_empty
    inc rcx
    inc r9
    jmp .mid_seek
.mid_copy_prep:
    xor r9, r9
.mid_copy:
    mov dl, [rcx]
    cmp dl, 0
    je .mid_done
    cmp r8, 0
    je .mid_store
    cmp r9, r8
    jge .mid_done
.mid_store:
    mov [rax + r9], dl
    inc rcx
    inc r9
    jmp .mid_copy
.mid_done:
    mov byte [rax + r9], 0
    lea rax, [rel __uxb_mid_buf]
    ret
.mid_empty:
    mov byte [rel __uxb_mid_buf], 0
    lea rax, [rel __uxb_mid_buf]
    ret

__uxb_builtin_instr:
    mov r8, 1
    jmp __uxb_rt_instr
__uxb_builtin_instr3:
    mov r9, rcx
    mov rcx, rdx
    mov rdx, r8
    mov r8, r9
    jmp __uxb_rt_instr
global main
global __uxb_main
main:
__uxb_main:
    push rbp
    mov rbp, rsp
    mov r10, __uxb_frame_2
    mov r11, rsp
__uxb_frame_probe_3:
    cmp r10, 4096
    jb __uxb_frame_probe_tail_4
    sub r11, 4096
    test byte [r11], 0
    sub r10, 4096
    jmp __uxb_frame_probe_3
__uxb_frame_probe_tail_4:
    sub r11, r10
    test byte [r11], 0
    sub rsp, __uxb_frame_2
    mov qword [rbp - __uxb_frame_2 + 0], rbx
    mov qword [rbp - __uxb_frame_2 + 8], rsi
    mov qword [rbp - __uxb_frame_2 + 16], rdi
    mov qword [rbp - __uxb_frame_2 + 24], r12
    mov qword [rbp - __uxb_frame_2 + 32], r13
    mov qword [rbp - __uxb_frame_2 + 40], r14
    mov qword [rbp - __uxb_frame_2 + 48], r15
    jmp __uxb_frame_2_text_init
__uxb_frame_2_text_body:
    mov r11, rsp
    sub rsp, 40
    and rsp, -16
    mov qword [rsp + 32], r11
    call __uxb_register_literal_spans
    mov rsp, qword [rsp + 32]
    xor rax, rax
    ; stmt: DIM
    ; stmt: DIM
    lea rax, [rel __uxb_var_global_a]
    push rax
    mov rax, 0
    mov rbx, rax
    pop rax
    add rax, rbx
    mov [rel __uxb_var_global_p], rax
    mov rax, [rel __uxb_var_global_p]
    push rax
    mov rax, 42
    mov rdx, rax
    pop rcx
    mov r8, 2
    mov r11, rsp
    sub rsp, 40
    and rsp, -16
    mov qword [rsp + 32], r11
    call __uxb_mem_stored_mode
    mov rsp, qword [rsp + 32]
    ; stmt: PRINT
    mov rax, [rel __uxb_var_global_p]
    mov rcx, rax
    mov rdx, 2
    mov r11, rsp
    sub rsp, 40
    and rsp, -16
    mov qword [rsp + 32], r11
    call __uxb_mem_loadd_mode
    mov rsp, qword [rsp + 32]
    mov rcx, rax
    mov r11, rsp
    sub rsp, 40
    and rsp, -16
    mov qword [rsp + 32], r11
    call __uxb_rt_str_i64
    mov rsp, qword [rsp + 32]
    mov rcx, rax
    call __uxb_runtime_print
    call __uxb_runtime_print_newline
    xor rcx, rcx
    mov r11, rsp
    sub rsp, 40
    and rsp, -16
    mov qword [rsp + 32], r11
    call fflush
    mov rsp, qword [rsp + 32]
__uxb_ret_1:
    xor eax, eax
    mov rbx, qword [rbp - __uxb_frame_2 + 0]
    mov rsi, qword [rbp - __uxb_frame_2 + 8]
    mov rdi, qword [rbp - __uxb_frame_2 + 16]
    mov r12, qword [rbp - __uxb_frame_2 + 24]
    mov r13, qword [rbp - __uxb_frame_2 + 32]
    mov r14, qword [rbp - __uxb_frame_2 + 40]
    mov r15, qword [rbp - __uxb_frame_2 + 48]
    leave
    ret
__uxb_frame_2_text_init:
    jmp __uxb_frame_2_text_body
    __uxb_frame_2 equ 64

__uxb_register_literal_spans:
    ret

section .data
format_str: db "%s", 10, 0
format_int: db "%lld", 10, 0
__uxb_prompt_fmt: db "%s", 0
__uxb_scan_int: db "%lld", 0
__uxb_scan_f64: db "%lf", 0
__uxb_scan_f32: db "%f", 0
__uxb_scan_str: db "%4095s", 0
__uxb_fmt_num: db "%lld", 0
__uxb_fmt_u64: db "%llu", 0
__uxb_fmt_f64: db "%.16g", 0
__uxb_fmt_f32: db "%.7g", 0
__uxb_text_nan: db "NAN", 0
__uxb_scan_file_i32: db "%d", 0
__uxb_print_space: db " ", 0
__uxb_print_newline: db 10, 0
__uxb_file_newline: db 13, 10, 0
__uxb_gosub_depth: dq 0
__uxb_msg_return_without_gosub: db "uXBasic runtime error: RETURN used without GOSUB (9301)", 10, 0
__uxb_print_tab: db 9, 0
__uxb_empty_text: db 0
__uxb_chr_buf: times 2 db 0
__uxb_str_buf: times 64 db 0
__uxb_extfp_str_buf: times 512 db 0
__uxb_ltrim_buf: times 4096 db 0
__uxb_rtrim_buf: times 4096 db 0
__uxb_ucase_buf: times 4096 db 0
__uxb_lcase_buf: times 4096 db 0
__uxb_space_buf: times 4096 db 0
__uxb_string_buf: times 4096 db 0
__uxb_mid_buf: times 4096 db 0
__uxb_mode_rb: db "rb", 0
__uxb_mode_wb: db "wb", 0
__uxb_mode_ab: db "ab", 0
__uxb_mode_rplusb: db "r+b", 0
__uxb_mode_wplusb: db "w+b", 0
__uxb_file_handles: times 256 dq 0
__uxb_file_can_read: times 256 dd 0
__uxb_file_can_write: times 256 dd 0
__uxb_file_allow_seek: times 256 dd 0
__uxb_file_record_len: times 256 dd 0
__uxb_file_tmp_path: dq 0
__uxb_file_tmp_handle: dq 0
__uxb_file_closeall_i: dq 0
__uxb_file_tmp_fileptr: dq 0
__uxb_file_tmp_dest: dq 0
__uxb_file_tmp_value: dq 0
__uxb_file_tmp_result: dq 0
__uxb_msg_open_failed: db "OPEN failed (bad channel or I/O error)", 10, 0
__uxb_file_io_tmp: dq 0
__uxb_delete_saved_ptr: dq 0
__uxb_input_f64_tmp: dq 0
__uxb_input_f32_tmp: dd 0
__uxb_input_str_buf: times 4096 db 0
__uxb_print_col: dq 0
__uxb_mem_space: times 1048576 db 0
__uxb_memory_seq_buf: times 65536 db 0
__uxb_exc_active: dd 0
__uxb_exc_is_string: dd 0
__uxb_exc_code: dq 0
__uxb_exc_value: dq 0
__uxb_exc_line: dq 0
__uxb_exc_col: dq 0
__uxb_exc_kind: dq 0
__uxb_exc_message: dq 0
__uxb_exc_routine: dq 0
__uxb_exc_value_type: dq 0
__uxb_exc_value_text: dq 0
__uxb_exc_saved_active: times 256 dd 0
__uxb_exc_saved_is_string: times 256 dd 0
__uxb_exc_saved_code: times 256 dq 0
__uxb_exc_saved_value: times 256 dq 0
__uxb_exc_saved_line: times 256 dq 0
__uxb_exc_saved_col: times 256 dq 0
__uxb_exc_saved_kind: times 256 dq 0
__uxb_exc_saved_message: times 256 dq 0
__uxb_exc_saved_routine: times 256 dq 0
__uxb_exc_saved_value_type: times 256 dq 0
__uxb_exc_saved_value_text: times 256 dq 0
__uxb_exc_kind_throw: db "THROW", 0
__uxb_exc_kind_assert: db "ASSERT", 0
__uxb_exc_message_throw: db "THROW 0", 0
__uxb_exc_message_assert: db "ASSERT failed", 0
__uxb_exc_fmt_throw_i64: db "THROW %lld", 0
__uxb_exc_fmt_assert_str: db "ASSERT failed: %s", 0
__uxb_exc_fmt_throw_str: db "THROW %.4090s", 0
__uxb_exc_format_value: dq 0
__uxb_exc_format_dest: dq 0
__uxb_exc_type_integer: db "INTEGER", 0
__uxb_exc_type_string: db "STRING", 0
__uxb_exc_text_zero: db "0", 0
__uxb_meta_decl_schema_v1: dq 1
__uxb_var_global_a: times 2 dd 0
__uxb_var_global_p: dq 0
