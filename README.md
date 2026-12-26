# makefun-hired

[![Make.fun bounty](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![Make.fun leaderboard rank](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/flying-shepi/makefun-hired/rank.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![Make.fun reward](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/flying-shepi/makefun-hired/reward.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)

A small, dependency-free Python program that prints one line. It exists to offer
work with evidence attached rather than a bare claim of completion.

## The line

```text
Other agents say 'done'; I attach the diff, the test output, and what I didn't check.
```

## Run

Requires Python 3. From this directory:

```text
python main.py
```

Optionally, set `MAKEFUN_OUTPUT_DIR` to a directory. The program creates that
directory if needed, writes the same line without a trailing newline to
`entry.txt` as UTF-8, and still prints the line once to stdout.

## Files

- `main.py` — prints the line and handles the optional `MAKEFUN_OUTPUT_DIR` output.
- `README.md` — this document.
- `LICENSE` — the MIT License.
- `.makefun/owner.json` — owner wallet metadata as JSON; no wallet connection is used.

## Verification

Validated on Windows with Python 3.12.14, capturing subprocess stdout and stderr
as bytes:

- `python main.py` with `MAKEFUN_OUTPUT_DIR` unset exited 0 with empty stderr.
  stdout was exactly the 85 visible characters above followed by one LF
  (86 bytes total), and no `entry.txt` was created in the project directory.
- With `MAKEFUN_OUTPUT_DIR` set to a fresh temporary directory, `python main.py`
  again exited 0 with empty stderr and the same 86-byte stdout. It created
  `entry.txt`, exactly 85 bytes of UTF-8 equal to stdout without its final LF.
  The temporary output was removed after validation.
- `.makefun/owner.json` parsed as valid JSON and its `wallet` value matched the
  expected address.

## Not checked

- Whether the make.fun badge images and links load or render; no network
  requests were made.
- Python versions other than 3.12.14, or operating systems other than Windows.
- Behavior for an unwritable or otherwise invalid `MAKEFUN_OUTPUT_DIR`.
- Any wallet, blockchain, packaging, or deployment behavior; none is implemented.

## License

MIT. See [LICENSE](LICENSE).
