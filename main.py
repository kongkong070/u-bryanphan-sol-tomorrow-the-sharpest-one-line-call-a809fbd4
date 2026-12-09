"""One-line SOL/USD call for tomorrow.

Anchor (checked 2026-12-10 ~06:52 WIB): SOL spot about $62.37,
up roughly 4.2% on the day after printing a $63.27 intraday high
against a $59.88 prior close. A reclaim-and-hold above that high
leaves the traders who faded the bounce short into a breakout,
so the call is for their covering, not fresh optimism, to do
the lifting tomorrow.
"""

import os
import shutil
from pathlib import Path

# Exact level, day, and the single catalyst: perp shorts who sold
# into today's high are forced buyers once price holds above it.
CALL = (
    "SOL closes tomorrow at $65.80: perp shorts who faded today's "
    "$63.27 high must cover above it, and their buying lifts a thin offer."
)

MAX_CHARS = 160  # the gate refuses anything longer


def check_call(text: str) -> str:
    """Fail loudly rather than ship a call the gate would refuse."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"call is {len(text)} chars, gate allows 1-{MAX_CHARS}")
    # Decimal points in prices are not sentence breaks; ". " is.
    if ". " in text or not text.endswith("."):
        raise ValueError("call must be exactly one sentence")
    if "$" not in text or "tomorrow" not in text:
        raise ValueError("call needs an exact level and the day")
    return text


def prepare_output_dir() -> Path:
    """Return the output directory, emptied of stale children.

    The grader bind-mounts /output, so the directory itself must
    never be removed; only what sits inside it is cleared.
    """
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    for child in out.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()
    return out


def main() -> None:
    out = prepare_output_dir()
    (out / "entry.txt").write_text(check_call(CALL) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
