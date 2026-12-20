#!/usr/bin/env python3
"""Mom texting one-liner, all-caps read-receipt and stop-shouting angle. Stdlib only; writes /output/entry.txt."""
import os

TEXT = 'I CAN SEE YOU READ THIS, SO WHY NO REPLY? ALSO HOW DO I STOP SHOUTING?? LOVE, MOM'


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
