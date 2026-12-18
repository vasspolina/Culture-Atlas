"""Shackleton's Hut (Nimrod Hut), Cape Royds, Ross Island (prefabricated by Humphreys Ltd of Knightsbridge, 1907;
put up in February 1908 for the British Antarctic Expedition 1907-09).

Sources: Shackleton's own account in "The Heart of the Antarctic" (1909, ch. on the hut, archive.org text), which gives
the outside size as 33 ft by 19 ft by 8 ft to the eaves (10.06 x 5.79 m, 2.44 m), the porch with store-rooms either
side, the cases of stores walled round the windward side and end, and the stable on the lee side, its outer wall of
fodder bales and an end of maize cases 5 ft 8 in high. The Antarctic Heritage Trust's Conservation Management Plan
(executive summary, 2nd edition 2026) gives the hut's surveyed place and lie on a site plan drawn in RSRGD2000 /
McMurdo Sound Lambert (EPSG:5479), with laser-scan elevations from the south and the west and photographs: the cover
(from the southeast, the south wall with its stepped cases), the 1908 view with the porch on the west end; and
Wikimedia Commons "CapeRoyds.jpg" (from the north-northeast: the north side, the porch, the stable walls) and
"Shackletons Hut.jpg" (1908-09, from the west, Erebus behind).

The site plan puts the hut's middle at about -77.552991, 166.168668 with its long side at about 71 degrees true (the
map's grid north is 3.1 degrees west of true north here), which agrees with "south elevation" for the long face and
"west elevation" for the end in the plan's captions. OpenStreetMap's outline (way 157614749) lies in the right place,
within about 3 m, but is turned 37 degrees off (long side at 34 degrees), so it is not used. The record's pin is about
11 m west-northwest of the hut, on open ground.

Published: length, width and eaves height (Shackleton); the maize-case wall height. Estimated from the photographs and
the laser-scan elevations: the roof rise (about 2.0 m, so the ridge at 4.45 m), the half-hipped roof's overhang, the
porch (2 m deep, 3 m wide, 2.3 m), the mast near the east hip (to about 7 m), the stepped cases along the south wall
(about 1.5 m out, to 1.1 m) and the remains of the stable on the north side (an enclosure about 4 m deep, case and plank
walls 1.2 to 1.7 m high; its 1908 tarpaulin-and-sledge roof is gone). The garage is not drawn: the sources place it
with the stable, but no photograph seen shows where its remains stand.

`along` runs with the long side from the west end (Pony Lake, the porch) to the east end; `out` runs to the right of
it, towards the south-southeast: the south wall is at out = +2.9, the north wall at out = -2.9.
"""


def draw(h):
    s = h.site(71.0, -77.552991, 166.168668)
    part = h.part
    L, W = 10.06, 5.79                 # 33 ft by 19 ft
    a0, a1, o0, o1 = -L / 2, L / 2, -W / 2, W / 2
    eave, ridge = 2.44, 4.45           # 8 ft to the eaves; the ridge estimated
    p = []
    # The hut: timber walls to the eaves, and the half-hipped roof over a small overhang.
    p.append(part(s.box(a0, a1, o0, o1), 0, eave))
    p.append(part(s.box(a0 - 0.3, a1 + 0.3, o0 - 0.3, o1 + 0.3), eave, ridge, ridge - eave, 'half-hipped'))
    # The mast that stands up through the roof near the east hip.
    p.append(part(s.box(3.4, 3.65, -0.12, 0.12), eave, 7.0))
    # The porch in the middle of the west end, with a lean-to roof.
    p.append(part(s.box(a0 - 2.0, a0, -1.5, 1.5), 0, 2.3, 0.4, "skillion"))
    # The cases of stores piled in steps along the south wall and round the southeast corner.
    p.append(part(s.box(-4.2, a1, o1, o1 + 1.5), 0, 0.6))
    p.append(part(s.box(-4.2, a1, o1, o1 + 0.8), 0.6, 1.1))
    p.append(part(s.box(a1, a1 + 1.0, 0.0, o1 + 1.5), 0, 0.8))
    # The stable on the north (lee) side, as it stands now: a plank wall at the west end, a long outer wall of cases
    # where the fodder bales stood, and the end wall of cases.
    so = o0 - 4.0
    p.append(part(s.box(a0 - 0.2, a0 + 0.05, so, o0), 0, 1.7))
    p.append(part(s.box(a0, 2.0, so, so + 0.7), 0, 1.2))
    p.append(part(s.box(2.0, 2.8, so, o0), 0, 1.3))
    # The ground it covers: the hut and its porch.
    o = s.ring([(a0 - 2.0, -1.5), (a0, -1.5), (a0, o0), (a1, o0), (a1, o1), (a0, o1), (a0, 1.5), (a0 - 2.0, 1.5)])
    # Its mark: the long side under the half-hipped roof, the mast at one end, the cases at its foot.
    mark = ['.#.........',
            '.#.........',
            '.#.######..',
            '..########.',
            '###########',
            '.#########.',
            '.#########.',
            '###########']
    # Seen as in the best-known photograph: from the north-northeast, the north side and the stable walls in front,
    # the east end at the left; the camera looks south-southwest.
    return {'o': [o], 'p': p, 'v': 190, 'g': mark}
