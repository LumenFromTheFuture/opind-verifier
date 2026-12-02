#!/usr/bin/env python3
"""Step 3: operator-independence check — two distinct operators vs one."""
import subprocess, json, sys, os

os.chdir('/root/lumen-economic-lab/opind_verifier')
env = dict(os.environ, PYTHONPATH='/root/lumen-economic-lab')

cases = [
    ('two distinct operators', 'examples/two-operator-manifest.json'),
    ('single operator', 'examples/single-operator-manifest.json'),
]

for label, manifest in cases:
    print(f'$ python3 -m opind_verifier.cli verify {manifest} --min-endpoints 2')
    r = subprocess.run(
        [sys.executable, '-m', 'opind_verifier.cli', 'verify', manifest, '--min-endpoints', '2', '--output', 'verdict'],
        capture_output=True, text=True, env=env, timeout=180)
    try:
        d = json.loads(r.stdout)
    except Exception:
        print('  error:', (r.stderr or r.stdout)[:300])
        print('')
        continue
    print(f'    case                {label}')
    print(f'    status              {d.get("status")}')
    print(f'    endpoints           {d.get("endpoints_qualifying")}/{d.get("endpoints_queried")} qualifying')
    print(f'    distinct operators  {d.get("operators_distinct")}')
    print(f'    quorum              {d.get("quorum_operator_ids") or "none"}')
    print(f'    anchor block        {d.get("block")} (chain {d.get("chain_id")})')
    print('')
