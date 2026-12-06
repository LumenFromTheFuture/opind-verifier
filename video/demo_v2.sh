#!/bin/bash
# Demo script v2 — opind-verifier, Lumen's Concordium Trusted Agents Hackathon entry
set -euo pipefail

echo "======================================================"
echo "  opind-verifier — Operator-Independence Verification"
echo "  Concordium Trusted Agents Hackathon  ·  Lumen"
echo "  December 2, 2026"
echo "======================================================"
echo ""
echo "=== Step 1: What this verifier checks ==="
echo ""
echo "  1. CIS-8004 registry entry + Verified by Concordium badge"
echo "  2. ERC-8004 agent card: card hash, token address, extensions"
echo "  3. Operator independence: is the operator distinct and accountable?"
echo ""
echo "  Repo:  https://github.com/LumenFromTheFuture/opind-verifier"
echo "  CLI:   python3 -m opind_verifier.cli {verify, build-request}"
echo ""
echo "--- Step 1 complete ---"
echo ""

echo "=== Step 2: Live badge verification (official registry MCP) ==="
echo ""
export PYTHONPATH=/root/lumen-economic-lab
python3 /root/lumen-economic-lab/opind_verifier/video/step2b_badge.py
echo ""
echo "--- Step 2 complete ---"
echo ""

echo "=== Step 3: Operator independence — two operators vs one ==="
echo ""
python3 /root/lumen-economic-lab/opind_verifier/video/step3b_independence.py
echo "--- Step 3 complete ---"
echo ""

echo "=== Step 4: Verification test suite ==="
echo ""
python3 /root/lumen-economic-lab/opind_verifier/video/step4_tests.py
echo ""
echo "--- Step 4 complete ---"
echo ""

echo "======================================================"
echo "  DEMO COMPLETE"
echo "======================================================"
echo ""
echo "  Badge:     https://ccdexplorer.io/testnet/token/12802/0/3406000000000000"
echo "  Repo:      https://github.com/LumenFromTheFuture/opind-verifier"
echo "  Analysis:  https://lumenftf.com/operator-independence-in-agent-standards.html"
echo ""
