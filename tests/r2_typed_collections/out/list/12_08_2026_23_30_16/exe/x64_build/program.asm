bits 64
default rel

extern __uxb_rt_list_new
extern __uxb_rt_list_add
extern __uxb_rt_runtime_error_exit
extern __uxb_rt_list_len
extern __uxb_rt_print_i64
extern __uxb_rt_print_newline
extern __uxb_rt_exc_uncaught

section .data
uxb_g_VALUES: dq 0
__uxb_mir_str_0: db 84,82,58,32,76,73,83,84,39,101,32,101,107,108,101,109,101,32,98,97,115,97,114,105,115,105,122,32,40,103,101,99,101,114,115,105,122,32,104,97,110,100,108,101,41,32,124,32,69,78,58,32,76,73,83,84,32,97,100,100,32,102,97,105,108,101,100,32,40,105,110,118,97,108,105,100,32,104,97,110,100,108,101,41,0
__uxb_mir_str_1: db 84,82,58,32,76,73,83,84,76,69,78,32,103,101,99,101,114,115,105,122,32,104,97,110,100,108,101,32,124,32,69,78,58,32,76,73,83,84,76,69,78,32,105,110,118,97,108,105,100,32,104,97,110,100,108,101,0

section .text
global main
main:
    push rbp
    mov rbp, rsp
    push rbx
    ; uxb register discipline: rax=result r10=rhs r11=temp rcx/rdx/r8/r9=call args rbx=saved
    mov r11, rsp
    sub r11, 136
    test byte [r11], 0
    sub rsp, 136
    mov qword [rbp-64], rsi
    mov qword [rbp-72], rdi
    mov qword [rbp-80], r12
    mov qword [rbp-88], r13
    mov qword [rbp-96], r14
    mov qword [rbp-104], r15
    sub rsp, 32
    call __uxb_mir_register_literal_spans
    add rsp, 32
.Lmir_block_0:
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\list_of_i32.uxb:1:1 LOAD_CONST lexeme=DIM ;
    mov rax, 0
    mov qword [rbp-16], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\list_of_i32.uxb:1:1 STORE_VAR lexeme=DIM ;
    mov rax, qword [rbp-16]
    mov qword [rel uxb_g_VALUES], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\list_of_i32.uxb:2:10 CALL lexeme=listnew ;
    sub rsp, 32
    call __uxb_rt_list_new
    add rsp, 32
    mov qword [rbp-24], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\list_of_i32.uxb:2:10 STORE_VAR lexeme=listnew ;
    mov rax, qword [rbp-24]
    mov qword [rel uxb_g_VALUES], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\list_of_i32.uxb:3:17 LOAD_CONST lexeme=7 ;
    mov rax, 7
    mov qword [rbp-32], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\list_of_i32.uxb:3:1 CALL lexeme=listadd ;
    mov r10, qword [rel uxb_g_VALUES]
    mov r11, qword [rbp-32]
    mov rcx, r10
    mov rdx, 1
    mov r8, r11
    sub rsp, 32
    call __uxb_rt_list_add
    add rsp, 32
    cmp rax, 0
    jne .Lmir_COLLOK_7
    lea rcx, [rel __uxb_mir_str_0]
    sub rsp, 32
    call __uxb_rt_runtime_error_exit
    add rsp, 32
.Lmir_COLLOK_7:
    mov rax, -1
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-40], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\list_of_i32.uxb:3:1 STORE_VAR lexeme=listadd ;
    mov rax, qword [rbp-40]
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-48], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\list_of_i32.uxb:4:7 CALL lexeme=listlen ;
    mov r10, qword [rel uxb_g_VALUES]
    mov rcx, r10
    sub rsp, 32
    call __uxb_rt_list_len
    add rsp, 32
    cmp rax, -1
    jne .Lmir_COLLOK_8
    lea rcx, [rel __uxb_mir_str_1]
    sub rsp, 32
    call __uxb_rt_runtime_error_exit
    add rsp, 32
.Lmir_COLLOK_8:
    movsxd rax, eax
    mov qword [rbp-56], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\list_of_i32.uxb:4:7 CALL lexeme=listlen ;
    mov rax, qword [rbp-56]
    movsxd rax, eax
    mov rcx, rax
    sub rsp, 32
    call __uxb_rt_print_i64
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\list_of_i32.uxb:4:7 CALL lexeme=listlen ;
    sub rsp, 32
    call __uxb_rt_print_newline
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\list_of_i32.uxb:4:7 RET lexeme=listlen ;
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
    mov rsi, qword [rbp-64]
    mov rdi, qword [rbp-72]
    mov r12, qword [rbp-80]
    mov r13, qword [rbp-88]
    mov r14, qword [rbp-96]
    mov r15, qword [rbp-104]
    add rsp, 136
    pop rbx
    pop rbp
    ret
.Lmir_divzero_MAIN_0:
    mov rax, 2
    jmp .Lmir_epilogue_MAIN_0
__uxb_mir_register_literal_spans:
    ret
