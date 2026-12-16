bits 64
default rel

extern __uxb_rt_list_new
extern __uxb_rt_dict_new
extern __uxb_rt_set_new
extern __uxb_rt_list_add
extern __uxb_rt_runtime_error_exit
extern __uxb_rt_list_get
extern __uxb_rt_print_i64
extern __uxb_rt_print_newline
extern __uxb_rt_list_set
extern __uxb_rt_list_remove
extern __uxb_rt_list_len
extern __uxb_rt_list_clear
extern __uxb_rt_str_store
extern __uxb_rt_dict_set
extern __uxb_rt_dict_get
extern __uxb_rt_dict_len
extern __uxb_rt_dict_clear
extern __uxb_rt_set_add
extern __uxb_rt_set_has
extern __uxb_rt_set_remove
extern __uxb_rt_set_len
extern __uxb_rt_set_clear
extern __uxb_rt_exc_uncaught

section .data
uxb_g_XS: dq 0
uxb_g_D: dq 0
uxb_g_S: dq 0
__uxb_mir_str_0: db 84,82,58,32,76,73,83,84,39,101,32,101,107,108,101,109,101,32,98,97,115,97,114,105,115,105,122,32,40,103,101,99,101,114,115,105,122,32,104,97,110,100,108,101,41,32,124,32,69,78,58,32,76,73,83,84,32,97,100,100,32,102,97,105,108,101,100,32,40,105,110,118,97,108,105,100,32,104,97,110,100,108,101,41,0
__uxb_mir_str_1: db 84,82,58,32,76,73,83,84,32,100,105,122,105,110,32,115,105,110,105,114,105,32,100,105,115,105,32,118,101,121,97,32,103,101,99,101,114,115,105,122,32,104,97,110,100,108,101,32,124,32,69,78,58,32,76,73,83,84,32,105,110,100,101,120,32,111,117,116,32,111,102,32,114,97,110,103,101,32,111,114,32,104,97,110,100,108,101,32,105,110,118,97,108,105,100,0
__uxb_mir_str_2: db 84,82,58,32,76,73,83,84,32,100,105,122,105,110,32,115,105,110,105,114,105,32,100,105,115,105,32,124,32,69,78,58,32,76,73,83,84,32,105,110,100,101,120,32,111,117,116,32,111,102,32,114,97,110,103,101,0
__uxb_mir_str_3: db 84,82,58,32,76,73,83,84,76,69,78,32,103,101,99,101,114,115,105,122,32,104,97,110,100,108,101,32,124,32,69,78,58,32,76,73,83,84,76,69,78,32,105,110,118,97,108,105,100,32,104,97,110,100,108,101,0
__uxb_mir_str_4: db 84,82,58,32,76,73,83,84,67,76,69,65,82,32,98,97,115,97,114,105,115,105,122,32,40,103,101,99,101,114,115,105,122,32,104,97,110,100,108,101,41,32,124,32,69,78,58,32,76,73,83,84,67,76,69,65,82,32,102,97,105,108,101,100,32,40,105,110,118,97,108,105,100,32,104,97,110,100,108,101,41,0
__uxb_mir_str_5: db 97,0
__uxb_mir_str_6: db 84,82,58,32,68,73,67,84,39,101,32,121,97,122,109,97,32,98,97,115,97,114,105,115,105,122,32,40,103,101,99,101,114,115,105,122,32,104,97,110,100,108,101,41,32,124,32,69,78,58,32,68,73,67,84,32,115,101,116,32,102,97,105,108,101,100,32,40,105,110,118,97,108,105,100,32,104,97,110,100,108,101,41,0
__uxb_mir_str_7: db 84,82,58,32,68,73,67,84,32,97,110,97,104,116,97,114,105,32,98,117,108,117,110,97,109,97,100,105,32,118,101,121,97,32,104,97,110,100,108,101,32,103,101,99,101,114,115,105,122,32,124,32,69,78,58,32,68,73,67,84,32,107,101,121,32,110,111,116,32,102,111,117,110,100,32,111,114,32,104,97,110,100,108,101,32,105,110,118,97,108,105,100,0
__uxb_mir_str_8: db 84,82,58,32,68,73,67,84,76,69,78,32,103,101,99,101,114,115,105,122,32,104,97,110,100,108,101,32,124,32,69,78,58,32,68,73,67,84,76,69,78,32,105,110,118,97,108,105,100,32,104,97,110,100,108,101,0
__uxb_mir_str_9: db 84,82,58,32,68,73,67,84,67,76,69,65,82,32,98,97,115,97,114,105,115,105,122,32,40,103,101,99,101,114,115,105,122,32,104,97,110,100,108,101,41,32,124,32,69,78,58,32,68,73,67,84,67,76,69,65,82,32,102,97,105,108,101,100,32,40,105,110,118,97,108,105,100,32,104,97,110,100,108,101,41,0
__uxb_mir_str_10: db 120,0
__uxb_mir_str_11: db 84,82,58,32,83,69,84,39,101,32,101,107,108,101,109,101,32,98,97,115,97,114,105,115,105,122,32,40,103,101,99,101,114,115,105,122,32,104,97,110,100,108,101,41,32,124,32,69,78,58,32,83,69,84,32,97,100,100,32,102,97,105,108,101,100,32,40,105,110,118,97,108,105,100,32,104,97,110,100,108,101,41,0
__uxb_mir_str_12: db 84,82,58,32,83,69,84,39,116,101,110,32,99,105,107,97,114,109,97,32,98,97,115,97,114,105,115,105,122,32,40,103,101,99,101,114,115,105,122,32,104,97,110,100,108,101,41,32,124,32,69,78,58,32,83,69,84,32,114,101,109,111,118,101,32,102,97,105,108,101,100,32,40,105,110,118,97,108,105,100,32,104,97,110,100,108,101,41,0
__uxb_mir_str_13: db 84,82,58,32,83,69,84,76,69,78,32,103,101,99,101,114,115,105,122,32,104,97,110,100,108,101,32,124,32,69,78,58,32,83,69,84,76,69,78,32,105,110,118,97,108,105,100,32,104,97,110,100,108,101,0
__uxb_mir_str_14: db 84,82,58,32,83,69,84,67,76,69,65,82,32,98,97,115,97,114,105,115,105,122,32,40,103,101,99,101,114,115,105,122,32,104,97,110,100,108,101,41,32,124,32,69,78,58,32,83,69,84,67,76,69,65,82,32,102,97,105,108,101,100,32,40,105,110,118,97,108,105,100,32,104,97,110,100,108,101,41,0

