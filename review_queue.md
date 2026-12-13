## Needs a person, 2026-12-13T07:41:13Z: 9 item(s) (priority 1: 3, priority 2: 4, priority 3: 2); oldest 63.4 d

### Overdue: 2 priority-1 item(s) waiting for more than 2 day(s), back in the alarm
- **Safe RemovedOwner** robinhood 0x9023FBD6A08C666491A2d1648737E400cF42D2Fb (4.8 d): RemovedOwner 0xE3fC…5120 (steakhouse, ethena_steakhouse, steakhouse_turbo)
- **Safe RemovedOwner** robinhood 0xD062020d07FACF39b5a06C34B07d81c43F615ef4 (4.8 d): RemovedOwner 0xE3fC…5120 (ethena_steakhouse, steakhouse_turbo, grove_steakhouse)

### Something happened: read before trusting the score (3)
- **Safe RemovedOwner** robinhood 0x9023FBD6A08C666491A2d1648737E400cF42D2Fb (4.8 d): RemovedOwner 0xE3fC…5120 (steakhouse, ethena_steakhouse, steakhouse_turbo). To do: who is the new signer / what changed; then note it in data/digest_acknowledged.json. (safe_changes.json)
- **Safe RemovedOwner** robinhood 0xD062020d07FACF39b5a06C34B07d81c43F615ef4 (4.8 d): RemovedOwner 0xE3fC…5120 (ethena_steakhouse, steakhouse_turbo, grove_steakhouse). To do: who is the new signer / what changed; then note it in data/digest_acknowledged.json. (safe_changes.json)
- **queued operation executable** ethereum 0x1a44076050125825900e736c501f859c50fE728c (0.5 d): parameter change: setConfig(address,address,(uint32,uint32,bytes)[]) via Ethena Timelock. To do: read the call before it lands. (pending_ops.json)

### Decide (4)
- **Safe guard to identify** ethereum-l1 0x2cc440b721d2cafd6d64908d6d8c4acc57f8afc3 (63.4 d): 0x74abe7805541c28f31953b3cda9711dc96278d29: contract, owned by 0xa07591b02fbd07d03df21ed9a574f058bf45c344. To do: say what this guard checks and who can change it. (second_opinion.json guard_detail)
- **second opinion disagrees** plasma 0xa9c251f8304b1b3fc2b9e8fcae78d94eff82ac66 (63.4 d): the timelock score says no delay (0), the contract enforces its own timelock of 24 h (timelock()). To do: review which role the scorer weighs; then either fix the score or write the note in data/second_opinion_acknowledged.json. (second_opinion.json disagreements)
- **second opinion disagrees** arbitrum 0xff162c694eaa571f685030649814282ea457f169 (4.5 d): the score says one key does everything (10), the live read finds a timelock (1209600s) via EIP-1967 admin -> ProxyAdmin owner(); the timelock score says no delay (0), the live read finds a timelock of 336 h in the admin path via EIP-1967 admin -> ProxyAdmin owner(). To do: review which role the scorer weighs; then either fix the score or write the note in data/second_opinion_acknowledged.json. (second_opinion.json disagreements)
- **second opinion disagrees** hyperliquid 0x71f0019cc7fa79e4f42587fb7b9a817d8d2429ec (3.8 d): the score says one key does everything (10), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner(); the multisig score says no real multisig (0), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner(). To do: review which role the scorer weighs; then either fix the score or write the note in data/second_opinion_acknowledged.json. (second_opinion.json disagreements)

### Coverage to extend (2)
- **admin role holder seen** robinhood 0xfd2fd4b046136b540a56c11c75ac679ae7d1db24 (63.4 d): 1 known contract(s) hold DEFAULT_ADMIN_ROLE; the list is not complete. To do: compare with the published admin-key score; holders cannot be listed on this contract. (admin_probe.json)
- **admin role holder seen** hyperliquid 0x393d0b87ed38fc779fd9611144ae649ba6082109 (0.0 d): 1 known contract(s) hold DEFAULT_ADMIN_ROLE; the list is not complete. To do: compare with the published admin-key score; holders cannot be listed on this contract. (admin_probe.json)
