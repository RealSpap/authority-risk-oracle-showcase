## Second opinion, 2026-12-08T13:08:13Z

### 5 admin change(s) since the previous run (2026-12-08T07:08:20Z)

- **0xbeef010f9cb27031ad51e3333f9af9c6b1228183** on base: admin read changed since the previous run: safe 0x0a0e…f8dd 5-of-10 [contract timelock 604800s] [signers: 10 eoa] -> safe 0x0a0e559bc3b0950a7e448f0d4894db195b9cf8dd 5-of-9 [contract timelock 604800s] (via owner()); signer composition changed since the previous run: 10 eoa -> 9 eoa (this holder governs 5 tracked contract(s) in all, about $13M behind them)
- **0xbeef2d50b428675a1921bc6bbf4bfb9d8cf1461a** on base: admin read changed since the previous run: safe 0x0a0e…f8dd 5-of-10 [contract timelock 1209600s] [signers: 10 eoa] -> safe 0x0a0e559bc3b0950a7e448f0d4894db195b9cf8dd 5-of-9 [contract timelock 1209600s] (via owner()); signer composition changed since the previous run: 10 eoa -> 9 eoa (this holder governs 5 tracked contract(s) in all, about $13M behind them)
- **0xbeef047a543e45807105e51a8bbefcc5950fcfba** on ethereum-l1: admin read changed since the previous run: safe 0x0a0e…f8dd 5-of-10 [contract timelock 604800s] [signers: 10 eoa] -> safe 0x0a0e559bc3b0950a7e448f0d4894db195b9cf8dd 5-of-9 [contract timelock 604800s] (via owner()); signer composition changed since the previous run: 10 eoa -> 9 eoa (this holder governs 5 tracked contract(s) in all, about $13M behind them)
- **0xbeef01735c132ada46aa9aa4c54623caa92a64cb** on ethereum-l1: admin read changed since the previous run: safe 0x0a0e…f8dd 5-of-10 [contract timelock 604800s] [signers: 10 eoa] -> safe 0x0a0e559bc3b0950a7e448f0d4894db195b9cf8dd 5-of-9 [contract timelock 604800s] (via owner()); signer composition changed since the previous run: 10 eoa -> 9 eoa (this holder governs 5 tracked contract(s) in all, about $13M behind them)
- **0x32841a8511d5c2c5b253f45668780b99139e476d** on monad: admin read changed since the previous run: safe 0x0a0e…f8dd 5-of-10 [contract timelock 1209600s] [signers: 10 eoa] -> safe 0x0a0e559bc3b0950a7e448f0d4894db195b9cf8dd 5-of-9 [contract timelock 1209600s] (via owner()); signer composition changed since the previous run: 10 eoa -> 9 eoa (this holder governs 5 tracked contract(s) in all, about $13M behind them)

The live admin of a tracked contract moved between two watch runs: the published score may be out of date before the next push. Read the case now.

### 3 disagreement(s) with the published score

- **0x71f0019cc7fa79e4f42587fb7b9a817d8d2429ec** on hyperliquid: the score says one key does everything (10), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner(); the multisig score says no real multisig (0), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner()
- **0x393d0b87ed38fc779fd9611144ae649ba6082109** on hyperliquid: the score says one key does everything (10), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner(); the multisig score says no real multisig (0), the live read finds a Safe 4-of-8 via EIP-1967 admin -> ProxyAdmin owner()
- **0xa9c251f8304b1b3fc2b9e8fcae78d94eff82ac66** on plasma: the timelock score says no delay (0), the contract enforces its own timelock of 24 h (timelock())

An independent reader (scripts/second_opinion.py); review the case, the scorer may look at a different role than the proxy admin.
