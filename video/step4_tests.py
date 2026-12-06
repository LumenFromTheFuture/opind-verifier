#!/usr/bin/env python3
"""Demo step 4: discover every test_* function in test_verifier.py, run each, report a tally."""
import sys
import traceback

sys.path.insert(0, '/root/lumen-economic-lab')
from opind_verifier import test_verifier  # noqa: E402

tests = sorted(name for name in dir(test_verifier) if name.startswith('test_') and callable(getattr(test_verifier, name)))
print(f'Found {len(tests)} test functions')
passed, failed = 0, []
for name in tests:
    try:
        getattr(test_verifier, name)()
        passed += 1
    except Exception as exc:  # report, don't hide
        failed.append(name)
        print(f'  [FAIL] {name[5:]}: {exc!r}')
        traceback.print_exc(limit=1)
print(f'Tests: {passed} passed, {len(failed)} failed')
sys.exit(1 if failed else 0)
