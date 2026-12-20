"""Cranbrook Art Museum, the Cranbrook Museum and Library, Academy Way, Bloomfield Hills, Michigan (Eliel Saarinen,
1938-1942; restored and extended 2009-2011, reopened November 2011 with a Collections and Education Wing).

The record's pin (42.567514, -83.243387) is about 520 m east-south-east of the building, near Cranbrook House. The
building stands at the head of Carl Milles's Triton Pools: a library wing to the west and the museum to the east,
joined by the Peristyle, an open stone colonnade taller than the wings that serves as the front of the whole group
and looks south down the pools. The Academy of Art's green-roofed court building that adjoins the library to the
west is a separate building and is not drawn.

Sources: OpenStreetMap way 562637428 "Cranbrook Museum & Library of Art" (the museum, no heights), way 993099331
(building=roof, the Peristyle) and the eastern bay of relation 13278927 (the library, whose library node stands in
it); all three match the Esri World Imagery aerial to about 1 m, and the plan is taken from them. Photographs seen:
Wikimedia Commons "Cranbrook Art Museum - Bloomfield Hills (51362574052)" (the Peristyle head-on from the Orpheus
fountain, library and museum walls either side), "Cranbrook, 1a" (Peristyle and museum wing from the Triton Pools,
the terrace stairs below) and "Cranbrook178" (from the far end of the pools). Published: architect, dates, the
2011 wing (about 20,000 sq ft, Wikipedia); the buff Mankato limestone and brick (Michigan Architectural
Foundation). No heights are published. Estimated from the head-on photograph, scaled by the Peristyle's mapped
22.3 m width: the Peristyle 11.5 m to its roof slab, the brick wings beside it about 8 m, four piers to a row,
about 4 m apart, between solid end walls. The heights of the museum's back ranges (the north arm and wing towards
the car park, the south arm and the galleries on the falling ground to the south-east) are estimated from the
aerial's roofs and shadows; which of the northern ranges is the 2011 wing is not established.

Frame: h.site(86.1) at 42.56889, -83.24953 (the museum's mapped centre), square to the Peristyle's front: `along`
runs east, a little north of east, along the front; `out` runs south, towards the pools, in metres. The front of the
library, Peristyle and museum bar is at out = 1.
"""

LAT, LON, BEARING = 42.56889, -83.24953, 86.1

# (along from, along to, out from, out to), top in m; flat roofs throughout (aerial).
VOLUMES = [
    ((-106.6, -77.6, -12.3, 1.0), 8.0),    # library wing, west of the Peristyle
    ((-55.3, -21.6, -12.4, 0.9), 8.0),     # museum front range, east of the Peristyle
    ((-21.6, -10.3, -12.4, 36.9), 8.5),    # museum south arm, running down the slope
    ((-10.3, -5.8, 19.4, 37.0), 5.0),      # low link at the foot of the south arm
    ((-5.8, 33.0, 28.1, 38.3), 6.0),       # south-east galleries, a long ribbed roof
    ((23.0, 41.0, 3.3, 36.9), 9.0),        # east block, plant on its roof
    ((37.6, 46.4, -6.7, 12.4), 9.0),       # its north-east end
    ((-21.1, -9.8, -31.2, -12.4), 7.0),    # narrow north link
    ((-21.1, -4.1, -56.2, -31.2), 8.0),    # north range, the widest roof
    ((-21.1, -2.3, -81.4, -56.2), 7.0),    # north end by the car park
]

PER = (-77.7, -55.3, -12.4, 1.0)   # the Peristyle's mapped roof
PER_TOP, SLAB, WALL, PIER = 11.5, 1.1, 1.2, 0.9


def draw(h):
    s = h.site(BEARING, LAT, LON)
    part = h.part
    p = []
    for box, top in VOLUMES:
        p.append(part(s.box(*box), 0, top))
    a0, a1, o0, o1 = PER
    # solid stone end walls, the roof slab, and two rows of four square piers
    p.append(part(s.box(a0, a0 + WALL, o0, o1), 0, PER_TOP))
    p.append(part(s.box(a1 - WALL, a1, o0, o1), 0, PER_TOP))
    p.append(part(s.box(a0, a1, o0, o1), PER_TOP - SLAB, PER_TOP))
    bay = (a1 - a0 - 2 * WALL) / 5
    for k in range(1, 5):
        a = a0 + WALL + bay * k
        for o in (o1 - 0.9, o0 + 0.9):
            p.append(part(s.box(a - PIER / 2, a + PIER / 2, o - PIER / 2, o + PIER / 2), 0, PER_TOP - SLAB))
    o = [s.box(*box) for box, _ in VOLUMES] + [s.box(*PER)]
    return {
        'o': o,
        'p': p,
        'v': 356,   # looking north up the Triton Pools at the Peristyle's south front
        'g': [
            '..#######..',
            '..#######..',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '###########',
            '.#########.',
        ],
    }
