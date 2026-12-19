"""Dortmunder U, Leonie-Reygers-Terrasse, Dortmund: the former fermenting and storage tower of the Union brewery
(Emil Moog, 1926 to 1927; the golden U on the roof by Ernst Neufert, 1968; converted to a centre for art and creativity
by Gerber Architekten, 2008 to 2010). Museum Ostwall holds the fourth to sixth floors; HMKV, another space in the same
building, reuses this file, so the frame below is fixed in latitude and longitude and does not follow the pin.

The building is two blocks of brick. To the south stands the tower proper: seven storeys whose top storey is an open
frame of tall bays (now the LED "Bilderuhr"), behind which a copper hipped roof rises to a two-storey lantern, a small
pedestal, a short column and the four gilded U letters, one to each side. To the north, set at a slight angle to it,
is a lower block of the same brick with a roof terrace next to the tower and a row of north-light ridges over the
sixth-floor top-lit gallery. A low entrance wing lies along the east side.

Sources: the German Wikipedia article and Baunetz Wissen (70 m to the top of the U, a U 9 m high, seven storeys, the
media facade at about 50 m); Wikimedia Commons photographs "Dortmund U Turm von Reinoldi 8058 201709.jpg" (the east
side, seen level from St. Reinoldi), "Dortmunder U von hinten (1).jpg" (from the west-south-west), "Dortmunder U from
Schmiedingstrasse.jpg" and "Dortmunder U, Hbf.jpg"; an Esri World Imagery aerial (the trapezoid plan of the tower with
its slanting west side, the lantern square, the ridges on the north block); OpenStreetMap's outline and parts
(way 415553662 and parts 698343162 to 698343165), whose plan is right and is kept.

Published: the 70 m top and the 9 m U. OpenStreetMap's 47 m for the tower's cornice and 56 m for the lantern agree
with the Reinoldi photograph scaled on the U. Estimated from that photograph: the copper roof to 49.5 m, the pedestal
56 to 58.6 m, the column to 60.2 m, the U square about 6.6 m with legs 2.5 m wide; the north block's cornice at 41 m,
the terrace part at 44 m and the ridges to 44.5 m (from both photographs, where its cornice meets the base of the
tower's frame storey).

`along` runs east (bearing 90) from the Museum Ostwall pin, `out` runs south: the tower is at out = 11.5 to 43.6, the
north block from out = -18.3 to 13. A second frame, `n`, turned to bearing 78.6, runs with the north block's long
sides and carries its ridges. The pin stands in the north block, inside the outline.
"""

LAT, LON = 51.51516, 7.45314
CORNICE = 47.0       # the tower's frame storey, top
ROOF = 49.5          # the copper hipped roof, behind the frame
LANTERN = 56.0
PEDESTAL = 58.6
COLUMN = 60.2
TOP = 70.0           # the top of the U
NORTH = 41.0         # the north block's cornice


def draw(h):
    s = h.site(90, LAT, LON)
    n = h.site(78.6, LAT, LON)
    part = h.part
    p = []
    tower = s.ring([(-20.3, 13.0), (19.5, 11.5), (19.0, 43.6), (-11.4, 43.0)])
    north = s.ring([(-20.3, 13.0), (-24.6, -1.3), (-24.2, -1.4), (-25.4, -11.4), (-18.8, -13.1), (7.0, -18.3),
                    (13.5, 4.8), (19.1, 3.3), (21.1, 9.7), (19.6, 10.1), (19.5, 11.5)])
    east = s.ring([(17.2, -9.2), (23.0, 10.4), (19.5, 11.5), (19.6, 10.1), (21.1, 9.7), (19.1, 3.3), (13.5, 4.8),
                   (10.3, -7.5)])
    # The tower to the top of its frame storey, and the copper roof behind the frame.
    p.append(part(tower, 0, CORNICE))
    p.append(part(s.ring([(-17.6, 15.0), (17.4, 13.6), (17.0, 41.6), (-9.9, 41.1)]), CORNICE - 1.0, ROOF, 3.5, 'pyramidal'))
    # The lantern, the pedestal and the column under the U.
    p.append(part(s.box(-3.2, 10.8, 21.4, 35.4), CORNICE, LANTERN))
    ca, co, half = 3.8, 28.45, 3.3
    p.append(part(s.box(ca - 2.8, ca + 2.8, co - 2.8, co + 2.8), LANTERN, PEDESTAL))
    p.append(part(s.box(ca - 1.0, ca + 1.0, co - 1.0, co + 1.0), PEDESTAL, COLUMN))
    # The four U letters, one to each side: a rounded foot, then a leg at each corner, so every side reads as a U.
    p.append(part(s.box(ca - half + 1.0, ca + half - 1.0, co - half + 1.0, co + half - 1.0), COLUMN, COLUMN + 0.8))
    p.append(part(s.box(ca - half, ca + half, co - half, co + half), COLUMN + 0.8, COLUMN + 1.8))
    leg = 2.5
    for da in (-1, 1):
        for do in (-1, 1):
            a0, o0 = ca + da * half, co + do * half
            p.append(part(s.box(min(a0, a0 - da * leg), max(a0, a0 - da * leg),
                                min(o0, o0 - do * leg), max(o0, o0 - do * leg)), COLUMN + 1.8, TOP))
    # The north block, its roof terrace beside the tower, and the north-light ridges over the top-lit gallery.
    p.append(part(north, 0, NORTH))
    p.append(part(n.ring([(-23.0, 3.0), (12.0, 3.0), (12.3, 7.4), (18.1, 6.9), (18.8, 13.7), (17.1, 13.8),
                          (16.8, 15.1), (-22.5, 8.8)]), NORTH, 44.0))
    for i in range(5):
        o0 = -15.5 + 3.6 * i
        p.append(part(n.box(-21.5, 10.0, o0, o0 + 3.6), NORTH, 44.5, 3.5, 'gabled'))
    # The low entrance wing on the east side.
    p.append(part(east, 0, 6.0))
    outline = s.ring([(-11.4, 43.0), (19.0, 43.6), (19.5, 11.5), (23.0, 10.4), (17.2, -9.2), (10.3, -7.5),
                      (7.0, -18.3), (-18.8, -13.1), (-25.4, -11.4), (-24.2, -1.4), (-24.6, -1.3), (-20.3, 13.0)])
    return {
        'o': [outline],
        'p': p,
        'v': 290,
        'g': [
            "..#.#......",
            "..#.#......",
            "..###......",
            "...#.......",
            "..###......",
            ".#####.....",
            "#######....",
            "#######.#.#",
            "##########.",
            "##########.",
            "##########.",
        ],
    }
