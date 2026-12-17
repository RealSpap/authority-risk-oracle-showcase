## Second opinion, 2026-12-17T13:12:37Z

### 1 upgrade(s) executed since the previous run (2026-12-17T01:10:39Z)

- **0xc5f0f7b66764f6ec8c8dff7ba683102295e16409** on ethereum-l1: implementation changed since the previous run: 0xa6b2c3d2910246fb0adb02e5f6b39e29026e6d50 -> 0x7378124a4977a16ecd0fba4631ad0feb7a1926b9 (EIP-1967 implementation slot); the score reads who may upgrade, this is an upgrade that happened

The code behind a tracked proxy changed: read what the new implementation does before trusting the score (the private pipeline's implementation check names the selectors added and dropped).

### 2 admin change(s) since the previous run (2026-12-17T01:10:39Z)

- **0x1195c074f898b7644ba732407619c9804dfe6dce** on robinhood: admin read changed since the previous run: eoa 0x6ac5…25ff -> safe 0x9eb081e49e45924d781e96fb5cb4b6f0c601fd57 4-of-6 +1 module(s) (via EIP-1967 admin -> ProxyAdmin owner())
- **0xd540f47f214dc7d6d244e62a6ae7e06b586ef44a** on robinhood: admin read changed since the previous run: eoa 0x39c6…9d75 -> safe 0xf8067d8ca90b8510ce8ade1eec24b7260eafa5f7 2-of-5 (via owner())

The live admin of a tracked contract moved between two watch runs: the published score may be out of date before the next push. Read the case now.

### 4 disagreement(s) with the published score

- **0x71f0019cc7fa79e4f42587fb7b9a817d8d2429ec** on hyperliquid: the score says one key does everything (10), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner(); the multisig score says no real multisig (0), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner()
- **0x393d0b87ed38fc779fd9611144ae649ba6082109** on hyperliquid: the score says one key does everything (10), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner(); the multisig score says no real multisig (0), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner()
- **0xa9c251f8304b1b3fc2b9e8fcae78d94eff82ac66** on plasma: the timelock score says no delay (0), the contract enforces its own timelock of 24 h (timelock())
- **0x1195c074f898b7644ba732407619c9804dfe6dce** on robinhood: the score says one key does everything (2), the live read finds a Safe 4-of-6 via EIP-1967 admin -> ProxyAdmin owner(); the multisig score says no real multisig (0), the live read finds a Safe 4-of-6 via EIP-1967 admin -> ProxyAdmin owner()

An independent reader (scripts/second_opinion.py); review the case, the scorer may look at a different role than the proxy admin.
