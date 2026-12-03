# A passed DAO proposal handed three ProxyAdmins to its submitter (2026-12-02)

On Base, a DAO proposal presented as an AI and automation initiative passed 12.8M to 8.2M. Its description never mentions ownership or upgrades. Its three executable calls, public in the submission transaction twelve days before they ran, handed the owner rights of three ProxyAdmin contracts to the account that had submitted it. Eighty-six seconds after the execution, the same account replaced the timelock's code with a contract that has no timelock function, and two later transactions moved the timelock's assets to that account. This note reads what the chain shows, on two nodes, as of 2026-12-03. I have not read intent or identity; reading them is impossible because the chain records what an account sent, not who holds its key or why.

As of 2026-12-03, read at 15:47Z on two nodes (the checks below); the balances of the timelock were read at block 65,613,211, as of 2026-12-03, read at 15:50Z; the account's transfers were read by a second reader on two nodes, as of 2026-12-03, read at 15:35Z. Base mainnet, chain ID 8453.

## What the chain shows

1. **The description says nothing about the calls.** The proposal text is 5,625 bytes; it contains 0 occurrences of "owner", "transfer", "ownership", "proxy", "admin" or "upgrade". The three calls are `transferOwnership(0xbfb2...bc18)` on three ProxyAdmin contracts on Base (chain ID 8453), value 0, decoded from the submission transaction.
2. **Who held what.** Each ProxyAdmin is the EIP-1967 admin of one proxy: the governance token, the timelock and the governor. Before block 64,508,707 the owner of each ProxyAdmin is the timelock. From that block it is the submitter's account, a plain account with no code.
3. **The timelock was replaced 86 seconds later.** The new implementation is 1,719 bytes with five functions: `multicall`, `renounceOwnership`, `owner`, `initialize` and `transferOwnership`. None of them is a timelock function. It has one outgoing call, inside `multicall`, restricted to the owner; the target, the value and the data come from the calldata with no allowlist. The minimum delay of the timelock, 172,800 seconds (two days) before, reverts from block 64,509,141. Read from the deployed code; there is no verified source for it on Sourcify (read at 15:50Z on 3 December 2026).
4. **The timelock was emptied.** Two transactions from the account to the timelock, read from their receipts: WETH, USDC, an NFT position and 6.43 ETH in the first, then 26,607,937 units of the governance token and a second token in the second. At block 65,613,211 (2026-12-03 15:50:17 UTC) the timelock, the token contract and the governor hold 0 ETH and 0 governance tokens on both nodes.
5. **The account then sent assets on, to contracts.** A second reader read the account's outgoing transfers on two nodes in two windows (read at 15:35Z on 3 December 2026). Blocks 64,508,707 to 64,513,987: 2,697.40 USDC (block 64,510,085), 0.497088 WETH (block 64,511,240) and 29,729,855.34 governance tokens (block 64,512,645). Blocks 64,513,988 to 65,608,802: 2,457,593.60 position share tokens sent to the zero address (block 64,514,566), 0.300148 WETH (block 64,515,929), 984.83 USDC (block 64,710,629) and 110.72 USDC (block 64,712,535). Totals: 0.797236 WETH, 3,792.95 USDC to two addresses, 29.73 million governance tokens to one address, and the position share token destroyed. The four receiving addresses all hold code (1,543 to 16,165 bytes; the code of one of them was read on one node only); The entry ends at these four addresses. At block 65,608,802 the account holds 50.18 million governance tokens, 112.10 USDC, 0.659 ETH and the NFT position. Its native ETH went from 3.56 to 9.99 at block 64,509,749 (the 6.43 ETH from the timelock) and stands at 0.66 at block 65,608,802; The entry ends at block 65,608,802.
6. **The account still owns the three ProxyAdmins** today (read at 15:47Z on 3 December 2026), so it still holds the upgrade rights of the token and governor proxies.

## Timeline (UTC, Base)

| When | Block | What the chain shows |
|---|---|---|
| 2026-11-19, 02:22:35 UTC | 59,322,897 | The proposal is submitted. Its three calls are in the transaction data. |
| 2026-11-23, 02:22:35 UTC | | The vote opens. |
| 2026-11-29, 02:22:35 UTC | | The vote closes: 12,793,316.04 for, 8,246,711.80 against, 0 abstain. |
| 2026-12-01, 02:27:06 UTC | | Earliest execution. |
| 2026-12-01, 02:28:37 UTC | 64,508,707 | The account executes the proposal: ownership of the three ProxyAdmins goes from the timelock to the account. |
| 2026-12-01, 02:30:03 UTC | 64,509,141 | The timelock's implementation goes from 8,878 bytes to 1,719 bytes. |
| 2026-12-01, 02:32:05 UTC | 64,509,749 | First move of assets from the timelock to the account. |
| 2026-12-01, 02:46:13 UTC | 64,513,987 | Second move of assets from the timelock to the account. |

The two moves are read from two transaction receipts by one reader; the token and ETH balances are confirmed independently on two nodes.

## What the chain also says about reading the proposal

The three calls were readable in the public submission transaction from 2026-11-19, twelve days before they ran, and the timelock's two-day delay left two days between the end of the vote and the earliest execution. A reader of authority reads, for the executable calls of a proposal, the target, what that target controls (here: the admin of three proxies), the function and the recipient. The description does not say it: one votes on the calldata.

## What this does not say

- The identity of the account, who controls it, or why it did what it did.
- Who controls the four contracts that received the assets, and where the native ETH went.
- A dollar value. A public tracker lists about $19K for this incident.
- Whether other proxies are administered by these three ProxyAdmins, and whether voters read the calldata.
- Press articles of December 1 and 2 are secondary sources and are not used as proof here. One says "about two minutes" between the transfer and the upgrade; the chain gives 86 seconds.
