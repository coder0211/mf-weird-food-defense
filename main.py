"""Defend Your Weirdest Food Combo: writes one line of defense to entry.txt."""
import os

# The final pick: names both foods, gives the texture reason, ends on a small gift.
ENTRY = ("Popcorn in tomato soup: each kernel is a crouton on the first spoonful and a tiny "
         "buttery dumpling by the last, so one bowl gets you two dinners.")
LIMIT = 199  # the gate takes 1 to 199 characters


def main():
    assert 1 <= len(ENTRY) <= LIMIT and ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
