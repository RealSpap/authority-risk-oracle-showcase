# Authority risk digest, 2026-12-09 01:23 UTC

## Needs a person, 2026-12-09T01:22:51Z: 23 item(s) (priority 1: 12, priority 2: 10, priority 3: 1); oldest 59.2 d

### Something happened: read before trusting the score (12)
- **Safe AddedOwner** base 0xB60842E9DaBCd1C52e354ac30E82a97661cB7E89 (1.7 d): AddedOwner 0x6799…a17B (midas_default_admin). To do: who is the new signer / what changed; then note it in data/digest_acknowledged.json. (safe_changes.json)
- **Safe RemovedOwner** base 0xB60842E9DaBCd1C52e354ac30E82a97661cB7E89 (1.7 d): RemovedOwner 0xC50B…6880 (midas_default_admin). To do: who is the new signer / what changed; then note it in data/digest_acknowledged.json. (safe_changes.json)
- **Safe RemovedOwner** robinhood 0x9023FBD6A08C666491A2d1648737E400cF42D2Fb (0.5 d): RemovedOwner 0xE3fC…5120 (steakhouse, ethena_steakhouse, steakhouse_turbo). To do: who is the new signer / what changed; then note it in data/digest_acknowledged.json. (safe_changes.json)
- **Safe RemovedOwner** robinhood 0xD062020d07FACF39b5a06C34B07d81c43F615ef4 (0.5 d): RemovedOwner 0xE3fC…5120 (ethena_steakhouse, steakhouse_turbo, grove_steakhouse). To do: who is the new signer / what changed; then note it in data/digest_acknowledged.json. (safe_changes.json)
- **queued operation executable within 48 h** arbitrum 0x67fCE99Dd6d8d659eea2a1ac1b8881c57eb6592B (0.5 d): parameter change: removeConnectors(string[]) via arbitrum timelock 0x4d6c…2346, found by the independent reader (1 tracked contract). To do: read the call before it lands. (pending_ops.json)
- **queued operation executable within 48 h** plasma 0x90A55c584D174FD10F4f3d71B411882C0063746E (0.5 d): parameter change: setGlobalAuth(address,bool) via plasma timelock 0x4d6c…2346, found by the independent reader (1 tracked contract). To do: read the call before it lands. (pending_ops.json)
- **contract paused** plasma 0x6695c0f8706c5ace3bdf8995073179cca47926dc (0.0 d): paused() answers true. To do: find out why: an incident being contained, or the admin holding users' funds; do not rely on an exit until it is running again. (pause_state.json)
- **queued operation executable within 48 h** arbitrum 0x51918Bd79C6E5E460783E229Ec018602dAa5Be16 (0.0 d): parameter change: addFluidVaultProtocol(uint256,address,uint256,int256,uint64) via arbitrum timelock 0x4d6c…2346, found by the independent reader (1 tracked contract). To do: read the call before it lands. (pending_ops.json)
- **queued operation executable within 48 h** arbitrum 0x51918Bd79C6E5E460783E229Ec018602dAa5Be16 (0.0 d): authority change: updateRole(address,uint256) via arbitrum timelock 0x4d6c…2346, found by the independent reader (1 tracked contract). To do: read the call before it lands. (pending_ops.json)
- **queued operation executable within 48 h** arbitrum 0x67fCE99Dd6d8d659eea2a1ac1b8881c57eb6592B (0.0 d): parameter change: updateConnectors(string[],address[]) via arbitrum timelock 0x4d6c…2346, found by the independent reader (1 tracked contract). To do: read the call before it lands. (pending_ops.json)
- **queued operation executable within 48 h** plasma 0x01fEF4d2B513C9F69E34b2f93Ef707FA9Ff60109 (0.0 d): parameter change: updateConnectors(string[],address[]) via plasma timelock 0x4d6c…2346, found by the independent reader (1 tracked contract). To do: read the call before it lands. (pending_ops.json)
- **queued operation executable within 48 h** plasma 0x4b8E388710BCeAdBa1C97C8954587BDFB17A6B2f (0.0 d): authority change: updateRole(address,uint256) via plasma timelock 0x4d6c…2346, found by the independent reader (1 tracked contract). To do: read the call before it lands. (pending_ops.json)

