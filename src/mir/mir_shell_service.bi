#ifndef UXB_MIR_SHELL_SERVICE
#define UXB_MIR_SHELL_SERVICE
' Internal selectors. Keep the CALL operand text in the serialized MIR.
Const UXB_MIR_SHELL = 200
Const UXB_MIR_SHELL_NOWAIT = 201
Const UXB_MIR_SHELL_TIMEOUT = 202
Const UXB_MIR_SHELL_RUNPATH = 203
Const UXB_MIR_SHELL_OUTPATH = 204
Const UXB_MIR_SHELL_ERRPATH = 205
Const UXB_MIR_SHELL_OUTVAR = 206
Const UXB_MIR_SHELL_ERRVAR = 207
Const UXB_MIR_SHELL_CODEVAR = 208
' Internal mode for the generated RUN routine only.
Const UXB_MIR_RUN_PID = 209

Private Function UXBMIRShellService(ByRef targetName As String) As Integer
    Select Case targetName
    Case "SHELL": Return UXB_MIR_SHELL
    Case "SHELL_NOWAIT": Return UXB_MIR_SHELL_NOWAIT
    Case "SHELL_TIMEOUT": Return UXB_MIR_SHELL_TIMEOUT
    Case "SHELL_RUNPATH": Return UXB_MIR_SHELL_RUNPATH
    Case "SHELL_OUTPATH": Return UXB_MIR_SHELL_OUTPATH
    Case "SHELL_ERRPATH": Return UXB_MIR_SHELL_ERRPATH
    Case "SHELL_OUTVAR": Return UXB_MIR_SHELL_OUTVAR
    Case "SHELL_ERRVAR": Return UXB_MIR_SHELL_ERRVAR
    Case "SHELL_CODEVAR": Return UXB_MIR_SHELL_CODEVAR
    End Select
    Return 0
End Function
#endif
