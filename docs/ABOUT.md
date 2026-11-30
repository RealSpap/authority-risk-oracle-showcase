# More about this repository

Moved here from the README so that its first screen stays short.

## Two ways in

| If you decide | If you build |
|---|---|
| Open the [dashboard](https://realspap.github.io/oracle/): 202 contracts on 9 oracles (8 EVM testnets and Solana devnet), each record names its network | Read a score: `getScore(address)` and `isStale(address)`, see [src/ExampleConsumer.sol](../src/ExampleConsumer.sol) |
| Read one contract's label (the Uniswap v3 factory on Robinhood Chain mainnet, chain ID 4663; [page](https://realspap.github.io/oracle/p/robinhood-0x1f7d7550b1b028f7571e69a784071f0205fd2efa.html)): who can move it, how many keys, how long everyone else has to react | Gate on a label: [integrations](../integrations); the open format is [Authority Facts v0.1](AUTHORITY-FACTS-SPEC.md) |
| Follow a protocol: one Atom feed per protocol | Put it in CI with [action.yml](../action.yml), or use the local MCP server in [packages](../packages) |

## Everything else

[Reference](REFERENCE.md) · [Methodology](../METHODOLOGY.md) · [What a score says and does not say](WHAT-THE-SCORE-SAYS.md) · [Limits](LIMITS.md) · [How it compares](LANDSCAPE.md) · [Data contract](../watch/API.md) · [History of this repository](HISTORY.md)

## Help

Propose a target, dispute a score, report a reading error: use the issue forms, see [CONTRIBUTING](../CONTRIBUTING.md). Security reports: [SECURITY](../SECURITY.md). Cite with [CITATION.cff](../CITATION.cff).

## Licences

| What | Licence | File |
|---|---|---|
| Code: `scripts/`, `chains/`, `src/`, tests and workflows | MIT | [LICENSE-CODE](../LICENSE-CODE) |
| The MCP package (`packages/authority-risk-mcp`) | MIT, with its own license file | [packages/authority-risk-mcp/LICENSE](../packages/authority-risk-mcp/LICENSE) |
| The Watch files (`watch/`, the `watch-data` branch) | CC BY 4.0 | [LICENSE](../LICENSE) |
| The share pages and their JSON twins (`/oracle/p/`) | CC BY 4.0 | [LICENSE](../LICENSE) |
| Notes, METHODOLOGY and the other texts | CC BY 4.0 | [LICENSE](../LICENSE) |
| Datasets (`data/`, the score history) | CC BY 4.0 | [LICENSE](../LICENSE) |
| The specification text in `docs/` | CC0, as the document itself says | the document |

Attribution for data and text: "Authority Risk Oracle, realspap.github.io/oracle" with a link. Earlier copies were released under the MIT licence.

## History of this repository

The history of this repository was rewritten on 30 September 2026, and every commit up to 6 October 2026 is a snapshot or carries a round time, so the dates of these commits prove nothing. [docs/HISTORY.md](HISTORY.md) says what can still be checked.
