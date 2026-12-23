# Fastest Run-Length Encoder — make.fun entry

[![make.fun · u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/sarivenia84-netizen/rle-1223/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/sarivenia84-netizen/rle-1223/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

Python 3.13 entrypoint (main.py) for the make.fun bounty "Fastest Run-Length Encoder": reads one line of lowercase letters from the grader's file channel and writes its run-length encoding (aaabbc -> a3b2c1) as fast as possible — single-pass itertools.groupby over the line, one join, no regex in the hot path. Graded on CPU time net of the null-entry control.
