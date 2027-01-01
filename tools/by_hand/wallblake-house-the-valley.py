"""Wallblake House, The Valley, Anguilla. A plantation great house built in 1787 by the sugar planter Will Blake,
the only one left on the island; it belongs to the Catholic Church, whose St Gerard's stands beside it, and was
restored in 2004. It is shown as a heritage house, with displays of photographs and objects.

The house stands on a cut-stone basement with a timber storey above, under shingled roofs, on a T plan: a long rear
range under a hipped roof, a front wing in the middle of it whose ridge runs forward to a small gable, and across the
front of the wing a louvred gallery under its own lower roof, reached by a flight of steps between stone walls.
Sources: OpenStreetMap way 360817333 (named "Wallblake House", historic=plantation) and photographs of the house
from the east and of the front, on pages that name it (welove-anguilla.com, travel-images.com, tripadvisor,
anguillafocus.com, a Flickr photograph, a ResearchGate figure; the sign WALLBLAKE HOUSE stands at the fence in
several). No usable aerial picture was available (Esri zoom 18 and 19 are empty here).

Published: none of the dimensions. From the mapped outline: the house 18.7 m wide and 11.6 m deep, the gallery
11.6 m wide and 2.8 m deep in the middle of the front. The mapped outline draws the house as one rectangle; the
photographs show the front wing set in from the ends of the rear range, and the set-in (3.6 m each side, from the
gallery's mapped width) and the wing's depth (4 m, one window on its side) are read from them. Heights read from the
photographs against the basement doors (about 1.9 m): the basement 2.4 m, the eaves 5.5 m, the rear range's roof to
8 m, the wing's ridge a little higher, 8.6 m; the gallery to 5.3 m (its lean-to roof drawn flat). Left out: the low block mapped against
the east end (in the photographs a white cistern stands there) and the stone walls of the steps and yard.

`along` runs east by south (bearing 109.4) with the rear range; `out` runs south by west, so the front, which faces
north by east, is at the smaller `out`. The record's pin is about 15 m south of the house, which stands at
18.20956, -63.05479.
"""


def draw(h):
    s = h.site(109.4)
    part = h.part
    p = []
    # The rear range.
    p.append(part(s.box(-18, 0.7, -14.6, -7), 0, 8.0, 2.5, 'hipped'))
    # The front wing, its ridge running forward to the gable.
    q = part(s.box(-14.4, -2.8, -18.6, -10.8), 0, 8.6, 3.1, 'gabled')
    q[6] = 1
    p.append(q)
    # The gallery across the front, on the basement.
    p.append(part(s.box(-14.4, -2.8, -21.4, -18.6), 0, 5.3))
    # The steps up to it.
    p.append(part(s.box(-9.5, -7.7, -24.4, -21.4), 0, 1.6))
    o = s.ring([(-18, -7), (0.7, -7), (0.7, -14.6), (-2.8, -14.6), (-2.8, -21.4), (-7.7, -21.4), (-7.7, -24.4),
                (-9.5, -24.4), (-9.5, -21.4), (-14.4, -21.4), (-14.4, -14.6), (-18, -14.6)])
    g = [
        '...........',
        '.....#.....',
        '....###....',
        '...#####...',
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '####.#.####',
        '####.#.####',
    ]
    return {'o': [o], 'p': p, 'v': 240, 'g': g}
