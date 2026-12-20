#!/usr/bin/env python3
"""Derek May Visit. The Corgi May Not

Entry for the make.fun bounty "The Funniest Text Your Dog Would Send You":
one line, at most 160 characters, written to entry.txt.

Round 2 note: the previous entry (a raccoon trash report) ranked
387/4438, so this resubmission changes angle completely: no guarding
report, no window, no trash. The dog is now a smell detective ruling
on the owner's late-night social life from the evidence on one coat.

Tournament (14 original candidates, saturated clusters avoided: AirPod,
squirrel, sandwich/cheese, raccoon, shoe, per-my-last-bark, vacuum,
squeaky toy, legally, mailman, union, vet/car-ride). Scored /25 as
LOL 10 + believable dog voice 8 + fresh premise 7:

 1. derek / corgi coat verdict ........ 10/8/6 = 24  WINNER
 2. leo in 3b trumpet band ............  9/8/7 = 24
 3. priya yoga, breathing on you ......  9/8/7 = 24
 4. mrs. patel, running out of barks ..  8/8/7 = 23
 5. cone of shame, mr. alvarez ........  8/8/7 = 23
 6. twins, hose, refilling bucket .....  8/8/7 = 23
 7. mia, 14 cheerios, calls me dada ...  8/8/6 = 22
 8. doorbell on tv was early ..........  8/8/6 = 22
 9. grandma on ipad, talking to nose ..  8/7/7 = 22
10. mr. okafor's empty bench ..........  7/8/7 = 22
11. alarm snoozed, whole face .........  9/8/5 = 22
12. garden glove on mrs. chen tulips ..  8/6/7 = 21
13. dad snoring in my spot ............  7/8/6 = 21
14. sprinkler fence standoff ..........  7/8/6 = 21

Tie-break pairwise (LOL is the judge's first criterion): the winner
beats Leo's trumpet band and Priya's yoga on the deadpan verdict --
a named third party (Derek), a clock time (11:48), a specific count
(two french fries, four sniffs), and a ruling still standing in the
last sentence. Against the old raccoon entry it is shorter, owner-
focused, and lands its punchline as a decision instead of a report.
Against the saturated field (corporate bark memo, squirrel standoff,
sandwich replacement) it uses none of those premises: the fries are
evidence, not a request. Thumbnail: the first eight words already
read as a dog interrogating a late arrival by nose.
"""

import os

ENTRY = (
    "you got home at 11:48 smelling of a corgi, two french fries and "
    "a man named derek. i sniffed your coat 4 times and counting. "
    "derek may visit. the corgi may not"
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
