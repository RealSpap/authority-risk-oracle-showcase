## Second opinion, 2026-12-10T19:09:02Z

### 1 upgrade(s) executed since the previous run (2026-12-10T13:08:02Z)

- **JUP6LkbZbjS1jKKwapdHNy74zcZ3tLUZoi5QNyVTaV4** on solana: program redeployed since the previous run: slot 475802870 -> 479821452 (2026-12-10T13:46:36Z); the score reads who may upgrade, this is an upgrade that happened

The code behind a tracked proxy changed: read what the new implementation does before trusting the score (the private pipeline's implementation check names the selectors added and dropped).

### 1 admin change(s) since the previous run (2026-12-10T13:08:02Z)

- **2LecshUwdy9xi7meFgHtFJQNSKk4KdTrcpvaB56dP2NQ** on solana: admin read changed since the previous run: squads GwH3Hiv5mACLX3ufTw1pFsrhSPon5tdw252DBs4Rx4PV 5-of-13 (9 voters), time lock 86400s -> squads GwH3Hiv5mACLX3ufTw1pFsrhSPon5tdw252DBs4Rx4PV 5-of-12 (9 voters), time lock 86400s (via account owned by program whirLbMi… -> program -> ProgramData CtXfPz… -> upgrade authority (a program-derived address, off the curve: a Squads vault or a protocol PDA, no key can sign for it directly) -> Squads v4 vault 0 of multisig BQsDWkL417U4tVE2sDnPks469pKdm6YzFgKH77doiEjF)

The live admin of a tracked contract moved between two watch runs: the published score may be out of date before the next push. Read the case now.

### 4 disagreement(s) with the published score

- **0xff162c694eaa571f685030649814282ea457f169** on arbitrum: the score says one key does everything (10), the live read finds a timelock (1209600s) via EIP-1967 admin -> ProxyAdmin owner(); the timelock score says no delay (0), the live read finds a timelock of 336 h in the admin path via EIP-1967 admin -> ProxyAdmin owner()
- **0x71f0019cc7fa79e4f42587fb7b9a817d8d2429ec** on hyperliquid: the score says one key does everything (10), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner(); the multisig score says no real multisig (0), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner()
- **0x393d0b87ed38fc779fd9611144ae649ba6082109** on hyperliquid: the score says one key does everything (10), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner(); the multisig score says no real multisig (0), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner()
- **0xa9c251f8304b1b3fc2b9e8fcae78d94eff82ac66** on plasma: the timelock score says no delay (0), the contract enforces its own timelock of 24 h (timelock())

An independent reader (scripts/second_opinion.py); review the case, the scorer may look at a different role than the proxy admin.
