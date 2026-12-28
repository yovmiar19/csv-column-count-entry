"""CSV column count: fields per line under a quote-toggle scanner.

Per line a flag starts off. A double quote toggles it, except that a
double quote immediately followed by another double quote while the
flag is on consumes both and leaves the flag on. A comma seen while
the flag is off separates fields; the field count is those commas
plus one (an empty line counts as one field).

Everything runs on raw bytes: comma (0x2C), quote (0x22) and LF (0x0A)
are ASCII and never occur inside a multibyte UTF-8 sequence, so BOM,
NUL and emoji bytes cannot disturb the scan. Lines split on LF only.
"""

import os
import re

# One inside-quotes span: an opening quote, then content, then the
# closing quote or the end of the line (unterminated). Content is any
# run of non-quotes and doubled quotes: while the flag is on, a quote
# followed by another quote is an escaped pair and a lone quote
# closes, which is exactly how the alternation below consumes input.
# The possessive quantifier forbids backtracking, so an unterminated
# span runs to end of line instead of re-reading its last pair as a
# close plus a reopen. Removing every span leaves only outside text,
# whose commas are the field separators.
_QUOTED_SPAN = re.compile(rb'"(?:[^"]|"")*+(?:"|$)')


def count_fields(line):
    """Field count of one line (no LF in it)."""
    if b"," not in line:
        return 1
    if b'"' not in line:
        return line.count(b",") + 1
    return _QUOTED_SPAN.sub(b"", line).count(b",") + 1


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = next(n for n in os.listdir(input_dir) if n.endswith(".in"))
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        # The file always ends with LF; that terminator is not a line.
        # A trailing empty line shows up as two LFs and survives this.
        lines.pop()
    # Prebuilt answer lines for the common counts; larger counts
    # (a line may hold tens of thousands of commas) format on demand.
    table = [str(n).encode() + b"\n" for n in range(8192)]
    count = count_fields
    out = []
    append = out.append
    for line in lines:
        fields = count(line)
        append(table[fields] if fields < 8192 else str(fields).encode() + b"\n")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, name[:-3] + ".out"), "wb") as handle:
        handle.write(b"".join(out))


if __name__ == "__main__":
    main()
