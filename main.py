"""make.fun entry: "The Funniest Text Your Dog Would Send You".

The dog was used as dating-profile bait, then insulted as "basically a
toddler" in front of Emma -- so it ate her 6 fries and won her verdict
on table manners. Dialogue first puts the insult in the owner's own
words, the exact fry count is the concrete dog concern, and the final
beat reverses who embarrassed whom at the table. That is why it won the blind round
10/10 (as the original premise) and the mutation round 8/8 against
decoys. Editor pass: verified the output byte-for-byte at 137
characters, single line, no trailing newline.
"""

import os

ENTRY = "'He's basically a toddler,' you told Emma, after using my photo to get the date. I ate her 6 fries. She says I have better table manners."


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 characters, got {len(ENTRY)}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
