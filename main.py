# being-human-1: a product review of the human experience.
# The format carries the gag: lovely snacks up front, then the
# subscription terms nobody signed - rent and teeth monthly,
# eight hours of sleep daily, knees out of warranty at thirty.
# One sentence, twenty-two words, star rating as the sign-off.
# Deterministic, standard library only, one line to the output file.
# Revised after a local run: star glyphs are written as escapes
# so the source stays plain ASCII while the output keeps them.

import os

LINE = (
    "Lovely snacks, appalling subscription: rent and teeth due "
    "monthly, eight hours of sleep due daily, knees out of "
    "warranty at thirty. \u2605\u2605\u2605\u2606\u2606"
)


def write_entry():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    write_entry()
