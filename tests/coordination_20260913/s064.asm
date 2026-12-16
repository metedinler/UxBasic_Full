bits 64
default rel

extern calloc
extern __uxb_rt_runtime_error_exit
extern __uxb_rt_print_i64
extern __uxb_rt_print_newline

section .data
uxb_g_F: dq 0
__uxb_mir_str_0: db 68,105,122,105,32,98,101,108,108,101,107,32,97,121,105,114,109,97,32,98,97,115,97,114,105,115,105,122,32,47,32,97,114,114,97,121,32,109,101,109,111,114,121,32,97,108,108,111,99,97,116,105,111,110,32,102,97,105,108,101,100,58,32,95,95,117,120,98,95,97,114,114,95,70,0
__uxb_f64_lit_2: dq 1.1
__uxb_f64_lit_3: dq 2.2
__uxb_f64_lit_4: dq 3.3

section .bss
__uxb_arr_F: resq 1

section .text
global main
main:
    push rbp
    mov rbp, rsp
    push rbx
    ; uxb register discipline: rax=result r10=rhs r11=temp rcx/rdx/r8/r9=call args rbx=saved
    sub rsp, 152
.Lmir_block_0:
    ; .\tests\coordination_20260913\s064_f64_array_probe.uxb:1:1 DIM lexeme=DIM ;
    mov rcx, 1
    mov rdx, 24
    sub rsp, 32
    call calloc
    add rsp, 32
    test rax, rax
    jnz .Lmir_ARR_ALLOC_OK_1
    lea rcx, [rel __uxb_mir_str_0]
    sub rsp, 32
    call __uxb_rt_runtime_error_exit
    add rsp, 32