section .text
global main
main:
    push rbp
    mov rbp, rsp
    push rbx
    ; uxb register discipline: rax=result r10=rhs r11=temp rcx/rdx/r8/r9=call args rbx=saved
    mov r11, rsp
    sub r11, 424
    test byte [r11], 0
    sub rsp, 424
    mov qword [rbp-352], rsi
    mov qword [rbp-360], rdi
    mov qword [rbp-368], r12
    mov qword [rbp-376], r13
    mov qword [rbp-384], r14
    mov qword [rbp-392], r15
    mov qword [rbp-200], 0
    mov qword [rbp-224], 0
    mov qword [rbp-264], 0
    mov qword [rbp-280], 0
    mov qword [rbp-296], 0
    mov qword [rbp-312], 0
    sub rsp, 32
    call __uxb_mir_register_literal_spans
    add rsp, 32
.Lmir_block_0:
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:1:1 LOAD_CONST lexeme=DIM ;
    mov rax, 0
    mov qword [rbp-16], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:1:1 STORE_VAR lexeme=DIM ;
    mov rax, qword [rbp-16]
    mov qword [rel uxb_g_XS], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:2:1 LOAD_CONST lexeme=DIM ;
    mov rax, 0
    mov qword [rbp-24], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:2:1 STORE_VAR lexeme=DIM ;
    mov rax, qword [rbp-24]
    mov qword [rel uxb_g_D], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:3:1 LOAD_CONST lexeme=DIM ;
    mov rax, 0
    mov qword [rbp-32], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:3:1 STORE_VAR lexeme=DIM ;
    mov rax, qword [rbp-32]
    mov qword [rel uxb_g_S], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:4:6 CALL lexeme=listnew ;
    sub rsp, 32
    call __uxb_rt_list_new
    add rsp, 32
    mov qword [rbp-40], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:4:6 STORE_VAR lexeme=listnew ;
    mov rax, qword [rbp-40]
    mov qword [rel uxb_g_XS], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:5:5 CALL lexeme=dictnew ;
    sub rsp, 32
    call __uxb_rt_dict_new
    add rsp, 32
    mov qword [rbp-48], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:5:5 STORE_VAR lexeme=dictnew ;
    mov rax, qword [rbp-48]
    mov qword [rel uxb_g_D], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:6:5 CALL lexeme=setnew ;
    sub rsp, 32
    call __uxb_rt_set_new
    add rsp, 32
    mov qword [rbp-56], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:6:5 STORE_VAR lexeme=setnew ;
    mov rax, qword [rbp-56]
    mov qword [rel uxb_g_S], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:7:13 LOAD_CONST lexeme=10 ;
    mov rax, 10
    mov qword [rbp-64], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:7:1 CALL lexeme=listadd ;
    mov r10, qword [rel uxb_g_XS]
    mov r11, qword [rbp-64]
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
    mov qword [rbp-72], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:7:1 STORE_VAR lexeme=listadd ;
    mov rax, qword [rbp-72]
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-80], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:8:13 LOAD_CONST lexeme=20 ;
    mov rax, 20
    mov qword [rbp-88], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:8:1 CALL lexeme=listadd ;
    mov r10, qword [rel uxb_g_XS]
    mov r11, qword [rbp-88]
    mov rcx, r10
    mov rdx, 1
    mov r8, r11
    sub rsp, 32
    call __uxb_rt_list_add
    add rsp, 32
    cmp rax, 0
    jne .Lmir_COLLOK_8
    lea rcx, [rel __uxb_mir_str_0]
    sub rsp, 32
    call __uxb_rt_runtime_error_exit
    add rsp, 32
