bits 64
default rel

extern calloc
extern __uxb_rt_runtime_error_exit
extern __uxb_rt_print_i64
extern __uxb_rt_print_newline

section .data
uxb_g_G: dq 0
uxb_g_NEG: dq 0
__uxb_mir_str_0: db 68,105,122,105,32,98,101,108,108,101,107,32,97,121,105,114,109,97,32,98,97,115,97,114,105,115,105,122,32,47,32,97,114,114,97,121,32,109,101,109,111,114,121,32,97,108,108,111,99,97,116,105,111,110,32,102,97,105,108,101,100,58,32,95,95,117,120,98,95,97,114,114,95,71,0
__uxb_mir_str_1: db 68,105,122,105,32,98,101,108,108,101,107,32,97,121,105,114,109,97,32,98,97,115,97,114,105,115,105,122,32,47,32,97,114,114,97,121,32,109,101,109,111,114,121,32,97,108,108,111,99,97,116,105,111,110,32,102,97,105,108,101,100,58,32,95,95,117,120,98,95,97,114,114,95,78,69,71,0

section .bss
__uxb_arr_G: resq 1
__uxb_arr_NEG: resq 1

section .text
global main
main:
    push rbp
    mov rbp, rsp
    push rbx
    ; uxb register discipline: rax=result r10=rhs r11=temp rcx/rdx/r8/r9=call args rbx=saved
    sub rsp, 264
.Lmir_block_0:
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:1:1 DIM lexeme=DIM ;
    mov rcx, 1
    mov rdx, 12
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
    mov qword [rel __uxb_arr_G], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:2:8 LOAD_CONST lexeme=100 ;
    mov rax, 100
    mov qword [rbp-24], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:2:3 LOAD_CONST lexeme=1 ;
    mov rax, 1
    mov qword [rbp-32], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:2:3 STORE_INDEXED lexeme=1 ;
    mov rcx, qword [rbp-32]
    sub rcx, 1
    imul rcx, 4
    mov rdx, qword [rel __uxb_arr_G]
    add rcx, rdx
    mov rax, qword [rbp-24]
    mov dword [rcx], eax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:3:8 LOAD_CONST lexeme=200 ;
    mov rax, 200
    mov qword [rbp-40], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:3:3 LOAD_CONST lexeme=2 ;
    mov rax, 2
    mov qword [rbp-48], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:3:3 STORE_INDEXED lexeme=2 ;
    mov rcx, qword [rbp-48]
    sub rcx, 1
    imul rcx, 4
    mov rdx, qword [rel __uxb_arr_G]
    add rcx, rdx
    mov rax, qword [rbp-40]
    mov dword [rcx], eax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:4:8 LOAD_CONST lexeme=300 ;
    mov rax, 300
    mov qword [rbp-56], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:4:3 LOAD_CONST lexeme=3 ;
    mov rax, 3
    mov qword [rbp-64], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:4:3 STORE_INDEXED lexeme=3 ;
    mov rcx, qword [rbp-64]
    sub rcx, 1
    imul rcx, 4
    mov rdx, qword [rel __uxb_arr_G]
    add rcx, rdx
    mov rax, qword [rbp-56]
    mov dword [rcx], eax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:5:9 LOAD_CONST lexeme=1 ;
    mov rax, 1
    mov qword [rbp-72], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:5:9 LOAD_INDEXED lexeme=1 ;
    mov rcx, qword [rbp-72]
    sub rcx, 1
    imul rcx, 4
    mov rdx, qword [rel __uxb_arr_G]
    add rcx, rdx
    mov eax, dword [rcx]
    mov qword [rbp-80], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:5:9 CALL lexeme=1 ;
    mov rax, qword [rbp-80]
    mov rcx, rax
    sub rsp, 32
    call __uxb_rt_print_i64
    add rsp, 32
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:5:9 CALL lexeme=1 ;
    sub rsp, 32
    call __uxb_rt_print_newline
    add rsp, 32
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:6:9 LOAD_CONST lexeme=2 ;
    mov rax, 2
    mov qword [rbp-88], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:6:9 LOAD_INDEXED lexeme=2 ;
    mov rcx, qword [rbp-88]
    sub rcx, 1
    imul rcx, 4
    mov rdx, qword [rel __uxb_arr_G]
    add rcx, rdx
    mov eax, dword [rcx]
    mov qword [rbp-96], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:6:9 CALL lexeme=2 ;
    mov rax, qword [rbp-96]
    mov rcx, rax
    sub rsp, 32
    call __uxb_rt_print_i64
    add rsp, 32
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:6:9 CALL lexeme=2 ;
    sub rsp, 32
    call __uxb_rt_print_newline
    add rsp, 32
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:7:9 LOAD_CONST lexeme=3 ;
    mov rax, 3
    mov qword [rbp-104], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:7:9 LOAD_INDEXED lexeme=3 ;
    mov rcx, qword [rbp-104]
    sub rcx, 1
    imul rcx, 4
    mov rdx, qword [rel __uxb_arr_G]
    add rcx, rdx
    mov eax, dword [rcx]
    mov qword [rbp-112], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:7:9 CALL lexeme=3 ;
    mov rax, qword [rbp-112]
    mov rcx, rax
    sub rsp, 32
    call __uxb_rt_print_i64
    add rsp, 32
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:7:9 CALL lexeme=3 ;
    sub rsp, 32
    call __uxb_rt_print_newline
    add rsp, 32
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:9:1 DIM lexeme=DIM ;
    mov rcx, 1
    mov rdx, 20
    sub rsp, 32
    call calloc
    add rsp, 32
    test rax, rax
    jnz .Lmir_ARR_ALLOC_OK_2
    lea rcx, [rel __uxb_mir_str_1]
    sub rsp, 32
    call __uxb_rt_runtime_error_exit
    add rsp, 32
