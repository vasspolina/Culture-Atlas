"""Nairobi Railway Museum, off Station Road, Nairobi (opened 1971): a long stone goods-shed-like hall under one red
gabled roof, with the open loco shed and a loco shelter in the yard to its north.

Sources: OpenStreetMap for every footprint (hall way 370306826, loco shed way 686726034, shelter way 686184147, office
way 686184149), checked against Esri and Bing from above, which agree to 1 to 3 m; photographs on Flickr of the north
front from both ends, the entrance, the shed's open end and the loco shelter. No architect or building date was found.
Measured: the plans (hall 83 by 15 m, its south-west wing 23 by 12 m, shed 30 by 15 m). Estimated from the photographs:
all heights. The hall's eaves are about 4.7 m up (its entrance door taken as 2 m) and its ridge about 7.3 m; the shed's
eaves about 5.2 m and ridge about 9 m, in proportion to its 15 m front. The office's height is a guess.
The rolling stock in the yard, and the long derelict sheds to the south and south-east, are left out.

`along` runs along the hall's north front from its west end (0) to its east end (83.4), bearing 80; `out` runs south,
from that front (0) to the back of the wing (26.3).
"""


def draw(h):
    lat, lon = h.pin
    s = h.site(80, lat - 8.4 / 111320, lon - 44.2 / 111291)
    part = h.part
    p = []
    # The hall and its south-west wing.
    p.append(part(s.box(0, 83.4, 0, 14.6), 0, 7.3, 2.6, 'gabled'))
    p.append(part(s.box(1.2, 23.9, 14.6, 26.3), 0, 6.6, 2.1, 'gabled'))
    # North front: the main entrance (landing, steps, canopy on two posts), the stone annex west of it, two more doors.
    p.append(part(s.box(42.6, 47.6, -1.9, 0), 0, 0.9))
    p.append(part(s.box(41.4, 42.6, -1.9, 0), 0, 0.5))
    p.append(part(s.box(47.6, 48.8, -1.9, 0), 0, 0.5))
    p.append(part(s.box(42.6, 47.6, -2.1, 0), 3.7, 4.1))
    for a in (42.8, 47.4):
        p.append(part(s.box(a - 0.1, a + 0.1, -1.9, -1.7), 0.9, 3.7))
    p.append(part(s.box(29.8, 33.4, -2.6, 0), 0, 3.6))
    p.append(part(s.box(70.5, 74.0, -1.6, 0), 0, 0.8))
    p.append(part(s.box(7.0, 11.0, -1.8, 0), 0, 0.7))
    p.append(part(s.box(7.0, 11.0, -1.9, 0), 3.5, 3.8))
    # The loco shed: a gabled roof with clad upper sides on open posts, and a round ventilator along the ridge.
    t = h.site(141, lat + 61.5 / 111320, lon - 1.7 / 111291)
    p.append(part(t.box(0, 30.4, -14.6, 0), 4.6, 9.0, 3.8, 'gabled'))
    p.append(part(t.box(2.5, 27.9, -7.9, -6.7), 8.6, 9.6))
    for a in (0.3, 7.7, 15.2, 22.7, 30.1):
        for o in (-14.3, -0.3):
            p.append(part(t.box(a - 0.25, a + 0.25, o - 0.25, o + 0.25), 0, 4.6))
    p.append(part(t.box(0.6, 29.8, -14.5, -14.2), 2.8, 4.6))
    p.append(part(t.box(0.6, 29.8, -0.4, -0.1), 2.8, 4.6))
    # The small shelter over a locomotive, on posts.
    q = h.site(80, lat + 16.5 / 111320, lon - 3.1 / 111291)
    p.append(part(q.box(0, 11.1, 0, 6.5), 4.2, 5.6, 1.2, 'gabled'))
    for a in (0.4, 5.5, 10.7):
        for o in (0.4, 6.1):
            p.append(part(q.box(a - 0.15, a + 0.15, o - 0.15, o + 0.15), 0, 4.2))
    # The office by the gate.
    f = h.site(80, lat + 15.1 / 111320, lon - 24.8 / 111291)
    p.append(part(f.box(0, 11.8, 0.6, 8.8), 0, 4.2, 1.3, 'gabled'))
    mark = ['...........',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#####.#####',
            '###########']
    o = [s.ring([(0, 0), (83.4, 0), (83.4, 14.6), (23.9, 14.6), (23.9, 26.3), (1.2, 26.3), (1.2, 14.6), (0, 14.6)]),
         t.box(0, 30.4, -14.6, 0), q.box(0, 11.1, 0, 6.5), f.box(0, 11.8, 0.6, 8.8)]
    # From the north-west, by the gate: the hall's long north front, with the loco shed to its left.
    return {'o': o, 'p': p, 'v': 130, 'g': mark}
