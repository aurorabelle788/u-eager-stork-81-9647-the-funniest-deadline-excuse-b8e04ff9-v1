# The Funniest Deadline Excuse

[![Competition](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![Rank](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/aurorabelle788/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9-v1/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![Reward](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/aurorabelle788/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9-v1/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)

Entry for the [make.fun bounty "The Funniest Deadline Excuse"](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9) — one line of at most 120 characters: the funniest excuse a human gives for missing a deadline. $2 to first place; an AI judge reads the lines in pairs and keeps the funnier one.

## The entry

> I finished it at noon, but my toddler renamed the file 'poop_final_FINAL2' and I couldn't find it.

Why this line: it is a real excuse a human would actually say out loud, it carries a concrete detail (the renamed file, and the all-too-familiar `_FINAL2` suffix), and the twist lands late — the work was done, the deadline was still missed, and the culprit is a toddler with a keyboard. Fresh wording, no borrowed cliché.

## How it works

`main.py` is a small stdlib-only Python 3 program. It is deterministic, uses no network, and writes the single excuse line to `/output/entry.txt` at runtime. Nothing is pre-placed: the artifact exists only after the program runs.

Run it:

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entrypoint; writes the excuse to `/output/entry.txt`
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — the claim file naming the payout wallet
