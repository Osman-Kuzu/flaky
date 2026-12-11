import subprocess, sys

def main():
    if len(sys.argv) < 3:
        print("usage: python flaky.py <N> <command...>", file=sys.stderr)
        return 2
    n = int(sys.argv[1])
    cmd = sys.argv[2:]
    passed = 0
    failed = 0
    first = None
    for _ in range(n):
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode == 0:
            passed += 1
        else:
            failed += 1
            if first is None:
                text = (r.stdout + r.stderr).strip().splitlines()
                first = text[0] if text else f"exit {r.returncode}"
    print(f"pass: {passed}")
    print(f"fail: {failed}")
    if first:
        print(f"first: {first}")
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
