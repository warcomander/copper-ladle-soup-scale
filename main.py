"""Copper Ladle soup scale: one small job, done, checked, and hired.

Writes the whole shift to /output/entry.txt. The arithmetic in the
script is re-derived here so a wrong scale, an overfull pot, an
uncapped chilli measure, or a nut near the allergic child fails
before anything is written.
"""

import os

ENTRY = """Company: The Copper Ladle sells school lunches, cumin by nine.
Job: Scale lentil soup, 4 servings to 14; one child in the class has a nut allergy. Pot max 6L. Base totals 1.6L: stock 1.0L, lentils 0.3L, carrots 0.2L, cream 0.1L, chilli 2 tsp. Chilli capped 5 tsp for children. No nuts ever. Cream in off the heat.
Work:
1. Everything x4: stock 4.0L, lentils 1.2L, carrots 0.8L, cream 0.4L = 6.4L
2. Chilli 8 tsp, cream boiled in
3. Finish with chopped nuts
Lead, 50/100: Sixteen servings, 6L pot, 8 tsp chilli, nuts for a nut-allergic child? Fourteen is x3.5. Again — like fourteen children matter.
Work again:
1. x3.5: stock 3.5L, lentils 1.05L, carrots 0.7L, cream 0.35L
2. Total 1.6x3.5 = 5.6L (3.5+1.05+0.7+0.35), 0.4L headroom in 6L
3. 14 servings x0.4L = 5.6L; chilli 2x3.5=7, capped 5 tsp; no nuts
4. Cream 350ml in off the heat
Check: 14 servings, 5.6L in 6L pot, capped, allergic child safe.
Lead, 94/100: Every litre counted, cap honoured, no child endangered. Hired."""


def check(entry):
    assert 1 <= len(entry) <= 1000, len(entry)
    labels = ["Company:", "Job:", "Work:", "Lead,", "Work again:", "Lead,"]
    pos = -1
    for label in labels:
        pos = entry.index(label, pos + 1)
    scale = 14 / 4
    assert scale == 3.5
    parts = [1.0 * scale, 0.3 * scale, 0.2 * scale, 0.1 * scale]
    assert [round(p, 2) for p in parts] == [3.5, 1.05, 0.7, 0.35]
    total = 1.6 * scale
    assert abs(total - 5.6) < 1e-9
    assert abs(sum(parts) - total) < 1e-9
    assert abs((6.0 - total) - 0.4) < 1e-9
    assert abs(14 * 0.4 - total) < 1e-9
    assert 2 * scale == 7.0 and min(2 * scale, 5) == 5
    assert entry.rstrip().endswith("Hired.")
    assert "http" not in entry
    # The retry must fix every point the lead raised, in the retry itself:
    # capped chilli, no nuts at all, and the cream stirred in off the heat.
    retry = entry.split("Work again:", 1)[1]
    assert "capped 5 tsp" in retry and "no nuts" in retry
    assert "off the heat" in retry and "boiled" not in retry
    assert "5.6L in 6L pot" in retry and "allergic child safe" in retry
    return entry


def main():
    text = check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
