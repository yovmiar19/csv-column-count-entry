# CSV column count

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/yovmiar19/csv-column-count-entry/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/yovmiar19/csv-column-count-entry/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

Entry for the make.fun bounty "First to pass: CSV column count".

`main.py` reads the single `/input/<id>.in` file (or
`$MAKEFUN_INPUT_DIR`) and writes `/output/<id>.out` (or
`$MAKEFUN_OUTPUT_DIR`): one decimal integer per input line, the
number of CSV fields on that line under the brief's quote-toggle
scanner. A double quote toggles the inside-quotes flag, except a
doubled quote while inside, which is an escaped pair; commas outside
quotes separate fields, so the count is outside commas plus one.

The scan runs on raw bytes split on LF only. Comma, quote and LF are
ASCII and never appear inside a multibyte UTF-8 sequence, so BOM,
NUL and emoji bytes need no decoding. Lines without a comma answer 1
and lines without a quote count commas directly; other lines have
their inside-quotes spans removed by a possessive-quantifier regex
(no backtracking, unterminated spans run to end of line) and count
the commas that remain.

Note: the Opus idea/cross-check gate was skipped for this entry
because it is a first-to-pass (FCFS) race.