.Lmir_COLLOK_8:
    mov rax, -1
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-96], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:8:1 STORE_VAR lexeme=listadd ;
    mov rax, qword [rbp-96]
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-80], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:9:19 LOAD_CONST lexeme=0 ;
    mov rax, 0
    mov qword [rbp-104], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:9:7 CALL lexeme=listget ;
    mov r10, qword [rel uxb_g_XS]
    mov r11, qword [rbp-104]
    lea r13, [rbp-112]
    mov rcx, r10
    mov rdx, r11
    mov r8, r13
    sub rsp, 32
    call __uxb_rt_list_get
    add rsp, 32
    cmp rax, 0
    jne .Lmir_COLLOK_9
    lea rcx, [rel __uxb_mir_str_1]
    sub rsp, 32
    call __uxb_rt_runtime_error_exit
    add rsp, 32
.Lmir_COLLOK_9:
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:9:7 CALL lexeme=listget ;
    mov rax, qword [rbp-112]
    movsxd rax, eax
    mov rcx, rax
    sub rsp, 32
    call __uxb_rt_print_i64
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:9:7 CALL lexeme=listget ;
    sub rsp, 32
    call __uxb_rt_print_newline
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:10:13 LOAD_CONST lexeme=1 ;
    mov rax, 1
    mov qword [rbp-120], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:10:16 LOAD_CONST lexeme=30 ;
    mov rax, 30
    mov qword [rbp-128], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:10:1 CALL lexeme=listset ;
    mov r10, qword [rel uxb_g_XS]
    mov r11, qword [rbp-120]
    mov r13, qword [rbp-128]
    sub rsp, 64
    mov qword [rsp+32], r10
    mov qword [rsp+40], r11
    mov qword [rsp+48], 1
    mov qword [rsp+56], r13
    mov rcx, qword [rsp+32]
    mov rdx, qword [rsp+40]
    mov r8, qword [rsp+48]
    mov r9, qword [rsp+56]
    call __uxb_rt_list_set
    add rsp, 64
    cmp rax, 0
    jne .Lmir_COLLOK_10
    lea rcx, [rel __uxb_mir_str_1]
    sub rsp, 32
    call __uxb_rt_runtime_error_exit
    add rsp, 32
