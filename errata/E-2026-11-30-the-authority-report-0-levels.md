# E-2026-11-30: number 0 of The Authority Report said that Authority Levels are not published yet

Date of this entry: 2026-11-30. Status: corrected in number 1 of The Authority Report. This entry does not change number 0: its sentence stays on its page.

## What I said

- The Authority Report, number 0 (https://realspap.github.io/oracle/notes/the-authority-report-0/), part 2, Levels: "Authority Levels are not published yet, so there is no promotion to report this week."

## What is true

Read at 17:10Z on 30 November 2026. The page https://realspap.github.io/oracle/levels/ presents Authority Levels, version 0.4 of 14 November 2026, as a draft request for comments. The commit that added it is dated 12:42:19 UTC on 15 November 2026, and it comes before the first commit of number 0, dated 20:04:33 UTC on 15 November 2026, in the same history of the site. So when number 0 said that the levels are not published yet, a draft was already on the site. The sentence should have said that the levels are a draft request for comments.

## Cause

The draft was already in the history of the site when number 0 was written, and the sentence did not say so. The error is mine.

## Replay

`curl -s https://realspap.github.io/oracle/notes/the-authority-report-0/ | grep -c "Authority Levels are not published yet"` prints 1: the sentence is still on the page of number 0. `curl -s https://realspap.github.io/oracle/levels/ | grep -c "Version 0.4, 14 November 2026"` prints 1: the draft is online. `git clone -q --filter=blob:none --no-checkout https://github.com/RealSpap/realspap.github.io rs-levels && git -C rs-levels log --diff-filter=A --format="%H %cd" --date=unix -- oracle/levels/index.html` prints ea3e8454bedd7094cf6ef4de8055c8ff11f1698e 1794746539: the commit that added the page, with its date as Unix time in seconds. `git -C rs-levels log --diff-filter=A --format="%H %cd" --date=unix -- oracle/notes/the-authority-report-0/index.html` prints e0a82a6575fb7f00c2470e087b1c77db14e40e33 1794773073: the first commit of number 0, with its date as Unix time in seconds. `git -C rs-levels merge-base --is-ancestor ea3e8454be e0a82a6575 && echo yes` prints yes: the first comes before the second.

## What this entry does not claim

- That the levels are final: the page says that nothing there is final.
- That number 0 was changed to fix this: it was not, the sentence is still on its page.
