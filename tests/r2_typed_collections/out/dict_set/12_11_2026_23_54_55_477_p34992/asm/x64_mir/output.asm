bits 64
default rel

extern __uxb_rt_dict_new
extern __uxb_rt_str_store
extern __uxb_rt_dict_set
extern __uxb_rt_runtime_error_exit
extern __uxb_rt_dict_has
extern __uxb_rt_print_i64
extern __uxb_rt_print_newline
extern __uxb_rt_exc_uncaught

section .data
uxb_g_MEASURES: dq 0
__uxb_mir_str_0: db 112,105,0
__uxb_f64_lit_7: dq 0x400C000000000000
__uxb_mir_str_1: db 84,82,58,32,68,73,67,84,39,101,32,121,97,122,109,97,32,98,97,115,97,114,105,115,105,122,32,40,103,101,99,101,114,115,105,122,32,104,97,110,100,108,101,41,32,124,32,69,78,58,32,68,73,67,84,32,115,101,116,32,102,97,105,108,101,100,32,40,105,110,118,97,108,105,100,32,104,97,110,100,108,101,41,0

section .text
global main
main:
    push rbp
    mov rbp, rsp
    push rbx
    ; uxb register discipline: rax=result r10=rhs r11=temp rcx/rdx/r8/r9=call args rbx=saved
    mov r11, rsp
    sub r11, 152
    test byte [r11], 0
    sub rsp, 152
    mov qword [rbp-80], rsi
    mov qword [rbp-88], rdi
    mov qword [rbp-96], r12
    mov qword [rbp-104], r13
    mov qword [rbp-112], r14
    mov qword [rbp-120], r15
    mov qword [rbp-32], 0
    mov qword [rbp-64], 0
    sub rsp, 32
    call __uxb_mir_register_literal_spans
    add rsp, 32
.Lmir_block_0:
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\dict_set_has.uxb:1:1 LOAD_CONST lexeme=DIM ;
    mov rax, 0
    mov qword [rbp-16], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\dict_set_has.uxb:1:1 STORE_VAR lexeme=DIM ;
    mov rax, qword [rbp-16]
    mov qword [rel uxb_g_MEASURES], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\dict_set_has.uxb:2:12 CALL lexeme=dictnew ;
    sub rsp, 32
    call __uxb_rt_dict_new
    add rsp, 32
    mov qword [rbp-24], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\dict_set_has.uxb:2:12 STORE_VAR lexeme=dictnew ;
    mov rax, qword [rbp-24]
    mov qword [rel uxb_g_MEASURES], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\dict_set_has.uxb:3:21 LOAD_CONST lexeme=pi ;
    lea rax, [rel __uxb_mir_str_0]
    mov r11, rax
    lea rcx, [rbp-32]
    mov rdx, r11
    sub rsp, 32
    call __uxb_rt_str_store
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\dict_set_has.uxb:3:25 LOAD_CONST lexeme=3.5 ;
    movsd xmm0, qword [rel __uxb_f64_lit_7]
    movsd qword [rbp-40], xmm0
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\dict_set_has.uxb:3:1 CALL lexeme=dictset ;
    mov r11, qword [rbp-32]
    mov r13, qword [rbp-40]
    mov r10, qword [rel uxb_g_MEASURES]
    sub rsp, 64
    mov qword [rsp+32], r10
    mov qword [rsp+40], r11
    mov qword [rsp+48], 2
    mov qword [rsp+56], r13
    mov rcx, qword [rsp+32]
    mov rdx, qword [rsp+40]
    mov r8, qword [rsp+48]
    mov r9, qword [rsp+56]
    call __uxb_rt_dict_set
    add rsp, 64
    cmp rax, 0
    jne .Lmir_COLLOK_8
    lea rcx, [rel __uxb_mir_str_1]
    sub rsp, 32
    call __uxb_rt_runtime_error_exit
    add rsp, 32
.Lmir_COLLOK_8:
    mov rax, -1
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-48], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\dict_set_has.uxb:3:1 STORE_VAR lexeme=dictset ;
    mov rax, qword [rbp-48]
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-56], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\dict_set_has.uxb:4:27 LOAD_CONST lexeme=pi ;
    lea rax, [rel __uxb_mir_str_0]
    mov r11, rax
    lea rcx, [rbp-64]
    mov rdx, r11
    sub rsp, 32
    call __uxb_rt_str_store
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\dict_set_has.uxb:4:7 CALL lexeme=dicthas ;
    mov r11, qword [rbp-64]
    mov r10, qword [rel uxb_g_MEASURES]
    mov rcx, r10
    mov rdx, r11
    sub rsp, 32
    call __uxb_rt_dict_has
    add rsp, 32
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-72], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\dict_set_has.uxb:4:7 CALL lexeme=dicthas ;
    mov rax, qword [rbp-72]
    mov rcx, rax
    sub rsp, 32
    call __uxb_rt_print_i64
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\dict_set_has.uxb:4:7 CALL lexeme=dicthas ;
    sub rsp, 32
    call __uxb_rt_print_newline
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\dict_set_has.uxb:4:7 RET lexeme=dicthas ;
    mov r10, 0
    mov rcx, r10
    sub rsp, 32
    call __uxb_rt_exc_uncaught
    add rsp, 32
    test rax, rax
    jz .Lmir_RET_NO_EXCEPTION_9
    mov rax, 1
    jmp .Lmir_epilogue_MAIN_0
.Lmir_RET_NO_EXCEPTION_9:
    xor rax, rax
    jmp .Lmir_epilogue_MAIN_0
.Lmir_epilogue_MAIN_0:
    mov rsi, qword [rbp-80]
    mov rdi, qword [rbp-88]
    mov r12, qword [rbp-96]
    mov r13, qword [rbp-104]
    mov r14, qword [rbp-112]
    mov r15, qword [rbp-120]
    add rsp, 152
    pop rbx
    pop rbp
    ret
.Lmir_divzero_MAIN_0:
    mov rax, 2
    jmp .Lmir_epilogue_MAIN_0
__uxb_mir_register_literal_spans:
    ret
