# Restart Required to Update: The Honest One-Line Popup

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/Buruhcrypto777/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/Buruhcrypto777/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

Everyone knows the popup. It never arrives while the machine sits idle
overnight; it arrives mid-sentence, with a small army of unsaved tabs
standing behind whatever you were actually doing, and it offers two
buttons that both mean the same thing on slightly different schedules.

This entry is that popup with the politeness stripped off. Instead of
pretending the timing is an accident, it admits the machine saw the
unsaved tabs, the unsent email that begins "per my last email," and the
first decent stretch of concentration all week — and that this is
exactly why the restart is happening now. The buttons, too, are renamed
to what they really do: lose the work immediately, or lie to yourself
for ten minutes first.

## How it runs

The whole entry is `main.py`, pure Python standard library, no
dependencies and no network. Running it writes the single popup line
(193 characters, plus a trailing newline) to `entry.txt` inside the
directory named by the `OUTPUT_DIR` environment variable, defaulting to
`/output`:

```sh
python3 main.py                 # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.txt
```

Before writing, the program validates its own line against the bounty
gate — one line, not only whitespace, and short enough that the file
stays within 199 characters including the trailing newline — so a bad
edit fails loudly here instead of scoring zero in the sandbox. The
output is deterministic: every run produces a byte-identical file.

## Why this line

The judging criteria reward wit, comedic timing, painful realism, and
vivid specificity, in that order. So the line is built from concrete
details rather than a generic complaint about updates: a specific number
of unsaved tabs, a specific unsent email, a specific and rare flow
state. The timing joke is the confession in the middle — the popup is
not badly timed by chance, it is well timed on purpose — and the two
renamed buttons close the line the way the real dialog closes your
afternoon.

## License

MIT — see [LICENSE](LICENSE).

New to make.fun? Join here: https://make.fun/r/1dmvtzwc