.Lmir_ARR_ALLOC_OK_1:
    mov qword [rel __uxb_arr_F], rax
    ; .\tests\coordination_20260913\s064_f64_array_probe.uxb:2:8 LOAD_CONST lexeme=1.1 ;
    movsd xmm0, qword [rel __uxb_f64_lit_2]
    movsd qword [rbp-24], xmm0
    ; .\tests\coordination_20260913\s064_f64_array_probe.uxb:2:3 LOAD_CONST lexeme=0 ;
    mov rax, 0
    mov qword [rbp-32], rax
    ; .\tests\coordination_20260913\s064_f64_array_probe.uxb:2:3 STORE_INDEXED lexeme=0 ;
    mov rcx, qword [rbp-32]
    imul rcx, 8
    mov rdx, qword [rel __uxb_arr_F]
    add rcx, rdx
    movsd xmm0, qword [rbp-24]
    movsd qword [rcx], xmm0
    ; .\tests\coordination_20260913\s064_f64_array_probe.uxb:3:8 LOAD_CONST lexeme=2.2 ;
    movsd xmm0, qword [rel __uxb_f64_lit_3]
    movsd qword [rbp-40], xmm0
    ; .\tests\coordination_20260913\s064_f64_array_probe.uxb:3:3 LOAD_CONST lexeme=1 ;
    mov rax, 1
    mov qword [rbp-48], rax
    ; .\tests\coordination_20260913\s064_f64_array_probe.uxb:3:3 STORE_INDEXED lexeme=1 ;
    mov rcx, qword [rbp-48]
    imul rcx, 8
    mov rdx, qword [rel __uxb_arr_F]
    add rcx, rdx
    movsd xmm0, qword [rbp-40]
    movsd qword [rcx], xmm0
    ; .\tests\coordination_20260913\s064_f64_array_probe.uxb:4:8 LOAD_CONST lexeme=3.3 ;
    movsd xmm0, qword [rel __uxb_f64_lit_4]
    movsd qword [rbp-56], xmm0
    ; .\tests\coordination_20260913\s064_f64_array_probe.uxb:4:3 LOAD_CONST lexeme=2 ;
    mov rax, 2
    mov qword [rbp-64], rax
    ; .\tests\coordination_20260913\s064_f64_array_probe.uxb:4:3 STORE_INDEXED lexeme=2 ;
    mov rcx, qword [rbp-64]
    imul rcx, 8
    mov rdx, qword [rel __uxb_arr_F]
    add rcx, rdx
    movsd xmm0, qword [rbp-56]
    movsd qword [rcx], xmm0
    ; .\tests\coordination_20260913\s064_f64_array_probe.uxb:5:9 LOAD_CONST lexeme=0 ;
    mov rax, 0
    mov qword [rbp-72], rax
    ; .\tests\coordination_20260913\s064_f64_array_probe.uxb:5:9 LOAD_INDEXED lexeme=0 ;
    mov rcx, qword [rbp-72]
    imul rcx, 8
    mov rdx, qword [rel __uxb_arr_F]
    add rcx, rdx
    movsd xmm0, qword [rcx]
    movsd qword [rbp-80], xmm0
    ; .\tests\coordination_20260913\s064_f64_array_probe.uxb:5:9 CALL lexeme=0 ;
    mov rax, qword [rbp-80]
    mov rcx, rax
    sub rsp, 32
    call __uxb_rt_print_i64
    add rsp, 32
    ; .\tests\coordination_20260913\s064_f64_array_probe.uxb:5:9 CALL lexeme=0 ;
    sub rsp, 32
    call __uxb_rt_print_newline
    add rsp, 32
    ; .\tests\coordination_20260913\s064_f64_array_probe.uxb:6:9 LOAD_CONST lexeme=1 ;
    mov rax, 1
    mov qword [rbp-88], rax
    ; .\tests\coordination_20260913\s064_f64_array_probe.uxb:6:9 LOAD_INDEXED lexeme=1 ;
    mov rcx, qword [rbp-88]
    imul rcx, 8
    mov rdx, qword [rel __uxb_arr_F]
    add rcx, rdx
    movsd xmm0, qword [rcx]
    movsd qword [rbp-96], xmm0
    ; .\tests\coordination_20260913\s064_f64_array_probe.uxb:6:9 CALL lexeme=1 ;
    mov rax, qword [rbp-96]
    mov rcx, rax
    sub rsp, 32
    call __uxb_rt_print_i64
    add rsp, 32
    ; .\tests\coordination_20260913\s064_f64_array_probe.uxb:6:9 CALL lexeme=1 ;
    sub rsp, 32
    call __uxb_rt_print_newline
    add rsp, 32
    ; .\tests\coordination_20260913\s064_f64_array_probe.uxb:7:9 LOAD_CONST lexeme=2 ;
    mov rax, 2
    mov qword [rbp-104], rax
    ; .\tests\coordination_20260913\s064_f64_array_probe.uxb:7:9 LOAD_INDEXED lexeme=2 ;
    mov rcx, qword [rbp-104]
    imul rcx, 8
    mov rdx, qword [rel __uxb_arr_F]
    add rcx, rdx
    movsd xmm0, qword [rcx]
    movsd qword [rbp-112], xmm0
    ; .\tests\coordination_20260913\s064_f64_array_probe.uxb:7:9 CALL lexeme=2 ;
    mov rax, qword [rbp-112]
    mov rcx, rax
    sub rsp, 32
    call __uxb_rt_print_i64
    add rsp, 32
    ; .\tests\coordination_20260913\s064_f64_array_probe.uxb:7:9 CALL lexeme=2 ;
    sub rsp, 32
    call __uxb_rt_print_newline
    add rsp, 32
    ; .\tests\coordination_20260913\s064_f64_array_probe.uxb:7:9 RET lexeme=2 ;
    xor rax, rax
    jmp .Lmir_epilogue_MAIN_0
.Lmir_epilogue_MAIN_0:
    add rsp, 152
    pop rbx
    pop rbp
    ret
.Lmir_divzero_MAIN_0:
    mov rax, 2
    jmp .Lmir_epilogue_MAIN_0
