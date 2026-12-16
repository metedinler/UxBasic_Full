' Only the terminator emitted by PRINT. Never rewrite bytes in user strings.
#ifdef __FB_WIN32__
#define UXB_PRINT_NEWLINE (Chr(13) & Chr(10))
#else
#define UXB_PRINT_NEWLINE Chr(10)
#endif
