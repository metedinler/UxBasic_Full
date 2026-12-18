// Launch the test in a private console supplied by the runner, with two key events.
#include <windows.h>
#include <process.h>

int main(int argc, char **argv) {
    if (argc < 2) return 2;
    HANDLE input = CreateFileA("CONIN$", GENERIC_READ | GENERIC_WRITE,
                               FILE_SHARE_READ | FILE_SHARE_WRITE, NULL,
                               OPEN_EXISTING, 0, NULL);
    if (input == INVALID_HANDLE_VALUE) return 3;
    INPUT_RECORD records[2] = {0};
    for (int i = 0; i < 2; ++i) {
        records[i].EventType = KEY_EVENT;
        KEY_EVENT_RECORD *key = &records[i].Event.KeyEvent;
        key->bKeyDown = TRUE;
        key->wRepeatCount = 1;
        key->wVirtualKeyCode = 'A' + i;
        key->wVirtualScanCode = i ? 48 : 30;
        key->uChar.UnicodeChar = 'A' + i;
    }
    DWORD written;
    if (!WriteConsoleInputW(input, records, 2, &written) || written != 2) return 4;
    CloseHandle(input);
    return (int)_spawnv(_P_WAIT, argv[1], (const char *const *)(argv + 1));
}
