#!/usr/bin/env python3
"""Greg the Raccoon Pays No Rent.

Entry for the make.fun bounty "The Funniest Text Your Dog Would Send You":
one line, at most 160 characters, written to entry.txt.

Tournament (14 original candidates, saturated clusters avoided: shoe,
cheese/sandwich, per-my-last-bark, vacuum, squeaky toy, squirrel, legally,
mailman, union, vet/car-ride, second dog). Scored LOL / dog voice / fresh:

 1. greg raccoon trash rent ............ 9/9/9  WINNER
 2. indoor tree, do not pee ............ 9/9/7
 3. siri on the counter ................ 8/8/9
 4. walk later, leash agrees ........... 8/10/6
 5. dale grilled, not invited .......... 8/9/6 (food-envy adjacent)
 6. kevin the cat on the fence ......... 8/9/7
 7. cicada screaming match ............. 8/8/8
 8. tiny hat, neighbor kids salute ..... 8/7/8
 9. thunder, guarding the bathtub ...... 7/9/7
10. suitcase sit-in .................... 7/9/6
11. baby dropped one noodle ............ 7/8/8
12. sprinkler attacks the fence ........ 7/8/7
13. grandma good boy x14 ............... 6/9/7
14. dad sneezed, hiding from thunder ... 7/8/8

Pairwise: winner vs runner-up (tree) — Greg wins on a named third party,
a clock time, and a consequence still standing (the bones are gone, the
dog did his best from behind glass). Vs the field's strongest cliche
(shoe hostage / corporate bark memo): fresher premise, believable dog
voice, no human office or legal vocabulary. Thumbnail: first eight words
already read as a dog reporting a break-in.
"""

import os

ENTRY = (
    "you left at 8:03 and greg the raccoon opened our trash like he pays "
    "rent here. i guarded the window for 40 minutes. greg has the chicken "
    "bones. i did my best"
)

FALLBACK_ENTRY = ENTRY

# Gate guard: one line, at most 160 characters, whatever happens above.
if len(ENTRY) > 160 or "\n" in ENTRY:
    ENTRY = FALLBACK_ENTRY[:160].rstrip()


def write_entry():
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    targets.append("entry.txt")
    for path in dict.fromkeys(targets):
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(ENTRY + "\n")
        except Exception:
            pass


if __name__ == "__main__":
    try:
        write_entry()
    except Exception:
        try:
            with open("entry.txt", "w", encoding="utf-8") as fh:
                fh.write(FALLBACK_ENTRY + "\n")
        except Exception:
            pass
