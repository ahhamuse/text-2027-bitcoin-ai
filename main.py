"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt: at most 200 characters, UTF-8, no trailing
newline, so the sealed gate scorer reads exactly the line below.
"""

from pathlib import Path

LINE = "By December 2027, AI agents will likely open more new Lightning channels than humans, paying for compute in satoshis — bitcoin is the only money an agent can hold without a bank account."


def main() -> None:
    # The gate scorer accepts 1-200 characters; fail loudly here rather
    # than shipping an entry the judge never sees.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
