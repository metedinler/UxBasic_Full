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
  if (result.error) throw result.error;
  if (result.signal) throw new Error('UXB_SHELL_SIGNAL_' + result.signal);
  const {stdout, stderr, status: code} = result;
  if (outPath) writeFileSync(outPath, stdout);
  if (errPath) writeFileSync(errPath, stderr);
  return {stdout, stderr, code};
};
