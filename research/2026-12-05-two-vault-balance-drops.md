# Two vaults whose own balance fell by 70% or more: the numbers and the two transactions

Written by RealSpap. Every reading below was made at 17:11Z on 5 December 2026 (the Watch file and the chain), on two public nodes per network. The two nodes returned the same values for each transaction and for each balance at a block named below; the balances at the latest block are those of the first node. This page states what was read. It does not say who is behind either contract, why the money moved, or whether anything is wrong.

## What the Watch recorded

The Watch checks, at each run, whether the own balance of a contract (the `totalAssets()` of a vault, in units of its token) fell by 30% to 70%, or by 70% or more, since its previous run, with at least 1 million dollars gone. It recorded two alerts of the 70% rule, one on Base and one on Tempo. The source is the file `alerts.json` of the `watch-data` branch of this repository (read at 17:11Z on 5 December 2026: 329,600 bytes, md5 `69aa7566e25e4b0dcde92d1182d63479`, run of 13:00:48 UTC, evaluated at 13:15:35 UTC on 5 December 2026).

At that evaluation the three alerts below are in the `history` list of that file and none of them is in its `active` list: the Watch no longer shows them as active. The alert of the 30% to 70% rule on Base was still active at the evaluation of 07:15:30 UTC (its fall of -39%); a page of the site built before the later evaluation can still show it: this is a difference of date, not a contradiction.

## Contract A, Base mainnet (chainId 8453)

- Address: `0x7bfa7c4f149e7415b73bdedfe609237e29cbf34a` on Base mainnet (chainId 8453), 19,730 bytes of code.
- Token of its balance: USDC, `0x833589fcd6edb6e08f4c7c32d4f71b54bda02913` on Base mainnet (chainId 8453).
- Alert of the 70% rule, first seen at 01:14:36 UTC on 5 December 2026: from 93,299,509.785472 to 5,422,694.302517 USDC, -94.19% (exact: -94.1879%), since 19:05:08 UTC on 4 December 2026.
- Alert of the 30% to 70% rule, first seen at 07:15:30 UTC on 5 December 2026: from 5,422,694.302517 to 3,298,492.771458 USDC, -39.17% (exact: -39.1724%), since 01:05:18 UTC on 5 December 2026.
- Largest transaction in the drop: `0xf1688453e19a42f7d0c1838f65bd4570a1aecb8717acb34acf01120dc747b23d` on Base mainnet (chainId 8453), successful, in block 66,183,573 (time of the block: 23:31:30 UTC on 4 December 2026).
- Sent by `0x062ce42cae04c51d04e77e3d64cc8953a2296ffe` to `0x8a25a24ede9482c4fc0738f99611be58f1c839ab`, both on Base mainnet (chainId 8453).
- Moved out of the contract in that transaction: 60,838,352.889127 USDC, received by `0x2917956eff0b5eaf030abdb4ef4296df775009ca` on Base mainnet (chainId 8453). This is the largest single step of the fall between the two runs of the Watch: 60,838,352.889127 of the 87,876,815.482955 USDC that the alert counts (69.2%). The rest of the fall comes from other deposits and withdrawals made between 19:05 UTC on 4 December 2026 and 01:05 UTC on 5 December 2026: the balance of the contract rose and fell several times in that time, and this page does not itemize them.
- `totalAssets()` one block before the transaction: 64,137,112.257806 USDC; at its block: 3,298,759.368679 USDC. The difference, 60,838,352.889127 USDC, is the amount moved.
- `totalAssets()` at block 66,501,640 (read at 17:11Z on 5 December 2026): 3,291,685.911524 USDC. The USDC balance of the receiving account at that block: 0 USDC.

## Contract B, Tempo mainnet (chainId 4217)

- Address: `0x9a044ae05e5e6290dcf56afd69548565e957a626` on Tempo mainnet (chainId 4217), 21,808 bytes of code.
- Token of its balance: pathUSD, `0x20c0000000000000000000000000000000000000` on Tempo mainnet (chainId 4217).
- Alert of the 70% rule, first seen at 01:14:36 UTC on 5 December 2026: from 22,434,664.603985 to 276,285.806144 pathUSD, -98.77% (exact: -98.7685%), since 19:05:08 UTC on 4 December 2026.
- Transaction behind the drop: `0xf1122ad758892c3ac8356dfc3b0c3881fce97cb00da5d6f900adeb19fc71a27f` on Tempo mainnet (chainId 4217), successful, in block 52,252,285 (time of the block: 20:55:13 UTC on 4 December 2026).
- Sent by `0x04072f9bc94e1bcc4106aeccf0ce17b91097ab6e` to `0x755b40dc87a1f445301d71e5313fc0f2f3781d14`, both on Tempo mainnet (chainId 4217).
- Moved out of the contract in that transaction: 22,158,352.973617 pathUSD, received by `0xdae4be6257cf3e4538fbee8471ed90adb8974004` on Tempo mainnet (chainId 4217). This one transfer is 22,158,352.973617 of the 22,158,378.797841 pathUSD that the alert counts between the two runs (99.9999%).
- `totalAssets()` one block before: 22,434,664.60668 pathUSD; at that block: 276,311.633063 pathUSD. The difference, 22,158,352.973617 pathUSD, is the amount moved.
- `totalAssets()` at block 52,387,950 (read at 17:11Z on 5 December 2026): 276,285.830138 pathUSD. The pathUSD balance of the receiving account at that block: 0 pathUSD.

