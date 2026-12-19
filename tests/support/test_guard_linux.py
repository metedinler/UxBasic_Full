import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import guard_linux as guard


@unittest.skipUnless(sys.platform == 'linux', 'Linux subreaper')
class GuardTests(unittest.TestCase):
    def invoke(self, script, *options):
        return subprocess.run([sys.executable, '-B', guard.__file__, *options, '--',
                               sys.executable, '-c', script],
                              capture_output=True, text=True, timeout=6)

    def test_reserves(self):
        info = {'pids.current': 10, 'pids.max': 100, 'memory.current': 1,
                'memory.max': 100, 'disk.total': 50*guard.GIB, 'disk': 20*guard.GIB,
                'tmpfs.total': 10*guard.GIB, 'tmpfs': 8*guard.GIB}
        self.assertIsNone(guard.limit(info, 90))
        for key, value, expected in [('disk', 4*guard.GIB, 'disk'), ('tmpfs', guard.GIB, 'tmpfs'),
                                     ('memory.current', 85, 'memory'), ('pids.current', 80, 'pids')]:
            self.assertEqual(guard.limit({**info, key: value}, 90), expected)

    def test_refusal(self):
        result = self.invoke('print("unexpected")', '--max-tasks', '1')
        self.assertEqual(result.returncode, 75)
        self.assertFalse(result.stdout)

    def test_exit_and_reap(self):
        result = self.invoke('import os; os._exit(0 if os.fork()==0 else 7)')
        self.assertEqual(result.returncode, 7)
        self.assertEqual(json.loads(result.stderr)['adopted'], 1)

    def test_detached_descendant(self):
        with tempfile.TemporaryDirectory() as tmp:
            pid = Path(tmp) / 'pid'
            result = self.invoke(f'''
import os, time
if not os.fork():
    os.setsid()
    with open({str(pid)!r}, 'w') as f:
        f.write(str(os.getpid()))
time.sleep(20)
''', '--timeout', '0.6')
            self.assertEqual(result.returncode, 75)
            self.assertEqual(json.loads(result.stderr)['stop'], 'timeout')
            self.assertFalse((Path('/proc') / pid.read_text()).exists())


if __name__ == '__main__':
    unittest.main()
