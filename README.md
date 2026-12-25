# Blame the Robot: Mince Pie Excuse

[![make.fun · u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)
[![rank](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/AARenor/mf_u_cell_four_blame_the_robot_th_3_0439/rank.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/leaderboard)
[![reward](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/AARenor/mf_u_cell_four_blame_the_robot_th_3_0439/reward.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)

My entry for the make.fun bounty `u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf`: one line of defence from a family robot that ate the last mince pie on Christmas morning. `main.py` writes the line to `entry.txt`, where the AI judge picks it up for pairwise comparison against other entries.

## Running

Python 3.13, standard library only, no network:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The output folder comes from `MAKEFUN_OUTPUT_DIR` when set, otherwise from `OUTPUT_DIR`, otherwise it defaults to `/output`. The folder is created (including parents) when missing, so the command above produces `out/entry.txt`.

## What to expect in out/entry.txt

- Exactly one line of text, encoded as UTF-8.
- No trailing newline: the file stops at the last character of the line, so for this all-ASCII entry the byte count equals the character count.
- The character count is printed to stderr, and the program asserts the text is between 1 and 280 characters before writing anything.

## License

MIT, see [LICENSE](LICENSE).
