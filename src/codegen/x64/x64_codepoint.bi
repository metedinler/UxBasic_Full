#include once "../../common/uxb_len_mode.bi"
' Shared AST/MIR Win64 string routines. Read only up to the terminating byte.
#macro UXBEmitCpLength(emitLine, context, scanLabel, doneLabel, countMode)
    emitLine context, "    xor eax, eax"
    emitLine context, "    test rcx, rcx"
    emitLine context, "    jz " & doneLabel
    emitLine context, scanLabel & ":"
    emitLine context, "    movzx edx, byte [rcx]"
    emitLine context, "    test edx, edx"
    emitLine context, "    jz " & doneLabel
    emitLine context, "    inc rcx"
    If countMode = UXB_LEN_ASCII Then
        emitLine context, "    cmp edx, 128"
        emitLine context, "    jae " & doneLabel & "_invalid"
    ElseIf countMode = UXB_LEN_UTF16 Then
        ' Four-byte UTF-8 sequences represent two UTF-16 code units.
        emitLine context, "    cmp edx, 240"
        emitLine context, "    sbb r8d, r8d"
        emitLine context, "    lea eax, [rax + r8 + 1]"
    End If
    emitLine context, "    and edx, 192"
    emitLine context, "    cmp edx, 128"
    emitLine context, "    je " & scanLabel
    emitLine context, "    inc eax"
    emitLine context, "    jmp " & scanLabel
    If countMode = UXB_LEN_ASCII Then
        emitLine context, doneLabel & "_invalid:"
        emitLine context, "    and rsp, -16"
        emitLine context, "    sub rsp, 32"
        emitLine context, "    lea rcx, [rel " & doneLabel & "_message]"
        emitLine context, "    call printf"
        emitLine context, "    mov ecx, 1"
        emitLine context, "    call exit"
        emitLine context, doneLabel & "_message: db '" & "UXB_LEN_ASCII: LEN invalid selector or text encoding: ASCII" & "', 10, 0"
    End If
    emitLine context, doneLabel & ":"
#endmacro

#macro UXBEmitCpWidth(emitLine, context, scanLabel, readLabel, doneLabel)
    emitLine context, "    mov eax, 1"
    emitLine context, "    test rcx, rcx"
    emitLine context, "    jz " & doneLabel
    emitLine context, "    test rdx, rdx"
    emitLine context, "    js " & doneLabel
    emitLine context, scanLabel & ":"
    emitLine context, "    movzx r8d, byte [rcx]"
    emitLine context, "    test r8d, r8d"
    emitLine context, "    jz " & doneLabel
    emitLine context, "    test rdx, rdx"
    emitLine context, "    jz " & readLabel
    emitLine context, "    dec rdx"
    emitLine context, "    inc rcx"
    emitLine context, "    jmp " & scanLabel
    emitLine context, readLabel & ":"
    emitLine context, "    cmp r8d, 192"
    emitLine context, "    jb " & doneLabel
    emitLine context, "    inc eax"
    emitLine context, "    cmp r8d, 224"
    emitLine context, "    jb " & doneLabel
    emitLine context, "    inc eax"
    emitLine context, "    cmp r8d, 240"
    emitLine context, "    jb " & doneLabel
    emitLine context, "    inc eax"
    emitLine context, doneLabel & ":"
#endmacro
