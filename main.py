"""Taste of Home: One Line, One Trick — writes the entry line to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Mom's French onion soup: recipes lie about '10 minutes' — sweat onions "
    "in butter 45 minutes to rich mahogany jam, splash sherry to lift the "
    "fond, drown crusty bread under bubbling, stretchy Gruyère."
)

# The trick is patience: real caramelisation, then sherry lifts the fond.
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
