#!/usr/bin/env python3
"""Write one reusable AI image formula to /output/entry.txt.

One face, one style and one light stay locked word for word;
only the braced slots change between scenes.
"""

import os

FACE = (
    "Tomas Ibarra, 61, square jaw, deep-set amber eyes one eye-width apart, "
    "scarred left brow 2mm lower, long straight nose, thin lips, grey "
    "stubble, swept-back salt-and-pepper hair, high hairline, olive skin, "
    "no glasses/hat"
)
STYLE = (
    "two-ink risograph, teal #14555A+rust #C45A2D on cream #F2E6CF, flat "
    "shapes, grain, no gradients/photo skin"
)
LIGHT = (
    "hard 3200K amber key upper-left 45deg, teal shadow side, cream rim "
    "right cheek/hair, no fill/daylight"
)
TEMPLATE = (
    "TEMPLATE: [FACE]+[STYLE]+[LIGHT]+{scene}+{pose=3/4, eyes to camera}"
    "+{wardrobe=navy work shirt}+{camera=85mm bust}; locks verbatim, edit "
    "braces only, swap FACE, reuse."
)
SCENES = (
    "SCENES, locks verbatim: 1) dawn ferry deck, gulls {pose=arms crossed}; "
    "2) night engine room {wardrobe=oily overalls}; 3) rainy harbour cafe "
    "steam {camera=50mm}."
)
CHECK = (
    "CHECK, any NO=regenerate: left scar? amber eyes/spacing? grey stubble, "
    "high hairline? teal/rust/cream only? key upper-left, rim right? flat "
    "grain? five fingers, no text?"
)

ENTRY = "\n".join(
    [
        "Tomas Ibarra, 61: Same Mechanic, Any Port",
        f"FACE: {FACE}.",
        f"STYLE: {STYLE}.",
        f"LIGHT: {LIGHT}.",
        TEMPLATE,
        SCENES,
        CHECK,
    ]
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 1000:
        raise SystemExit(f"entry is {len(ENTRY)} chars, cap is 1000")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