.Lmir_ARR_ALLOC_OK_2:
    mov qword [rel __uxb_arr_NEG], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:10:11 LOAD_CONST lexeme=5 ;
    mov rax, 5
    mov qword [rbp-120], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:10:5 LOAD_CONST lexeme=- ;
    mov rax, -2
    mov qword [rbp-128], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:10:5 STORE_INDEXED lexeme=- ;
    mov rcx, qword [rbp-128]
    sub rcx, -2
    imul rcx, 4
    mov rdx, qword [rel __uxb_arr_NEG]
    add rcx, rdx
    mov rax, qword [rbp-120]
    mov dword [rcx], eax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:11:11 LOAD_CONST lexeme=6 ;
    mov rax, 6
    mov qword [rbp-136], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:11:5 LOAD_CONST lexeme=- ;
    mov rax, -1
    mov qword [rbp-144], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:11:5 STORE_INDEXED lexeme=- ;
    mov rcx, qword [rbp-144]
    sub rcx, -2
    imul rcx, 4
    mov rdx, qword [rel __uxb_arr_NEG]
    add rcx, rdx
    mov rax, qword [rbp-136]
    mov dword [rcx], eax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:12:10 LOAD_CONST lexeme=7 ;
    mov rax, 7
    mov qword [rbp-152], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:12:5 LOAD_CONST lexeme=0 ;
    mov rax, 0
    mov qword [rbp-160], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:12:5 STORE_INDEXED lexeme=0 ;
    mov rcx, qword [rbp-160]
    sub rcx, -2
    imul rcx, 4
    mov rdx, qword [rel __uxb_arr_NEG]
    add rcx, rdx
    mov rax, qword [rbp-152]
    mov dword [rcx], eax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:13:10 LOAD_CONST lexeme=8 ;
    mov rax, 8
    mov qword [rbp-168], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:13:5 LOAD_CONST lexeme=1 ;
    mov rax, 1
    mov qword [rbp-176], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:13:5 STORE_INDEXED lexeme=1 ;
    mov rcx, qword [rbp-176]
    sub rcx, -2
    imul rcx, 4
    mov rdx, qword [rel __uxb_arr_NEG]
    add rcx, rdx
    mov rax, qword [rbp-168]
    mov dword [rcx], eax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:14:10 LOAD_CONST lexeme=9 ;
    mov rax, 9
    mov qword [rbp-184], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:14:5 LOAD_CONST lexeme=2 ;
    mov rax, 2
    mov qword [rbp-192], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:14:5 STORE_INDEXED lexeme=2 ;
    mov rcx, qword [rbp-192]
    sub rcx, -2
    imul rcx, 4
    mov rdx, qword [rel __uxb_arr_NEG]
    add rcx, rdx
    mov rax, qword [rbp-184]
    mov dword [rcx], eax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:15:11 LOAD_CONST lexeme=- ;
    mov rax, -2
    mov qword [rbp-200], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:15:11 LOAD_INDEXED lexeme=- ;
    mov rcx, qword [rbp-200]
    sub rcx, -2
    imul rcx, 4
    mov rdx, qword [rel __uxb_arr_NEG]
    add rcx, rdx
    mov eax, dword [rcx]
    mov qword [rbp-208], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:15:11 CALL lexeme=- ;
    mov rax, qword [rbp-208]
    mov rcx, rax
    sub rsp, 32
    call __uxb_rt_print_i64
    add rsp, 32
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:15:11 CALL lexeme=- ;
    sub rsp, 32
    call __uxb_rt_print_newline
    add rsp, 32
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:16:11 LOAD_CONST lexeme=2 ;
    mov rax, 2
    mov qword [rbp-216], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:16:11 LOAD_INDEXED lexeme=2 ;
    mov rcx, qword [rbp-216]
    sub rcx, -2
    imul rcx, 4
    mov rdx, qword [rel __uxb_arr_NEG]
    add rcx, rdx
    mov eax, dword [rcx]
    mov qword [rbp-224], rax
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:16:11 CALL lexeme=2 ;
    mov rax, qword [rbp-224]
    mov rcx, rax
    sub rsp, 32
    call __uxb_rt_print_i64
    add rsp, 32
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:16:11 CALL lexeme=2 ;
    sub rsp, 32
    call __uxb_rt_print_newline
    add rsp, 32
    ; .\tests\coordination_20260913\s045_manual_and_local.uxb:16:11 RET lexeme=2 ;
    xor rax, rax
    jmp .Lmir_epilogue_MAIN_0
.Lmir_epilogue_MAIN_0:
    add rsp, 264
    pop rbx
    pop rbp
    ret
.Lmir_divzero_MAIN_0:
    mov rax, 2
    jmp .Lmir_epilogue_MAIN_0
