# flaky

A test that fails on some runs and passes on others. flaky runs one command N times and prints the counts.

```
python flaky.py 3 python -c "import sys; sys.exit(1)"
```

```
pass: 0
fail: 3
first: exit 1
```

Exit code is 1 when any run fails. It prints the first line of the first failure. It does not retry a passing command.

```
python test_flaky.py
```

Standard library only.

What is not built yet is in [ROADMAP.md](ROADMAP.md): A seed or a saved transcript of every run.
