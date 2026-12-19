// Explicit preload for trusted Node programs only. Grants OS command execution.
const { spawn, spawnSync } = require('node:child_process');
const { writeFileSync } = require('node:fs');

// Split Windows-style double quoted arguments without invoking a command shell.
function programArgs(text) {
  const args = [];
  let i = 0;
  while (i < text.length) {
    while (/[ \t]/.test(text[i])) i++;
    if (i === text.length) break;
    let word = '', quoted = false;
    while (i < text.length && (quoted || !/[ \t]/.test(text[i]))) {
      let start = i;
      while (text[i] === '\\') i++;
      const slashes = i - start;
      if (text[i] === '"') {
        word += '\\'.repeat(Math.floor(slashes / 2));
        if (slashes % 2) word += '"';
        else quoted = !quoted;
        i++;
      } else {
        word += '\\'.repeat(slashes);
        if (i < text.length && (quoted || !/[ \t]/.test(text[i]))) word += text[i++];
      }
    }
    args.push(word);
  }
  return args;
}

globalThis.uxbShell = ({command, timeout, runPath, outPath, errPath, nowait, launch}) => {
  if (launch) {
    const [program, ...args] = programArgs(command);
    if (!program) throw new Error('RUN requires a program');
    const child = spawn(program, args, {stdio: 'ignore', windowsHide: true, shell: false});
    if (!child.pid) {
      // Node also reports a failed spawn on the next event loop iteration.
      child.once('error', () => {});
      throw new Error('RUN launch failed');
    }
    child.unref();
    return {stdout: '', stderr: '', code: child.pid};
  }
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