.Lmir_COLLOK_10:
    mov rax, -1
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-136], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:10:1 STORE_VAR lexeme=listset ;
    mov rax, qword [rbp-136]
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-80], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:11:19 LOAD_CONST lexeme=1 ;
    mov rax, 1
    mov qword [rbp-144], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:11:7 CALL lexeme=listget ;
    mov r10, qword [rel uxb_g_XS]
    mov r11, qword [rbp-144]
    lea r13, [rbp-152]
    mov rcx, r10
    mov rdx, r11
    mov r8, r13
    sub rsp, 32
    call __uxb_rt_list_get
    add rsp, 32
    cmp rax, 0
    jne .Lmir_COLLOK_11
    lea rcx, [rel __uxb_mir_str_1]
    sub rsp, 32
    call __uxb_rt_runtime_error_exit
    add rsp, 32
.Lmir_COLLOK_11:
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:11:7 CALL lexeme=listget ;
    mov rax, qword [rbp-152]
    movsxd rax, eax
    mov rcx, rax
    sub rsp, 32
    call __uxb_rt_print_i64
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:11:7 CALL lexeme=listget ;
    sub rsp, 32
    call __uxb_rt_print_newline
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:12:16 LOAD_CONST lexeme=0 ;
    mov rax, 0
    mov qword [rbp-160], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:12:1 CALL lexeme=listremove ;
    mov r10, qword [rel uxb_g_XS]
    mov r11, qword [rbp-160]
    mov rcx, r10
    mov rdx, r11
    sub rsp, 32
    call __uxb_rt_list_remove
    add rsp, 32
    cmp rax, 0
    jne .Lmir_COLLOK_12
    lea rcx, [rel __uxb_mir_str_2]
    sub rsp, 32
    call __uxb_rt_runtime_error_exit
    add rsp, 32
.Lmir_COLLOK_12:
    mov rax, -1
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-168], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:12:1 STORE_VAR lexeme=listremove ;
    mov rax, qword [rbp-168]
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-80], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:13:7 CALL lexeme=listlen ;
    mov r10, qword [rel uxb_g_XS]
    mov rcx, r10
    sub rsp, 32
    call __uxb_rt_list_len
    add rsp, 32
    cmp rax, -1
    jne .Lmir_COLLOK_13
    lea rcx, [rel __uxb_mir_str_3]
    sub rsp, 32
    call __uxb_rt_runtime_error_exit
    add rsp, 32
.Lmir_COLLOK_13:
    movsxd rax, eax
    mov qword [rbp-176], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:13:7 CALL lexeme=listlen ;
    mov rax, qword [rbp-176]
    movsxd rax, eax
    mov rcx, rax
    sub rsp, 32
    call __uxb_rt_print_i64
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:13:7 CALL lexeme=listlen ;
    sub rsp, 32
    call __uxb_rt_print_newline
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:14:1 CALL lexeme=listclear ;
    mov r10, qword [rel uxb_g_XS]
    mov rcx, r10
    sub rsp, 32
    call __uxb_rt_list_clear
    add rsp, 32
    cmp rax, 0
    jne .Lmir_COLLOK_14
    lea rcx, [rel __uxb_mir_str_4]
    sub rsp, 32
    call __uxb_rt_runtime_error_exit
    add rsp, 32
.Lmir_COLLOK_14:
    mov rax, -1
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-184], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:14:1 STORE_VAR lexeme=listclear ;
    mov rax, qword [rbp-184]
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-80], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:15:7 CALL lexeme=listlen ;
    mov r10, qword [rel uxb_g_XS]
    mov rcx, r10
    sub rsp, 32
    call __uxb_rt_list_len
    add rsp, 32
    cmp rax, -1
    jne .Lmir_COLLOK_15
    lea rcx, [rel __uxb_mir_str_3]
    sub rsp, 32
    call __uxb_rt_runtime_error_exit
    add rsp, 32