### Decide (10)
- **Safe guard to identify** ethereum-l1 0x2cc440b721d2cafd6d64908d6d8c4acc57f8afc3 (59.2 d): 0x74ab…8d29: contract, owned by 0xa075…c344. To do: say what this guard checks and who can change it. (second_opinion.json guard_detail)
- **second opinion disagrees** plasma 0xa9c251f8304b1b3fc2b9e8fcae78d94eff82ac66 (59.2 d): the timelock score says no delay (0), the contract enforces its own timelock of 24 h (timelock()). To do: review which role the scorer weighs; then either fix the score or write the note in data/second_opinion_acknowledged.json. (second_opinion.json disagreements)
- **timelock queue unread** base 0xf93b7122450a50af3e5a76e1d546e95ac1d0f579 (59.2 d): base timelock 0xf93b…f579, found by the independent reader (1 tracked contract): UNREAD (ContractLogicError: ('execution reverted', 'no data')). To do: find why the queue cannot be read (family getter, RPC range); until then queued operations there are not seen. (pending_ops.json)
- **timelock queue unread** robinhood 0x5ff98717a18833de1a49e11b498866d6fa1c9296 (59.2 d): robinhood timelock 0x5ff9…9296, found by the independent reader (1 tracked contract): UNREAD (ContractLogicError: ('execution reverted', '0x')). To do: find why the queue cannot be read (family getter, RPC range); until then queued operations there are not seen. (pending_ops.json)
- **timelock queue unread** robinhood 0x826aeaeee9233fa8ba199518dd8621a5962b1d02 (59.2 d): robinhood timelock 0x826a…1d02, found by the independent reader (1 tracked contract): UNREAD (ContractLogicError: ('execution reverted', '0x')). To do: find why the queue cannot be read (family getter, RPC range); until then queued operations there are not seen. (pending_ops.json)
- **timelock queue unread** base 0xcc3e7c85bb0ee4f09380e041fee95a0caedd4a02 (52.3 d): base timelock 0xcc3e…4a02, found by the independent reader (1 tracked contract): UNREAD (RetryError: HTTPSConnectionPool(host='base.rpc.sentio.xyz', port=443): Max retries exceeded with url: / (Caused . To do: find why the queue cannot be read (family getter, RPC range); until then queued operations there are not seen. (pending_ops.json)
- **second opinion disagrees** hyperliquid 0x71f0019cc7fa79e4f42587fb7b9a817d8d2429ec (0.5 d): the score says one key does everything (10), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner(); the multisig score says no real multisig (0), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner(). To do: review which role the scorer weighs; then either fix the score or write the note in data/second_opinion_acknowledged.json. (second_opinion.json disagreements)
- **second opinion disagrees** arbitrum 0xff162c694eaa571f685030649814282ea457f169 (0.2 d): the score says one key does everything (10), the live read finds a timelock (1209600s) via EIP-1967 admin -> ProxyAdmin owner(); the timelock score says no delay (0), the live read finds a timelock of 336 h in the admin path via EIP-1967 admin -> ProxyAdmin owner(). To do: review which role the scorer weighs; then either fix the score or write the note in data/second_opinion_acknowledged.json. (second_opinion.json disagreements)
- **second opinion disagrees** hyperliquid 0x393d0b87ed38fc779fd9611144ae649ba6082109 (0.2 d): the score says one key does everything (10), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner(); the multisig score says no real multisig (0), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner(). To do: review which role the scorer weighs; then either fix the score or write the note in data/second_opinion_acknowledged.json. (second_opinion.json disagreements)
- **timelock queue unread** hyperliquid 0xc5ded4f7f53919c714059a17d31371ae847e23d2 (0.0 d): hyperliquid timelock 0xc5de…23d2, found by the independent reader (1 tracked contract): UNREAD (Web3RPCError: {'code': -32005, 'message': 'rate limited'}). To do: find why the queue cannot be read (family getter, RPC range); until then queued operations there are not seen. (pending_ops.json)

### Coverage to extend (1)
- **admin role holder seen** robinhood 0xfd2fd4b046136b540a56c11c75ac679ae7d1db24 (59.2 d): 1 known contract(s) hold DEFAULT_ADMIN_ROLE; the list is not complete. To do: compare with the published admin-key score; holders cannot be listed on this contract. (admin_probe.json)

## Act now: oracles turning stale
- **ACT NOW** Arbitrum (Sepolia): 13 targets, first entry turns stale in 44 h (2026-12-10 21:02 UTC); oldest update 2026-12-01 21:02 UTC
- **ACT NOW** Monad: 9 targets, first entry turns stale in 44 h (2026-12-10 21:17 UTC); oldest update 2026-12-01 21:17 UTC
- Base (Sepolia): 13 targets, first entry turns stale in 140 h (2026-12-14 21:13 UTC); oldest update 2026-12-05 21:13 UTC
- Tempo (Moderato): 15 targets, first entry turns stale in 140 h (2026-12-14 21:36 UTC); oldest update 2026-12-05 21:36 UTC
- Plasma: 9 targets, first entry turns stale in 141 h (2026-12-14 22:09 UTC); oldest update 2026-12-05 22:09 UTC
- Hyperliquid (HyperEVM): 16 targets, first entry turns stale in 142 h (2026-12-14 23:05 UTC); oldest update 2026-12-05 23:05 UTC
- Robinhood Chain: 63 targets, first entry turns stale in 143 h (2026-12-15 00:09 UTC); oldest update 2026-12-06 00:09 UTC
- Solana (Devnet): 26 targets, first entry turns stale in 143 h (2026-12-15 00:21 UTC); oldest update 2026-12-06 00:21 UTC
- Ethereum L1 (Sepolia): 39 targets, first entry turns stale in 188 h (2026-12-16 21:20 UTC); oldest update 2026-12-07 21:20 UTC

## Safe authority changes, last 7 days
- robinhood: RemovedOwner 0xE3fC…5120 on 0xD062020d07FACF39b5a06C34B07d81c43F615ef4 (ethena_steakhouse, steakhouse_turbo, grove_steakhouse), tx a865c2eee98ac1f4ce74a2e36093246a81dcb21c295b3a6c2163e678f23ffe07
- robinhood: RemovedOwner 0xE3fC…5120 on 0x9023FBD6A08C666491A2d1648737E400cF42D2Fb (steakhouse, ethena_steakhouse, steakhouse_turbo), tx d3e6d0dee49ac82d077942d1fb411208931db824dcd7e2cb3106ea7acd0c0527
- not attempted: tempo (public RPC returned no control events); monad (public RPC caps eth_getLogs near 100 blocks); hyperliquid (public RPC rate-limits the query)

## Timelock queue
- **executable or waiting** Arbitrum L2 Core Governor Timelock: 0x0000000000000000000000000000000000000064 sendTxToL1(address,bytes) ready at 2026-12-12 01:09Z (waiting)
- **executable or waiting** arbitrum timelock 0x4d6c…2346, found by the independent reader (1 tracked contract): 0x67fCE99Dd6d8d659eea2a1ac1b8881c57eb6592B removeConnectors(string[]) ready at 2026-12-09 11:53Z (waiting)
- **executable or waiting** arbitrum timelock 0x4d6c…2346, found by the independent reader (1 tracked contract): 0x51918Bd79C6E5E460783E229Ec018602dAa5Be16 addFluidVaultProtocol(uint256,address,uint256,int256,uint64) ready at 2026-12-09 21:17Z (waiting)
- **executable or waiting** arbitrum timelock 0x4d6c…2346, found by the independent reader (1 tracked contract): 0x67fCE99Dd6d8d659eea2a1ac1b8881c57eb6592B updateConnectors(string[],address[]) ready at 2026-12-09 21:18Z (waiting)
- **executable or waiting** arbitrum timelock 0x4d6c…2346, found by the independent reader (1 tracked contract): 0x51918Bd79C6E5E460783E229Ec018602dAa5Be16 updateRole(address,uint256) ready at 2026-12-09 21:18Z (waiting)
- **executable or waiting** arbitrum timelock 0x5f5e…df0f, found by the independent reader (1 tracked contract): 0xd85E038593d7A098614721EaE955EC2022B9B91B updatePnlHandler(address) ready at 2026-12-12 18:04Z (waiting)
- **executable or waiting** plasma timelock 0x4d6c…2346, found by the independent reader (1 tracked contract): 0x90A55c584D174FD10F4f3d71B411882C0063746E setGlobalAuth(address,bool) ready at 2026-12-09 11:52Z (waiting)
- **executable or waiting** plasma timelock 0x4d6c…2346, found by the independent reader (1 tracked contract): 0x01fEF4d2B513C9F69E34b2f93Ef707FA9Ff60109 updateConnectors(string[],address[]) ready at 2026-12-09 21:20Z (waiting)
- **executable or waiting** plasma timelock 0x4d6c…2346, found by the independent reader (1 tracked contract): 0x4b8E388710BCeAdBa1C97C8954587BDFB17A6B2f updateRole(address,uint256) ready at 2026-12-09 21:20Z (waiting)
- cleared, queued 2026-11-26: arbitrum timelock 0x4d6c…2346, found by the independent reader (1 tracked contract) -> 0x51918Bd79C6E5E460783E229Ec018602dAa5Be16 updateRole(address,uint256)
- cleared, queued 2026-12-02: arbitrum timelock 0x4d6c…2346, found by the independent reader (1 tracked contract) -> 0x0B1a513ee24972DAEf112bC777a5610d4325C9e7 updateMaxSupplyShares(uint256)
- cleared, queued 2026-12-03: arbitrum timelock 0x4d6c…2346, found by the independent reader (1 tracked contract) -> 0x52Aa899454998Be5b000Ad077a46Bbe360F4e497 removeImplementation(address)
- cleared, queued 2026-11-26: ethereum-l1 timelock 0x2386…1f4c, found by the independent reader (1 tracked contract) -> 0x2386DC45AdDed673317eF068992F19421B481F4c fulfillBasicOrder_efficient_6GL6yc((address,uint256,uint256,address,address,address,uint256,uint256,uint8,uint256,uint256,bytes32,uint256,bytes32,bytes32,uint256,(uint256,address)[],bytes))
- cleared, queued 2026-12-03: ethereum-l1 timelock 0x2386…1f4c, found by the independent reader (1 tracked contract) -> 0x2386DC45AdDed673317eF068992F19421B481F4c fulfillBasicOrder_efficient_6GL6yc((address,uint256,uint256,address,address,address,uint256,uint256,uint8,uint256,uint256,bytes32,uint256,bytes32,bytes32,uint256,(uint256,address)[],bytes))
- cleared, queued 2026-12-03: plasma timelock 0x4d6c…2346, found by the independent reader (1 tracked contract) -> 0x52Aa899454998Be5b000Ad077a46Bbe360F4e497 removeImplementation(address)

## Code behind tracked targets
- [CHANGED] Robinhood Chain:0x94bab9693ba2f6358507effcbd372b0660afff9d
- [CHANGED] Robinhood Chain:0x83341f891f898cb5e0cacc8a70501bba83d9cecf
- [CHANGED] Robinhood Chain:0x292fc50e4eb66c3f6514b9e402dbc25961824d62
- [CHANGED] Robinhood Chain:0x14b107cf534239c59571b066cb6497a321da897c
- [CHANGED] Ethereum L1 (Sepolia):0xc3d688b66703497daa19211eedff47f25384cdc3
- [CHANGED] Arbitrum (Sepolia):0x9c4ec768c28520b50860ea7a15bd7213a9ff58bf
- [CHANGED] Arbitrum (Sepolia):0x52aa899454998be5b000ad077a46bbe360f4e497
- [CHANGED] Base (Sepolia):0xb125e6687d4313864e53df431d5425969c15eb2f
- [CHANGED] Plasma:0x52aa899454998be5b000ad077a46bbe360f4e497
- 16 target(s) added since that snapshot are not fingerprinted yet (informational)

## Solana Squads v4 multisigs (members, threshold, time lock)
- [CHANGED] 2yMoQqQrtbhq3nQ3wFoQQawWS65qcqUXcwHEYha4rshW (UPGRADE_MS): member added 3jmn…Qcbe (permissions 7); member added Ghsu…Z9Ak (permissions 7); member added HD9L…Kuc8 (permissions 7); member removed 5sFJ…Pwby; member removed 6W6q…VHWz; member removed 7zc8…g6iw
- [CHANGED] 51smH7pBDKJDgmVnVks3gMWaPQFfmQ5s4Fc223yHcjuH (EXPONENT_MS): time lock (s) 14400 -> 36000
- [CHANGED] 5JZFPx6Qkg9PAgYMn9wHWirsiEQBfeJuE667MWeRBLPN (REWARD_SUPER_MS): member added 86mC…iMLg (permissions 6); member added CjEM…LZKY (permissions 7); member added FbcW…vHW7 (permissions 7); member removed 6Li1…ueL9; member removed BWyV…1w9C
- [CHANGED] 5Y93cxqp8rGtjDhxGkehewfhFdxLkrCfPDWookCGeASF (JL_ADMIN_MS, ADMIN_MS): member removed 4Sqa…4Jqp; threshold 5 -> 4
- [CHANGED] 74QKjjvoSrq2cGqFzzQNN8ox3gomYS1mBwcLsbiYaH8j (ADMIN_MS): member added 6vRh…apm9 (permissions 7); member removed 3Cxn…MEMB; member removed FwZd…YJCX
- [CHANGED] 7FCPipJWVbPbdHymVt1gJYwKciakkJz5GahdQySemvHk (UPGRADE_MS): member added 6vRh…apm9 (permissions 7); member removed 3Cxn…MEMB; member removed FwZd…YJCX
- [CHANGED] 7VVPGwvWh37LyhL1tVm6pGUzm3S1u6p17H6ttT9ZEFex (DELEGATE_MS): member added DAk1…KiMf (permissions 7)
- [CHANGED] 7qipzLR9j1JcvdxE1XJEFgvoyFmgBpgw5hMdHBMPcJtM (DRIFT_MS): member removed 3mpT…qAfS
- [CHANGED] 8EujzwPFNhZ5m4Kpa2XtrumNgwCbhgWwny9YWLCKA5at (ADMIN_MS): member added 9B8q…ZuhX (permissions 7); member added 9qK8…rTH2 (permissions 7); member added Ghsu…Z9Ak (permissions 7); member removed 5sFJ…Pwby; member removed 6W6q…VHWz; member removed 7zc8…g6iw
- [CHANGED] 8Sr4rQJL2aQT3EL97mbrk1T9VMw4pCS2mxMPp2QBzHQq (LULO_MS): member added 9uyE…Jiuy (permissions 7); member added ENbm…tNmU (permissions 7); member added Ggin…bCjh (permissions 7); member added GqRN…1qYz (permissions 7); member added HKzQ…Yhz5 (permissions 7); member removed 2dMW…AYPT; member removed 2fqV…uiBD; member removed 5c9e…A2A4; member removed 6r76…So9G; member removed 9RDE…g8RZ; member removed At3T…MWTh; member removed BQZ9…JUpk; member removed DvJu…KPZk
- [CHANGED] AEb1u8FK8EuXLcPtprCy8s4NkqBNoP5mfbuEEop2dJGf (SOLSTICE_MS): member added 5kVC…SK1G (permissions 7); member added GG2k…Ub8E (permissions 7)
- [CHANGED] BQsDWkL417U4tVE2sDnPks469pKdm6YzFgKH77doiEjF (UPGRADE_MS): member added 6M7B…99HV (permissions 2); member added CjEM…LZKY (permissions 5); member removed 2NfC…7gXb; member removed 9FtD…ZMn4
- [CHANGED] HvYoRSJdVcj6WRWV57yLu2Vmwh1ccqJRdkCwhNsSfRu4 (ADMIN_MS): time lock (s) 0 -> 21600
- [CHANGED] J3mJ3wz6xkVUk3T8qHnuAYNxsRH3ixHsryYNZAU2vG8P (JL_UPGRADE_MS, UPGRADE_MS): member added 5tjC…LKzv (permissions 7); member removed 8BR8…rz9H

## Signer accounts (plain EOA, EIP-7702 delegation, contract)
- [CHANGED] base:0x8769…5838: eoa -> contract
- [CHANGED] monad:0xb41f…55ef: eoa -> EIP-7702 delegated to 0x63c0…e32b
- [INFO] arbitrum:0x985f…f235: new signer that is a contract
- [INFO] ethereum-l1:0x985f…f235: new signer that is a contract
- [INFO] monad:0x4597…83f7: new signer that is a contract
- [INFO] monad:0x62f1…897c: new signer that is a contract
- [INFO] plasma:0x296d…f926: new signer that is a contract
- [INFO] plasma:0xac0c…95c4: new signer that is a contract
- [GONE] arbitrum:0x0d23…c0e9: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] arbitrum:0x49c9…2da3: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] arbitrum:0x4c30…099f: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] arbitrum:0x936c…9ef3: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] arbitrum:0xa1bb…2b53: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] arbitrum:0xbd4d…f1f7: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] arbitrum:0xd794…b398: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] arbitrum:0xeaa5…12ea: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] arbitrum:0xebed…fe29: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] base:0x0d23…c0e9: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] base:0x4c30…099f: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] base:0x936c…9ef3: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] base:0xa1bb…2b53: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] base:0xbd4d…f1f7: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] base:0xc50b…6880: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] base:0xebed…fe29: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] ethereum-l1:0x0d23…c0e9: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] ethereum-l1:0x2ed1…f27b: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] ethereum-l1:0x4c30…099f: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] ethereum-l1:0x936c…9ef3: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] ethereum-l1:0xa1bb…2b53: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] ethereum-l1:0xbd4d…f1f7: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] ethereum-l1:0xebed…fe29: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] monad:0x0d23…c0e9: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] monad:0x0d61…9c5b: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] monad:0x387c…5344: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] monad:0x4236…ef60: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] monad:0x48f4…b51e: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] monad:0x4c30…099f: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] monad:0x6901…fc9a: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] monad:0x6dfb…e58e: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] monad:0x8ae8…422b: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] monad:0x91ef…90de: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] monad:0x936c…9ef3: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] monad:0xbd4d…f1f7: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] monad:0xcc77…959f: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] monad:0xd2b8…38e8: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] monad:0xd8ba…ca77: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] monad:0xe3fc…5120: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] monad:0xebed…fe29: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] monad:0xf83d…81d6: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] monad:0xfc61…1279: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] plasma:0x0d23…c0e9: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] plasma:0x4236…ef60: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] plasma:0x48f4…b51e: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] plasma:0x4c30…099f: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] plasma:0x6901…fc9a: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] plasma:0x6dfb…e58e: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] plasma:0x91ef…90de: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] plasma:0x936c…9ef3: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] plasma:0xbd4d…f1f7: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] plasma:0xebed…fe29: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] robinhood:0x0a26…1b1c: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] robinhood:0x0cb7…cc47: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] robinhood:0x2ec6…331a: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] robinhood:0x34d4…4faa: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] robinhood:0x5bc6…8c5c: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] robinhood:0x6dca…1e85: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] robinhood:0x73e9…0e1e: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] robinhood:0xe3fc…5120: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update
- [GONE] robinhood:0xe67d…12d7: no longer a root signer of any tracked group (a signer removed, or a Safe whose owners could no longer be resolved): review, then --update

