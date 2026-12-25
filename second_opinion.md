## Second opinion, 2026-12-25T01:14:41Z

### 1 upgrade(s) executed since the previous run (2026-12-24T19:13:18Z)

- **0x94bab9693ba2f6358507effcbd372b0660afff9d** on robinhood: implementation changed since the previous run: 0xabc46ea5f2f8528ab48785f445ff06d4eed6ce70 -> 0x7b6283062e3c1e8d2faa65fe2501c8a17ff9f906 (EIP-1967 implementation slot); the score reads who may upgrade, this is an upgrade that happened

The code behind a tracked proxy changed: read what the new implementation does before trusting the score (the private pipeline's implementation check names the selectors added and dropped).

### 4 disagreement(s) with the published score

- **0x71f0019cc7fa79e4f42587fb7b9a817d8d2429ec** on hyperliquid: the score says one key does everything (10), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner(); the multisig score says no real multisig (0), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner()
- **0x393d0b87ed38fc779fd9611144ae649ba6082109** on hyperliquid: the score says one key does everything (10), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner(); the multisig score says no real multisig (0), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner()
- **0xa9c251f8304b1b3fc2b9e8fcae78d94eff82ac66** on plasma: the timelock score says no delay (0), the contract enforces its own timelock of 24 h (timelock())
- **0x1195c074f898b7644ba732407619c9804dfe6dce** on robinhood: the score says one key does everything (2), the live read finds a Safe 4-of-6 via EIP-1967 admin -> ProxyAdmin owner(); the multisig score says no real multisig (0), the live read finds a Safe 4-of-6 via EIP-1967 admin -> ProxyAdmin owner()

An independent reader (scripts/second_opinion.py); review the case, the scorer may look at a different role than the proxy admin.
