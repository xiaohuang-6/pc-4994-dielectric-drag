# PC-4994. Charge-dependent friction from normal and phase-sensitive measurements

See proof.md for the mechanical assumptions, forward calculation, finite-data ambiguity and worst-case recovery bounds. This is an analytic contribution on the identifiability alternative. It addresses frozen retained stripes facing a relaxing dielectric and gives no measured friction values. In particular the word *retained* is important. A complete real-time measurement of bound polarization as well as free charge would contain information omitted by the prescribed free maps.

Use Python 3.8 or later with assertions on. The standard-library verify.py constructs an exact five-speed counterexample with rational arithmetic, checks the modal response to a staircase approximation of the traveling drive, and tests the finite-speed bounds on sampled modes. The numerical tests support the derivations. The proofs establish the uniform claims.

## Reproduction and provenance

Run `sh verify.sh` in this directory. The recorded output is in [check_output.txt](check_output.txt). The derivation is in [proof.md](proof.md) and the research summary in [log.md](log.md).

[Timestamped research trajectory](trace/events.jsonl) includes the recoverable research tool calls, their outputs and final verification. Each row is one pair. Timestamps are in UTC. Some earlier batch commands cover several problems. Earlier screening results need not be part of the proof. Event names beginning with C refer to Codex, A to Antigravity. The last row records a fresh run of the packaged check. Failed attempts are retained where logged. The source harness may have truncated output. External works may be represented by their locators. Private conversation, internal reasoning, unrelated operations, local identifiers and access details are excluded or redacted. Historical commands depend on session state and should not be executed.

Original text and data are offered under CC BY 4.0 and original code under Apache-2.0. External sources remain subject to their own terms.