.Lmir_COLLOK_15:
    movsxd rax, eax
    mov qword [rbp-192], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:15:7 CALL lexeme=listlen ;
    mov rax, qword [rbp-192]
    movsxd rax, eax
    mov rcx, rax
    sub rsp, 32
    call __uxb_rt_print_i64
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:15:7 CALL lexeme=listlen ;
    sub rsp, 32
    call __uxb_rt_print_newline
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:16:14 LOAD_CONST lexeme=a ;
    lea rax, [rel __uxb_mir_str_5]
    mov r11, rax
    lea rcx, [rbp-200]
    mov rdx, r11
    sub rsp, 32
    call __uxb_rt_str_store
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:16:17 LOAD_CONST lexeme=7 ;
    mov rax, 7
    mov qword [rbp-208], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:16:1 CALL lexeme=dictset ;
    mov r11, qword [rbp-200]
    mov r13, qword [rbp-208]
    mov r10, qword [rel uxb_g_D]
    sub rsp, 64
    mov qword [rsp+32], r10
    mov qword [rsp+40], r11
    mov qword [rsp+48], 1
    mov qword [rsp+56], r13
    mov rcx, qword [rsp+32]
    mov rdx, qword [rsp+40]
    mov r8, qword [rsp+48]
    mov r9, qword [rsp+56]
    call __uxb_rt_dict_set
    add rsp, 64
    cmp rax, 0
    jne .Lmir_COLLOK_16
    lea rcx, [rel __uxb_mir_str_6]
    sub rsp, 32
    call __uxb_rt_runtime_error_exit
    add rsp, 32
.Lmir_COLLOK_16:
    mov rax, -1
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-216], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:16:1 STORE_VAR lexeme=dictset ;
    mov rax, qword [rbp-216]
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-80], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:17:20 LOAD_CONST lexeme=a ;
    lea rax, [rel __uxb_mir_str_5]
    mov r11, rax
    lea rcx, [rbp-224]
    mov rdx, r11
    sub rsp, 32
    call __uxb_rt_str_store
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:17:7 CALL lexeme=dictget ;
    mov r11, qword [rbp-224]
    mov r10, qword [rel uxb_g_D]
    lea r13, [rbp-232]
    mov rcx, r10
    mov rdx, r11
    mov r8, r13
    sub rsp, 32
    call __uxb_rt_dict_get
    add rsp, 32
    cmp rax, 0
    jne .Lmir_COLLOK_17
    lea rcx, [rel __uxb_mir_str_7]
    sub rsp, 32
    call __uxb_rt_runtime_error_exit
    add rsp, 32
.Lmir_COLLOK_17:
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:17:7 CALL lexeme=dictget ;
    mov rax, qword [rbp-232]
    mov rcx, rax
    sub rsp, 32
    call __uxb_rt_print_i64
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:17:7 CALL lexeme=dictget ;
    sub rsp, 32
    call __uxb_rt_print_newline
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:18:7 CALL lexeme=dictlen ;
    mov r10, qword [rel uxb_g_D]
    mov rcx, r10
    sub rsp, 32
    call __uxb_rt_dict_len
    add rsp, 32
    cmp rax, -1
    jne .Lmir_COLLOK_18
    lea rcx, [rel __uxb_mir_str_8]
    sub rsp, 32
    call __uxb_rt_runtime_error_exit
    add rsp, 32
.Lmir_COLLOK_18:
    movsxd rax, eax
    mov qword [rbp-240], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:18:7 CALL lexeme=dictlen ;
    mov rax, qword [rbp-240]
    movsxd rax, eax
    mov rcx, rax
    sub rsp, 32
    call __uxb_rt_print_i64
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:18:7 CALL lexeme=dictlen ;
    sub rsp, 32
    call __uxb_rt_print_newline
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:19:1 CALL lexeme=dictclear ;
    mov r10, qword [rel uxb_g_D]
    mov rcx, r10
    sub rsp, 32
    call __uxb_rt_dict_clear
    add rsp, 32
    cmp rax, 0
    jne .Lmir_COLLOK_19
    lea rcx, [rel __uxb_mir_str_9]
    sub rsp, 32
    call __uxb_rt_runtime_error_exit
    add rsp, 32
