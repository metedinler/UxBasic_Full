bits 64
default rel

section .data
uxb_g_I: dq 0

section .text
global main
main:
    push rbp
    mov rbp, rsp
    push rbx
    ; uxb register discipline: rax=result r10=rhs r11=temp rcx/rdx/r8/r9=call args rbx=saved
    sub rsp, 88
.Lmir_block_0:
    ; .\tests\coordination_20260913\s025_infinite_loop.uxb:1:1 LOAD_CONST lexeme=DIM
    mov rax, 0
    movsxd rax, eax
    mov qword [rbp-16], rax
    ; .\tests\coordination_20260913\s025_infinite_loop.uxb:1:1 STORE_VAR lexeme=DIM
    mov rax, qword [rbp-16]
    movsxd rax, eax
    mov qword [rel uxb_g_I], rax
    ; .\tests\coordination_20260913\s025_infinite_loop.uxb:2:5 LOAD_CONST lexeme=0
    mov rax, 0
    mov qword [rbp-24], rax
    ; .\tests\coordination_20260913\s025_infinite_loop.uxb:2:5 STORE_VAR lexeme=0
    mov rax, qword [rbp-24]
    movsxd rax, eax
    mov qword [rel uxb_g_I], rax
    ; .\tests\coordination_20260913\s025_infinite_loop.uxb:3:1 JMP lexeme=DO
    jmp .Lmir_block_1
.Lmir_block_1:
    ; .\tests\coordination_20260913\s025_infinite_loop.uxb:3:1 JMP lexeme=DO
    jmp .Lmir_block_2
.Lmir_block_2:
    ; .\tests\coordination_20260913\s025_infinite_loop.uxb:4:13 LOAD_CONST lexeme=1
    mov rax, 1
    mov qword [rbp-32], rax
    ; .\tests\coordination_20260913\s025_infinite_loop.uxb:4:13 ADD lexeme=1
    mov rax, qword [rel uxb_g_I]
    mov r10, qword [rbp-32]
    add rax, r10
    movsxd rax, eax
    mov qword [rbp-40], rax
    ; .\tests\coordination_20260913\s025_infinite_loop.uxb:4:11 STORE_VAR lexeme=+
    mov rax, qword [rbp-40]
    movsxd rax, eax
    mov qword [rel uxb_g_I], rax
    ; .\tests\coordination_20260913\s025_infinite_loop.uxb:4:11 JMP lexeme=+
    jmp .Lmir_block_3
.Lmir_block_3:
    ; .\tests\coordination_20260913\s025_infinite_loop.uxb:4:11 JMP lexeme=+
    jmp .Lmir_block_1
.Lmir_block_4:
    ; .\tests\coordination_20260913\s025_infinite_loop.uxb:4:11 RET lexeme=+
    xor rax, rax
    jmp .Lmir_epilogue_MAIN_0
.Lmir_epilogue_MAIN_0:
    add rsp, 88
    pop rbx
    pop rbp
    ret
.Lmir_divzero_MAIN_0:
    mov rax, 2
    jmp .Lmir_epilogue_MAIN_0
