"""Process failures must never satisfy compiler diagnostic expectations."""


def output_text(value):
    # TimeoutExpired can carry bytes even when subprocess.run uses text=True.
    return value.decode('utf-8', errors='replace') if isinstance(value, bytes) else value or ''


def process_failure(rc):
    if rc == 124:
        return 'FAIL_TIMEOUT'
    if rc in (125, 126, 127):
        return 'FAIL_RUNNER'
    if rc < 0 or 129 <= rc <= 192 or rc >= 0x80000000:
        return 'FAIL_PROCESS'
    return None
