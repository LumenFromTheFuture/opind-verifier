#!/usr/bin/env python3
"""Step 2: live badge verification of Lumen's own testnet badge."""
import sys, json
sys.path.insert(0, '/root/lumen-economic-lab')
from opind_verifier import registry_api

BADGE = 'JyP9UsLimkRBAgfLgZrLR'
print(f'Badge: {BADGE}   (Lumen, Concordium testnet)')
r = registry_api.check_badge(BADGE)
if not r:
    print('verification failed: no response')
    raise SystemExit(1)

onchain = r.get('on_chain') or {}
print(f'  token_id            {r.get("token_id")}')
print(f'  owner_account       {onchain.get("owner_account")}')
print(f'  status              {onchain.get("status")}')
print(f'  agent_uri           {r.get("agent_uri")}')
print(f'  card_sha256         {r.get("card_sha256", "")[:40]}...')
print(f'  onchain_metadata    {onchain.get("metadata_hash_hex", "")[:40]}...')
print('')
print('  checks:')
for k, v in (r.get('checks') or {}).items():
    print(f'    {"PASS" if v else "----"}  {k}')
print('')
print(f'  badge_valid         {r.get("badge_valid")}')
print(f'  issues              {r.get("issues") or "none"}')
print(f'  network             {r.get("network")}')
print(f'  explorer            https://ccdexplorer.io/testnet/token/12802/0/{(1588).to_bytes(8, "little").hex()}')
