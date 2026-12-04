# E-2026-12-04: the footer of sixteen pages called the tracked targets a testnet monitoring

Date of this entry: 2026-12-04. Status: corrected in the footer of the sixteen pages below; the earlier text stays in the history of git.

## What I said

The line under sixteen pages of the site, contact.html, dates.html, errors.html, follow.html, index.fallback.html, index.html, method.html, notes/polygon-v4-vault-oct-9.html, registry.html, research.html, research/index.html, shell.html, statements.html, tools/admin-key-checker.html, tools/check-your-safe.html and tools/onchain-postmortems-checker.html, said: "203 targets in the testnet monitoring (177 EVM contracts, 26 Solana)".

## What is true

Read at 20:42Z on 4 December 2026 in the nine files `scores/*.json` of the branch `watch-data` of this repository: 203 targets, 202 on mainnets and 1 on a testnet. The target on a testnet is on Tempo Moderato (chain ID 42431). What lives on testnets and on the Solana devnet is the nine oracles that publish the scores, not the targets they score.

- 168 targets sit on a chain with an EVM chain ID (167 on mainnets, 1 on a testnet), 26 on Solana mainnet-beta and 9 on HyperCore, the layer of Hyperliquid that is not an EVM chain.
- The 177 of the footer is 203 minus the 26 Solana targets: it counted the 9 HyperCore targets as EVM contracts.

The footer now says: "203 targets tracked: 202 on mainnet and 1 on testnet (168 on EVM chains, 26 on Solana, 9 on the HyperCore layer of Hyperliquid)".

## Cause

The line took the total of the targets, called all of them a testnet monitoring because the oracles are on testnets, and subtracted the Solana targets to name the rest EVM contracts. The error is mine.

## Replay

`for u in https://raw.githubusercontent.com/RealSpap/authority-risk-oracle-showcase/watch-data/scores/robinhood-chain.json https://raw.githubusercontent.com/RealSpap/authority-risk-oracle-showcase/watch-data/scores/ethereum-l1-sepolia.json https://raw.githubusercontent.com/RealSpap/authority-risk-oracle-showcase/watch-data/scores/solana-devnet.json https://raw.githubusercontent.com/RealSpap/authority-risk-oracle-showcase/watch-data/scores/arbitrum-sepolia.json https://raw.githubusercontent.com/RealSpap/authority-risk-oracle-showcase/watch-data/scores/base-sepolia.json https://raw.githubusercontent.com/RealSpap/authority-risk-oracle-showcase/watch-data/scores/hyperliquid-hyperevm.json https://raw.githubusercontent.com/RealSpap/authority-risk-oracle-showcase/watch-data/scores/monad.json https://raw.githubusercontent.com/RealSpap/authority-risk-oracle-showcase/watch-data/scores/plasma.json https://raw.githubusercontent.com/RealSpap/authority-risk-oracle-showcase/watch-data/scores/tempo-moderato.json; do curl -s $u | python3 -c 'import sys,json;[print(t["target_network"]) for t in json.load(sys.stdin)["targets"]]'; done | sort | uniq -c`
It prints, at 20:42Z on 4 December 2026: 14 Arbitrum One mainnet; 13 Base mainnet; 45 Ethereum mainnet; 6 HyperEVM mainnet; 9 Hyperliquid mainnet (HyperCore); 9 Monad mainnet; 9 Plasma mainnet; 57 Robinhood Chain mainnet; 26 Solana mainnet-beta; 1 Tempo Moderato (testnet); 14 Tempo mainnet.

## What this entry does not claim

- Anything about the nine blockchains named in the same line, which this entry leaves as written.
- That the counts stay the same: the Watch adds or retires targets, and the files above hold the current ones.