On Tempo, one token transfer out of the contract is almost the whole fall the Watch counted between its two runs. On Base, one transfer is the largest step of the fall, and the other deposits and withdrawals of the same contract account for the rest. In both cases the Watch's percentage is a fall of the own balance of the contract between two of its runs, and the transfer is what the chain shows for the largest part of it.

## Replay it

Each command asks one public node of the network named at its end. Replace the node with another one of the same network to compare. The result of `eth_call` is in hexadecimal: divide its decimal value by 1,000,000 to read the token.

The receipt of the transaction on Base (status, block, logs):

```
curl -s https://mainnet.base.org -H 'content-type: application/json' -d '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionReceipt","params":["0xf1688453e19a42f7d0c1838f65bd4570a1aecb8717acb34acf01120dc747b23d"]}'  # Base mainnet, chainId 8453
```

`totalAssets()` of contract A one block before the transaction, then at its block:

```
curl -s https://mainnet.base.org -H 'content-type: application/json' -d '{"jsonrpc":"2.0","id":1,"method":"eth_call","params":[{"to":"0x7bfa7c4f149e7415b73bdedfe609237e29cbf34a","data":"0x01e1d114"},"0x3f1e194"]}'  # Base mainnet, chainId 8453
```

```
curl -s https://mainnet.base.org -H 'content-type: application/json' -d '{"jsonrpc":"2.0","id":1,"method":"eth_call","params":[{"to":"0x7bfa7c4f149e7415b73bdedfe609237e29cbf34a","data":"0x01e1d114"},"0x3f1e195"]}'  # Base mainnet, chainId 8453
```

The same for contract B on Tempo: the receipt, then `totalAssets()` one block before and at the block:

```
curl -s https://rpc.tempo.xyz -H 'content-type: application/json' -d '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionReceipt","params":["0xf1122ad758892c3ac8356dfc3b0c3881fce97cb00da5d6f900adeb19fc71a27f"]}'  # Tempo mainnet, chainId 4217
```

```
curl -s https://rpc.tempo.xyz -H 'content-type: application/json' -d '{"jsonrpc":"2.0","id":1,"method":"eth_call","params":[{"to":"0x9a044ae05e5e6290dcf56afd69548565e957a626","data":"0x01e1d114"},"0x31d4e7c"]}'  # Tempo mainnet, chainId 4217
```

```
curl -s https://rpc.tempo.xyz -H 'content-type: application/json' -d '{"jsonrpc":"2.0","id":1,"method":"eth_call","params":[{"to":"0x9a044ae05e5e6290dcf56afd69548565e957a626","data":"0x01e1d114"},"0x31d4e7d"]}'  # Tempo mainnet, chainId 4217
```

The alerts of the Watch for these two contracts, from the public file (the filter keeps the contracts whose address starts with 0x7bfa7c4f, on Base mainnet (chainId 8453), or 0x9a044ae0, on Tempo mainnet (chainId 4217)):

```
curl -s https://raw.githubusercontent.com/RealSpap/authority-risk-oracle-showcase/watch-data/alerts.json | python3 -c "import sys,json; d=json.load(sys.stdin); [print(a['severity'],a['chain'],a['first_seen'],a['balance']) for a in d['history'] if 'balance' in a and a['target'][:10] in ('0x7bfa7c4f','0x9a044ae0')]"
```

The name each contract gives itself is the result of `name()` (selector `0x06fdde03`) in an `eth_call` to its address, in the same way.

## What this page does not say

It does not say where the withdrawn amounts went afterwards, who controls the accounts that sent or received them, or why they moved: reading those is impossible because the chain records what an account sent, not who holds its key or why. A withdrawal by a large depositor is the reading of one transaction. This page makes no claim of loss, and it is not an audit, not investment advice.
