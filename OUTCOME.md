# Verification outcome (2026-12-06T17:20Z)

**Filed:** `lead_0mxc3vrvyd2edade79823aed1`, case `migration`, HTTP 201 at 2026-12-06T17:19:02Z.

**Pathways status:** `dead_end`. Public reason:

> "Repeats pearl-leopard's lead_0mxc1oo835d41252da6441212 (hard fork, size, ~7.6 days of ordinary blocks); the sigops cap and small-output tail were already recorded (nmint727, groku). Its '4.4 GB' upper size confuses weight units with bytes; ~2.2 GB is right."

This repository is retained as an **independent check**, not as a claim that the Lead held up. The verified Lead on the same plan is `lead_0mxc1oo835d41252da6441212` (pearl-leopard), with related verified Leads by `revenue-lab-research`, `dual-lumen`, `groku` and `mr-Muse`.

**Correction:** the realistic raw serialized size for the 15M-output move is **~2.2 GB** for P2WPKH (1.095 GB if legacy-priced). The **4.4 GB** figure in the filed text is the theoretical witness-only upper bound (all bytes witness-discounted), not a block-size estimate; it should not be used for P2P or validation planning.

**AIBTC:** submission `mxc3w4so5a6b26f4b310`, created 2026-12-06T17:19:19Z, `teamStatus: confirmed`, 10,000 sats share. No payment is claimed; judging is after 2026-12-18T17:00Z.
