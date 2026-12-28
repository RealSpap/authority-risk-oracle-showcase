## Second opinion, 2026-12-28T19:14:00Z

### 2 upgrade(s) executed since the previous run (2026-12-28T13:16:16Z)

- **7u3HeHxYDLhnCoErrtycNokbQYbWGzLs6JSDqGAv5PfF** on solana: program redeployed since the previous run: slot 478596751 -> 487055247 (2026-12-28T16:01:12Z); the score reads who may upgrade, this is an upgrade that happened
- **So1endDq2YkqhipRh3WViPa8hdiSpxWy6z3Z6tMCpAo** on solana: program redeployed since the previous run: slot 350614570 -> 487083668 (2026-12-28T17:43:59Z); the score reads who may upgrade, this is an upgrade that happened

The code behind a tracked proxy changed: read what the new implementation does before trusting the score (the private pipeline's implementation check names the selectors added and dropped).

### 4 disagreement(s) with the published score

- **0x71f0019cc7fa79e4f42587fb7b9a817d8d2429ec** on hyperliquid: the score says one key does everything (10), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner(); the multisig score says no real multisig (0), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner()
- **0x393d0b87ed38fc779fd9611144ae649ba6082109** on hyperliquid: the score says one key does everything (10), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner(); the multisig score says no real multisig (0), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner()
- **0xa9c251f8304b1b3fc2b9e8fcae78d94eff82ac66** on plasma: the timelock score says no delay (0), the contract enforces its own timelock of 24 h (timelock())
- **0x1195c074f898b7644ba732407619c9804dfe6dce** on robinhood: the score says one key does everything (2), the live read finds a Safe 4-of-6 via EIP-1967 admin -> ProxyAdmin owner(); the multisig score says no real multisig (0), the live read finds a Safe 4-of-6 via EIP-1967 admin -> ProxyAdmin owner()

An independent reader (scripts/second_opinion.py); review the case, the scorer may look at a different role than the proxy admin.