## Configurations behind constant scores (Ramses CL V2, Longbow vaults, Spark executor: the scorer reads them, the score does not follow them)
- [CHANGED] ramses-clv2: 3 read(s)
- team_multisig_owner_count: expected 1, read 2 (scorer docstring (same sentence))

## Not read (no conclusion drawn for these)
- Safe changes, base: UNREAD (call budget exhausted)
- Timelock queue, base timelock 0xcc3e…4a02, found by the independent reader (1 tracked contract): UNREAD (RetryError: HTTPSConnectionPool(host='base.rpc.sentio.xyz', port=443): Max retries exceeded with url: / (Caused by ResponseError('to)
- Timelock queue, base timelock 0xf93b…f579, found by the independent reader (1 tracked contract): UNREAD (ContractLogicError: ('execution reverted', 'no data'))
- Timelock queue, hyperliquid timelock 0xc5de…23d2, found by the independent reader (1 tracked contract): UNREAD (Web3RPCError: {'code': -32005, 'message': 'rate limited'})
- Timelock queue, robinhood timelock 0x5ff9…9296, found by the independent reader (1 tracked contract): UNREAD (ContractLogicError: ('execution reverted', '0x'))
- Timelock queue, robinhood timelock 0x826a…1d02, found by the independent reader (1 tracked contract): UNREAD (ContractLogicError: ('execution reverted', '0x'))

Posture drift (published score vs live scorer) is not part of this digest; the dashboard's verify-all recomputes every score live.

**17 item(s) above; 6 source(s) not read.** Safe events are not covered for: tempo, monad, hyperliquid.
