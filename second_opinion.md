## Second opinion, 2026-12-08T18:28:15Z

### 1 admin change(s) since the previous run (2026-12-08T13:08:13Z)

- **0x6a8cbed756804b16e05e741edabd5cb544ae21bf** on ethereum-l1: admin read changed since the previous run: contract 0xeda0108d5bb8cde2ba4a59e22f3ed5d211c77187 -> contract 0xeda010c47aef0574fe98d02b0de3648f81daf149 (via admin())

The live admin of a tracked contract moved between two watch runs: the published score may be out of date before the next push. Read the case now.

### 2 disagreement(s) with the published score

- **0x71f0019cc7fa79e4f42587fb7b9a817d8d2429ec** on hyperliquid: the score says one key does everything (10), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner(); the multisig score says no real multisig (0), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner()
- **0xa9c251f8304b1b3fc2b9e8fcae78d94eff82ac66** on plasma: the timelock score says no delay (0), the contract enforces its own timelock of 24 h (timelock())

An independent reader (scripts/second_opinion.py); review the case, the scorer may look at a different role than the proxy admin.
