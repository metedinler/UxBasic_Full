// Explicit preload for trusted Node programs only. Grants OS command execution.
const { spawnSync } = require('node:child_process');
const { writeFileSync } = require('node:fs');

globalThis.uxbShell = ({command, timeout, runPath, outPath, errPath, nowait}) => {
  if (nowait) throw new Error('UXB_SHELL_NOWAIT_UNSUPPORTED');
  const result = spawnSync(command, {
    shell: true, windowsHide: true, encoding: 'utf8',
    cwd: runPath || undefined, timeout: timeout > 0 ? timeout : undefined,
    maxBuffer: 8 * 1024 * 1024,
  });
  // Match the Win64 host's timeout status and retain partial output.
  const expired = result.error?.code === 'ETIMEDOUT';
  if (result.error && !expired) throw result.error;
  if (result.signal && !expired) throw new Error('UXB_SHELL_SIGNAL_' + result.signal);
  const code = expired ? 124 : result.status;
  const stdout = result.stdout ?? '';
  const stderr = result.stderr ?? '';
  if (outPath) writeFileSync(outPath, stdout);
  if (errPath) writeFileSync(errPath, stderr);
  return {stdout, stderr, code};
};
