"""Left-on-read excuse: Gary and the eleven mailbox keys.

Thin field (3 entries); family-vote and rice angles already taken.
Named person, concrete number, specific object, twist last.
"""
import os

LINE = (
    "Sorry \u2014 my landlord Gary left 11 identical unlabelled "
    "mailbox keys on my counter, and I only stopped testing them "
    "when I realised your text wasn't an eviction notice."
)


# Mock Judge revision: apology first, eviction twist in final words.
def emit():
    assert 110 <= len(LINE) <= 240
    assert "\n" not in LINE and LINE.strip() == LINE
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    emit()