.Lmir_COLLOK_19:
    mov rax, -1
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-248], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:19:1 STORE_VAR lexeme=dictclear ;
    mov rax, qword [rbp-248]
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-80], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:20:7 CALL lexeme=dictlen ;
    mov r10, qword [rel uxb_g_D]
    mov rcx, r10
    sub rsp, 32
    call __uxb_rt_dict_len
    add rsp, 32
    cmp rax, -1
    jne .Lmir_COLLOK_20
    lea rcx, [rel __uxb_mir_str_8]
    sub rsp, 32
    call __uxb_rt_runtime_error_exit
    add rsp, 32
.Lmir_COLLOK_20:
    movsxd rax, eax
    mov qword [rbp-256], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:20:7 CALL lexeme=dictlen ;
    mov rax, qword [rbp-256]
    movsxd rax, eax
    mov rcx, rax
    sub rsp, 32
    call __uxb_rt_print_i64
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:20:7 CALL lexeme=dictlen ;
    sub rsp, 32
    call __uxb_rt_print_newline
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:21:13 LOAD_CONST lexeme=x ;
    lea rax, [rel __uxb_mir_str_10]
    mov r11, rax
    lea rcx, [rbp-264]
    mov rdx, r11
    sub rsp, 32
    call __uxb_rt_str_store
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:21:1 CALL lexeme=setadd ;
    mov r11, qword [rbp-264]
    mov r10, qword [rel uxb_g_S]
    mov rcx, r10
    mov rdx, r11
    sub rsp, 32
    call __uxb_rt_set_add
    add rsp, 32
    cmp rax, 0
    jne .Lmir_COLLOK_21
    lea rcx, [rel __uxb_mir_str_11]
    sub rsp, 32
    call __uxb_rt_runtime_error_exit
    add rsp, 32
.Lmir_COLLOK_21:
    mov rax, -1
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-272], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:21:1 STORE_VAR lexeme=setadd ;
    mov rax, qword [rbp-272]
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-80], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:22:19 LOAD_CONST lexeme=x ;
    lea rax, [rel __uxb_mir_str_10]
    mov r11, rax
    lea rcx, [rbp-280]
    mov rdx, r11
    sub rsp, 32
    call __uxb_rt_str_store
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:22:7 CALL lexeme=sethas ;
    mov r11, qword [rbp-280]
    mov r10, qword [rel uxb_g_S]
    mov rcx, r10
    mov rdx, r11
    sub rsp, 32
    call __uxb_rt_set_has
    add rsp, 32
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-288], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:22:7 CALL lexeme=sethas ;
    mov rax, qword [rbp-288]
    mov rcx, rax
    sub rsp, 32
    call __uxb_rt_print_i64
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:22:7 CALL lexeme=sethas ;
    sub rsp, 32
    call __uxb_rt_print_newline
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:23:16 LOAD_CONST lexeme=x ;
    lea rax, [rel __uxb_mir_str_10]
    mov r11, rax
    lea rcx, [rbp-296]
    mov rdx, r11
    sub rsp, 32
    call __uxb_rt_str_store
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:23:1 CALL lexeme=setremove ;
    mov r11, qword [rbp-296]
    mov r10, qword [rel uxb_g_S]
    mov rcx, r10
    mov rdx, r11
    sub rsp, 32
    call __uxb_rt_set_remove
    add rsp, 32
    cmp rax, 0
    jne .Lmir_COLLOK_22
    lea rcx, [rel __uxb_mir_str_12]
    sub rsp, 32
    call __uxb_rt_runtime_error_exit
    add rsp, 32
