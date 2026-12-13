#!/usr/bin/env python3
"""Fridge Light 3 A.M. — one line spoken by the fridge light.

The entry names the leftover being eaten at 3:12 a.m., the excuse
mumbled in the open door's glow, and who gets blamed at breakfast.
The last clause turns: the light has kept this secret since 2019,
and tonight it stays lit until she wakes.
"""

import os

ENTRY = (
    "Noted, Dan, 3:12 a.m.: Ana's labeled tiramisu by hand, "
    "'might've turned.' Mochi gets breakfast blame. "
    "Quiet since 2019; tonight I stay lit till she wakes."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(output_path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
