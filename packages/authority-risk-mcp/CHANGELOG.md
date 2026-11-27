# Changelog

## 0.1.1

- Fixes a path check in manifest handling: a manifest accepted by the client could write a .json file outside the data folder. Upgrade from 0.1.0 recommended.
- `getScore` and `checkProtocol` now answer `not_read` for a score file that is older than 48 hours, has no read date or is dated in the future, or for a score that is not a whole number from 0 to 100 or a `stale` flag that is not true or false; any tool answers `not_read` for a contract listed twice with different values.
- New status `retired`: a contract marked retired in `tvl_scope.json` is answered as retired, with no score, and is not listed.
- The `cast call` line is given only when its parts are plain addresses, a block number and an https RPC.
- New fields: `retired_not_listed` and `contracts_listed_twice` in `listTargets`, `duplicate_rows` in `getScore` and `whoControls`; `checkProtocol` can answer `retired` when every contract of a protocol is retired.
- The age of a snapshot is now read from the signed `readAt` of the score files, not from the `run_utc` field that sits next to the signed manifest.
- A file in the local data folder that the tools would read and that the signed manifest does not cover is refused instead of being read.
- A file in the current directory can no longer shadow one of the bundled modules.
- Documentation without brand names, a contact address, and the three version numbers aligned.

## 0.1.0

- Initial release: four tools that read the signed files of the Watch.
