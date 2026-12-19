"""mumok, Museum moderner Kunst Stiftung Ludwig Wien, MuseumsQuartier, Vienna (Laurids and Manfred Ortner, Ortner &
Ortner, 1997 to 2001).

A closed block clad all over, walls and roof, in anthracite basalt lava, on the north-west side of the Haupthof facing
the Leopold Museum across the court. The record's pin and the outline the automatic build matched to it are the Leopold
Museum's (OpenStreetMap way 20411606, drawn by tools/by_hand/leopold-museum.py); mumok stands about 160 m north-west of
the pin, at 48.20377, 16.35780 (OpenStreetMap way 8097556, named Museum Moderner Kunst Stiftung Ludwig Wien, height
25 m, round roof; English Wikipedia's coordinates agree). That outline, 50.9 by 29.2 m, is kept as a plain rectangle
(its extra corners lie on the straight sides). No MuseumsQuartier drawing in tools/by_hand includes mumok, so nothing
is reused.
Published (the museum's and the architects' pages): the exterior stair 10 m wide, up to an entrance level 4 m above
the court; three exhibition floors above it; a curved top whose edges round down. From photographs (Wikimedia Commons:
the court front from the south-east, and the court front with the north-east end from the east, 2000s and 2010s): the
roof is a shallow arc along the length of the block, its high point near the middle and its ends lower, with the long
edges softly rounded; the stair rises south-west along the court front between the facade and a white stone parapet to
a terrace in front of the south-west half. Estimated: the walls 20 m at the short ends, the crown at OpenStreetMap's
25 m, the edge rounding (stepped insets up to 1.85 m), the stair's run (10 m) and the terrace. The rest of the white
plinth in front (OpenStreetMap way 417111018, the Kunsthalle Wien entrance) is left out.
`along` runs along the court front (south-east face) from the east corner south-west to the south corner; `out` runs
square to it, north-west into the building; negative `out` is the court.
"""
import math


def draw(h):
    E = [16.3582024, 48.2037039]        # east corner of the mapped outline (way 8097556)
    s = h.site(254.8, E[1], E[0])
    part = h.part
    L, D = 50.9, 29.2                   # length along the court front, depth
    outline = [s.box(0, L, 0, D)]
    p = [part(outline[0], 0, 20.0)]
    # The curved roof: an arc along the length, 20 m at the ends, 25 m at the crown, stepped in half-metre layers,
    # each set in a little more from the long faces where the edges round over.
    rise, half = 5.0, L / 2
    R = (half ** 2 + rise ** 2) / (2 * rise)
    for k in range(10):
        dz = 0.5 * k + 0.25
        w = math.sqrt(R ** 2 - (R - rise + dz) ** 2)
        i = round(0.15 + 0.017 * (k + 1) ** 2, 2)
        p.append(part(s.box(round(half - w, 2), round(half + w, 2), i, D - i), 20.0 + 0.5 * k, 20.5 + 0.5 * k))
    # The stair, ten metres wide, rising south-west along the front to the entrance terrace 4 m up.
    steps = 8
    for j in range(steps):
        a0 = 26.0 + j * 10.0 / steps
        p.append(part(s.box(a0, a0 + 10.0 / steps, -10.5, 0), 0, round(4.0 * (j + 1) / steps, 2)))
    # The terrace in front of the south-west half.
    p.append(part(s.box(36.0, L, -10.5, 0), 0, 4.0))
    # Its mark: the dark block with its arched top, and the stair climbing to the left at its foot.
    mark = ['...#####...',
            '.#########.',
            '###########',
            '###########',
            '###########',
            '###########',
            '###########',
            '###########',
            '##.########',
            '####.######',
            '###########']
    # Seen from the Haupthof, looking north-west at the court front with the north-east end on the right.
    return {'o': outline, 'p': p, 'v': 325, 'g': mark}
