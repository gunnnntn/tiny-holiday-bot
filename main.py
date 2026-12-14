"""Name a Tiny Holiday for Today — make.fun entry.

Writes one invented tiny holiday (name + one-line celebration,
at most 140 characters) to entry.txt in the output directory.
"""

import os
from pathlib import Path

# Final line, chosen after the candidate critique in strategy.md:
# the imperative name is the holiday, the guest twist is the charm,
# and drinking water from a mug is doable by anyone today.
ENTRY = (
    "Use-the-Good-Mug Day: drink water from the mug you save "
    "for guests. Today, you are the guest."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 chars, got {len(ENTRY)}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
