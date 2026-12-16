bits 64
default rel

extern __uxb_rt_print_i64
extern __uxb_rt_print_newline

section .data
uxb_g_I: dq 0

section .text
global main
main:
    push rbp
    mov rbp, rsp
    push rbx
    ; uxb register discipline: rax=result r10=rhs r11=temp rcx/rdx/r8/r9=call args rbx=saved
    sub rsp, 152
.Lmir_block_0:
    ; .\tests\coordination_20260913\s020_both_probe.uxb:1:1 LOAD_CONST lexeme=DIM
    mov rax, 0
    movsxd rax, eax
    mov qword [rbp-16], rax
    ; .\tests\coordination_20260913\s020_both_probe.uxb:1:1 STORE_VAR lexeme=DIM
    mov rax, qword [rbp-16]
    movsxd rax, eax
    mov qword [rel uxb_g_I], rax
    ; .\tests\coordination_20260913\s020_both_probe.uxb:2:9 LOAD_CONST lexeme=1
    mov rax, 1
    mov qword [rbp-24], rax
    ; .\tests\coordination_20260913\s020_both_probe.uxb:2:14 LOAD_CONST lexeme=3
    mov rax, 3
    mov qword [rbp-32], rax
    ; .\tests\coordination_20260913\s020_both_probe.uxb:2:15 LOAD_CONST
    mov rax, 1
    mov qword [rbp-40], rax
    ; .\tests\coordination_20260913\s020_both_probe.uxb:2:15 STORE_VAR
    mov rax, qword [rbp-24]
    movsxd rax, eax
    mov qword [rel uxb_g_I], rax
    ; .\tests\coordination_20260913\s020_both_probe.uxb:2:15 LOAD_CONST
    mov rax, 0
    mov qword [rbp-48], rax
    ; .\tests\coordination_20260913\s020_both_probe.uxb:2:15 JMP
    jmp .Lmir_block_1
.Lmir_block_1:
    ; .\tests\coordination_20260913\s020_both_probe.uxb:2:15 GT
    ; resolved compare types: I64, I64
    mov rax, qword [rbp-40]
    mov r10, qword [rbp-48]
    cmp rax, r10
    setg al
    movzx rax, al
    neg rax
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-56], rax
    ; .\tests\coordination_20260913\s020_both_probe.uxb:2:15 LE
    ; resolved compare types: I32, I64
    mov rax, qword [rel uxb_g_I]
    mov r10, qword [rbp-32]
    cmp rax, r10
    setle al
    movzx rax, al
    neg rax
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-64], rax
    ; .\tests\coordination_20260913\s020_both_probe.uxb:2:15 GE
    ; resolved compare types: I32, I64
    mov rax, qword [rel uxb_g_I]
    mov r10, qword [rbp-32]
    cmp rax, r10
    setge al
    movzx rax, al
    neg rax
    cmp rax, 0
    setne al
    movzx rax, al
    neg rax
    mov qword [rbp-72], rax
    ; .\tests\coordination_20260913\s020_both_probe.uxb:2:15 NOT
    mov rax, qword [rbp-56]
    not rax
    mov qword [rbp-80], rax
    ; .\tests\coordination_20260913\s020_both_probe.uxb:2:15 AND
    mov rax, qword [rbp-56]
    mov r10, qword [rbp-64]
    and rax, r10
    mov qword [rbp-88], rax
    ; .\tests\coordination_20260913\s020_both_probe.uxb:2:15 AND
    mov rax, qword [rbp-80]
    mov r10, qword [rbp-72]
    and rax, r10
    mov qword [rbp-96], rax
    ; .\tests\coordination_20260913\s020_both_probe.uxb:2:15 OR
    mov rax, qword [rbp-88]
    mov r10, qword [rbp-96]
    or rax, r10
    mov qword [rbp-104], rax
    ; .\tests\coordination_20260913\s020_both_probe.uxb:2:15 JZ
    mov rax, qword [rbp-104]
    cmp rax, 0
    je .Lmir_block_4
    ; .\tests\coordination_20260913\s020_both_probe.uxb:2:15 JMP
    jmp .Lmir_block_2
.Lmir_block_2:
    ; .\tests\coordination_20260913\s020_both_probe.uxb:3:11 CALL lexeme=i
    mov rax, qword [rel uxb_g_I]
    mov rcx, rax
    sub rsp, 32
    call __uxb_rt_print_i64
    add rsp, 32
    ; .\tests\coordination_20260913\s020_both_probe.uxb:3:11 CALL lexeme=i
    sub rsp, 32
    call __uxb_rt_print_newline
    add rsp, 32
    ; .\tests\coordination_20260913\s020_both_probe.uxb:3:11 JMP lexeme=i
    jmp .Lmir_block_3
.Lmir_block_3:
    ; .\tests\coordination_20260913\s020_both_probe.uxb:3:11 ADD lexeme=i
    mov rax, qword [rel uxb_g_I]
    mov r10, qword [rbp-40]
    add rax, r10
    mov qword [rbp-112], rax
    ; .\tests\coordination_20260913\s020_both_probe.uxb:3:11 STORE_VAR lexeme=i
    mov rax, qword [rbp-112]
    movsxd rax, eax
    mov qword [rel uxb_g_I], rax
    ; .\tests\coordination_20260913\s020_both_probe.uxb:3:11 JMP lexeme=i
    jmp .Lmir_block_1
.Lmir_block_4:
    ; .\tests\coordination_20260913\s020_both_probe.uxb:3:11 RET lexeme=i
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