.Lmir_COLLOK_22:
    mov rax, -1
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-304], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:23:1 STORE_VAR lexeme=setremove ;
    mov rax, qword [rbp-304]
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-80], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:24:19 LOAD_CONST lexeme=x ;
    lea rax, [rel __uxb_mir_str_10]
    mov r11, rax
    lea rcx, [rbp-312]
    mov rdx, r11
    sub rsp, 32
    call __uxb_rt_str_store
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:24:7 CALL lexeme=sethas ;
    mov r11, qword [rbp-312]
    mov r10, qword [rel uxb_g_S]
    mov rcx, r10
    mov rdx, r11
    sub rsp, 32
    call __uxb_rt_set_has
    add rsp, 32
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-320], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:24:7 CALL lexeme=sethas ;
    mov rax, qword [rbp-320]
    mov rcx, rax
    sub rsp, 32
    call __uxb_rt_print_i64
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:24:7 CALL lexeme=sethas ;
    sub rsp, 32
    call __uxb_rt_print_newline
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:25:7 CALL lexeme=setlen ;
    mov r10, qword [rel uxb_g_S]
    mov rcx, r10
    sub rsp, 32
    call __uxb_rt_set_len
    add rsp, 32
    cmp rax, -1
    jne .Lmir_COLLOK_23
    lea rcx, [rel __uxb_mir_str_13]
    sub rsp, 32
    call __uxb_rt_runtime_error_exit
    add rsp, 32
.Lmir_COLLOK_23:
    movsxd rax, eax
    mov qword [rbp-328], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:25:7 CALL lexeme=setlen ;
    mov rax, qword [rbp-328]
    movsxd rax, eax
    mov rcx, rax
    sub rsp, 32
    call __uxb_rt_print_i64
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:25:7 CALL lexeme=setlen ;
    sub rsp, 32
    call __uxb_rt_print_newline
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:26:1 CALL lexeme=setclear ;
    mov r10, qword [rel uxb_g_S]
    mov rcx, r10
    sub rsp, 32
    call __uxb_rt_set_clear
    add rsp, 32
    cmp rax, 0
    jne .Lmir_COLLOK_24
    lea rcx, [rel __uxb_mir_str_14]
    sub rsp, 32
    call __uxb_rt_runtime_error_exit
    add rsp, 32
.Lmir_COLLOK_24:
    mov rax, -1
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-336], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:26:1 STORE_VAR lexeme=setclear ;
    mov rax, qword [rbp-336]
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-80], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:27:7 CALL lexeme=setlen ;
    mov r10, qword [rel uxb_g_S]
    mov rcx, r10
    sub rsp, 32
    call __uxb_rt_set_len
    add rsp, 32
    cmp rax, -1
    jne .Lmir_COLLOK_25
    lea rcx, [rel __uxb_mir_str_13]
    sub rsp, 32
    call __uxb_rt_runtime_error_exit
    add rsp, 32
.Lmir_COLLOK_25:
    movsxd rax, eax
    mov qword [rbp-344], rax
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:27:7 CALL lexeme=setlen ;
    mov rax, qword [rbp-344]
    movsxd rax, eax
    mov rcx, rax
    sub rsp, 32
    call __uxb_rt_print_i64
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:27:7 CALL lexeme=setlen ;
    sub rsp, 32
    call __uxb_rt_print_newline
    add rsp, 32
    ; C:\Users\mete\Downloads\BasicOyunSource\UXBc_Clean\UXBc\uxb\tests\r2_typed_collections\provider_remaining.uxb:27:7 RET lexeme=setlen ;
    mov r10, 0
    mov rcx, r10
    sub rsp, 32
    call __uxb_rt_exc_uncaught
    add rsp, 32
    test rax, rax
    jz .Lmir_RET_NO_EXCEPTION_26
    mov rax, 1
    jmp .Lmir_epilogue_MAIN_0
.Lmir_RET_NO_EXCEPTION_26:
    xor rax, rax
    jmp .Lmir_epilogue_MAIN_0
.Lmir_epilogue_MAIN_0:
    mov rsi, qword [rbp-352]
    mov rdi, qword [rbp-360]
    mov r12, qword [rbp-368]
    mov r13, qword [rbp-376]
    mov r14, qword [rbp-384]
    mov r15, qword [rbp-392]
    add rsp, 424
    pop rbx
    pop rbp
    ret
.Lmir_divzero_MAIN_0:
    mov rax, 2
    jmp .Lmir_epilogue_MAIN_0
__uxb_mir_register_literal_spans:
    ret
