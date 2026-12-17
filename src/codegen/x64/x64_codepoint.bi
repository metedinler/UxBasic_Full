' Shared AST/MIR Win64 string routines. Read only up to the terminating byte.
#macro UXBEmitCpLength(emitLine, context, scanLabel, doneLabel)
    emitLine context, "    xor eax, eax"
    emitLine context, "    test rcx, rcx"
    emitLine context, "    jz " & doneLabel
    emitLine context, scanLabel & ":"
    emitLine context, "    movzx edx, byte [rcx]"
    emitLine context, "    test edx, edx"
    emitLine context, "    jz " & doneLabel
    emitLine context, "    inc rcx"
    emitLine context, "    and edx, 192"
    emitLine context, "    cmp edx, 128"
    emitLine context, "    je " & scanLabel
    emitLine context, "    inc eax"
    emitLine context, "    jmp " & scanLabel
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
