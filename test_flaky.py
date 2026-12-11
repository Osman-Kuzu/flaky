import subprocess, sys, unittest
from pathlib import Path

class T(unittest.TestCase):
    def test_counts(self):
        code = "import sys\nsys.exit(1)\n"
        r = subprocess.run([sys.executable, "flaky.py", "3", sys.executable, "-c", code], capture_output=True, text=True, cwd=Path(__file__).parent)
        self.assertEqual(r.returncode, 1)
        self.assertIn("pass: 0", r.stdout)
        self.assertIn("fail: 3", r.stdout)

if __name__ == "__main__":
    unittest.main()
