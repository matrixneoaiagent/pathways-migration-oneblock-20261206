#!/usr/bin/env python3
"""Reproducible arithmetic for "Testing Muneeb Ali's one-block PQ migration".

All inputs are stated constants. No external data is fetched. Run:
    python3 calc.py
"""

from decimal import Decimal, ROUND_HALF_UP

# ---- inputs ---------------------------------------------------------------
N_OUTPUTS = 15_000_000          # exposed outputs to move (task's checked figure)
VB_PER_OUTPUT = 73              # blended old-key spend, vB per moved output
WU_PER_VB = 4
MAX_BLOCK_WEIGHT = 4_000_000    # WU
MAX_BLOCK_SERIALIZED = 4_000_000  # bytes
MAX_SIGOPS = 80_000             # sigops per block
BLOCKS_PER_DAY = 144
BATCH_INPUTS = 100
TX_OVERHEAD_VB = 11
OUTPUT_VB = 43
SUBSIDY_BTC = 3.125
P2P_MAX_BYTES = 4_000_000       # MAX_PROTOCOL_MESSAGE_LENGTH
MEMPOOL_MB = 300                # default max mempool size

# ---- core arithmetic ------------------------------------------------------
total_vb = N_OUTPUTS * VB_PER_OUTPUT
total_wu = total_vb * WU_PER_VB
vb_per_block = MAX_BLOCK_WEIGHT // WU_PER_VB
blocks = total_vb / vb_per_block
days = blocks / BLOCKS_PER_DAY

per_tx_vb = BATCH_INPUTS * VB_PER_OUTPUT + OUTPUT_VB + TX_OVERHEAD_VB
txs = N_OUTPUTS / BATCH_INPUTS
txs_per_block = vb_per_block / per_tx_vb
txs_packed = int(vb_per_block // per_tx_vb)
blocks_packed = -(-int(txs) // txs_packed)
days_packed = blocks_packed / BLOCKS_PER_DAY

sigops_multiple = N_OUTPUTS / MAX_SIGOPS
raw_legacy_gb = total_vb / 1e9
raw_p2wpkh_gb = N_OUTPUTS * 148.5 / 1e9
raw_witness_gb = total_vb * WU_PER_VB / 1e9

def download_s(mbps):
    return (raw_legacy_gb * 1e9) / (mbps / 8) / 1e6

def download_s_max(mbps):
    return (raw_witness_gb * 1e9) / (mbps / 8) / 1e6

fee_1 = total_vb * 1 / 1e8
fee_01 = total_vb * 0.1 / 1e8

unbatched_vb = N_OUTPUTS * 109
unbatched_blocks = unbatched_vb / vb_per_block
unbatched_days = unbatched_blocks / BLOCKS_PER_DAY

all_utxo = 162_983_766
all_vb = all_utxo * 68
all_blocks = all_vb / vb_per_block
all_days_100 = all_blocks / BLOCKS_PER_DAY
all_days_10 = all_days_100 / 0.10

# coverage gap: 15M is 9.2% of the 162,983,766-output set
utxo_total = 162_983_766
coverage_pct = N_OUTPUTS / utxo_total * 100
remaining = utxo_total - N_OUTPUTS
remaining_blocks_68 = remaining * 68 / vb_per_block
remaining_days_100_68 = remaining_blocks_68 / BLOCKS_PER_DAY
remaining_days_10_68 = remaining_days_100_68 / 0.10
remaining_days_10_73 = (remaining * 73 / vb_per_block) / BLOCKS_PER_DAY / 0.10

rows = [
    ("total vB", f"{total_vb:,.0f}"),
    ("total WU", f"{total_wu:,.0f}"),
    ("vB per full block", f"{vb_per_block:,.0f}"),
    ("full blocks", f"{blocks:,.1f}"),
    ("days at 100%", f"{days:.2f}"),
    ("days at 50%", f"{days/0.5:.2f}"),
    ("days at 25%", f"{days/0.25:.2f}"),
    ("days at 10%", f"{days/0.10:.2f}"),
    ("vB per 100-input tx", f"{per_tx_vb:,.0f}"),
    ("number of txs", f"{txs:,.0f}"),
    ("txs per full block", f"{txs_per_block:.2f} continuous; {txs_packed} packed"),
    ("integer packing blocks", f"{blocks_packed:,}"),
    ("integer packing days", f"{days_packed:.2f}"),
    ("sigops vs 80k cap", f"{sigops_multiple:.1f}x"),
    ("raw size, legacy", f"{raw_legacy_gb:.3f} GB"),
    ("raw size, P2WPKH", f"{raw_p2wpkh_gb:.3f} GB"),
    ("raw size, witness-max", f"{raw_witness_gb:.3f} GB"),
    ("download 100 Mbit/s", f"{download_s(100):.1f} s .. {download_s_max(100):.1f} s"),
    ("download 1 Gbit/s", f"{download_s(1000):.1f} s .. {download_s_max(1000):.1f} s"),
    ("download 10 Mbit/s", f"{download_s(10):.1f} s .. {download_s_max(10):.1f} s"),
    ("fee at 1 sat/vB", f"{fee_1:.3f} BTC"),
    ("fee at 0.1 sat/vB", f"{fee_01:.3f} BTC"),
    ("fee 1 sat / subsidy", f"{fee_1/SUBSIDY_BTC:.3f}x"),
    ("unbatched 109 vB blocks", f"{unbatched_blocks:,.0f}"),
    ("unbatched 109 vB days 100%", f"{unbatched_days:.2f}"),
    ("unbatched 109 vB days 10%", f"{unbatched_days/0.10:.2f}"),
    ("all 162.98M @68 vB blocks", f"{all_blocks:,.0f}"),
    ("all 162.98M @68 vB days 100%", f"{all_days_100:.2f}"),
    ("all 162.98M @68 vB days 10%", f"{all_days_10:.1f}"),
    ("15M / 162,983,766", f"{coverage_pct:.1f}%"),
    ("remaining outputs", f"{remaining:,.0f}"),
    ("remaining @68 vB days 100%", f"{remaining_days_100_68:.2f}"),
    ("remaining @68 vB days 10%", f"{remaining_days_10_68:.1f}"),
    ("remaining @73 vB days 10%", f"{remaining_days_10_73:.1f}"),
    ("mempool package vs 300 MB", f"{raw_legacy_gb*1000/MEMPOOL_MB:.2f}x"),
    ("P2P message limit", f"{P2P_MAX_BYTES:,} bytes"),
    ("block vs P2P limit", f"{raw_legacy_gb*1e9/P2P_MAX_BYTES:,.0f}x .. {raw_witness_gb*1e9/P2P_MAX_BYTES:,.0f}x"),
]

for k, v in rows:
    print(f"{k:32s} {v}")

# sanity assertions for the headline claims
assert round(blocks) == 1095
assert abs(days - 7.604166666666667) < 1e-9
assert round(sigops_multiple, 1) == 187.5
assert abs(fee_1 - 10.95) < 1e-12
assert abs(fee_01 - 1.095) < 1e-12
print("\nOK: all headline numbers reproduce.")
