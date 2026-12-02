"""The Midnight Toast Recipe Contest — entry program.

Writes a single short toast recipe (1 to 600 characters) to
``<MAKEFUN_OUTPUT_DIR>/entry.txt``. Deterministic: the same recipe is
written on every run. Only the Python standard library is used, and
the program writes only into the output directory given by the
MAKEFUN_OUTPUT_DIR environment variable (falling back to /output).
"""

import os

RECIPE = (
    "Midnight Toast: one thick slice of sourdough, toasted until the "
    "edges crackle. Melt a knob of butter until it foams and turns "
    "nutty brown, spoon it over the toast, drizzle with honey, and "
    "finish with a pinch of flaky salt. Sweet, salty, buttery — "
    "midnight in three bites."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
