"""Write one system-prompt line that targets hallucinated APIs.

Coding agents rarely invent an API because they lack knowledge; they do it
because nothing in the turn forces a lookup before the call is written.
This line flips the default: an identifier is presumed invented until a
search of the actual repo or the installed docs produces a hit the agent
can quote, and an empty search is a reportable result, not a gap to fill
with a plausible guess.
"""

from pathlib import Path

LINE = (
    "Treat every API, flag, or config key as invented until you can grep "
    "it in this repo or the installed docs and quote the hit; no hit "
    "means say so, never guess it into code."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # The gate accepts 1-200 UTF-8 characters; fail loudly here rather
    # than ship a line that only breaks when the scorer reads it.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE == LINE.strip() and "\n" not in LINE
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
