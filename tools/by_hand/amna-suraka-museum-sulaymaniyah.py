"""Amna Suraka, the 'Red Security' museum, Sulaymaniyah: the former security headquarters, built 1979 to 1985
(the site's own plan board), taken in the uprising of March 1991 and kept as it was left.

From the plan board, photographs of the main building from the yard, from the north and from the east
(nomadicbackpacker.com, Wikimedia Commons, Flickr) and Esri's aerial view. Drawn: the shell-marked four-storey main
building (the board's no. 2), the offices (1), the Peshmerga museum (3), the long gallery (4), the big hall with stepped
roof bays (5), the cells and the resistance museum (6 and 7), the cafe (8) and the heritage museum (9).

Plan positions are read off the aerial view, which fits the mapped streets; OpenStreetMap has one outline here, drawn
some 20 m west of the offices it seems to mean, and it is not used. The main building's height, 15 m, is reckoned from its
four storeys and doorway; the others from their shadows beside its own, so they are estimates, and buildings 4 to 9 are
plain volumes seen only from above. `along` runs north, 22 degrees east of north, from the pin; `out` runs east.
"""


def draw(h):
    s = h.site(22)
    part = h.part
    p, o = [], []

    def block(a0, a1, o0, o1, top, lip=0.0):
        p.append(part(s.box(a0, a1, o0, o1), 0, top - (0.6 if lip else 0)))
        if lip:
            p.append(part(s.box(a0 - lip, a1 + lip, o0 - lip, o1 + lip), top - 0.6, top))

    # The main building: two brick wings, the glazed entrance bay set back between them, a stair block at the north.
    south, bay, north = (-20.5, -9.2, 35.2, 47.4), (-9.2, -4.6, 37.0, 46.6), (-4.6, 9.0, 35.8, 47.4)
    for (a0, a1, o0, o1), top in ((south, 13.4), (north, 13.0)):
        p.append(part(s.box(a0, a1, o0, o1), 0, top))
        p.append(part(s.box(a0 - 0.1, a1 + 0.1, o0 - 0.7, o1 + 0.7), top, top + 1.8))        # the heavy band at the roof
        for z in (3.1, 6.4, 9.7):                                                           # the sills along each floor
            p.append(part(s.box(a0 + 0.3, a1 - 0.3, o0 - 0.45, o1 + 0.45), z, z + 0.7))
    p.append(part(s.box(*bay), 0, 14.2))
    p.append(part(s.box(-9.2, -4.6, 35.9, 37.0), 3.1, 3.5))                                 # canopy over the door
    p.append(part(s.box(9.0, 17.0, 39.6, 48.2), 0, 14.4))
    p.append(part(s.box(10.0, 12.0, 40.2, 47.6), 14.4, 15.6))
    p.append(part(s.box(-20.3, -18.6, 35.0, 38.2), 15.2, 16.3))                             # what is left of a roof frame, south-west
    p.append(part(s.box(-24.0, 9.0, 32.6, 35.2), 0, 0.5))                                   # the step along the front
    o.append(s.ring([(-20.5, 35.2), (-9.2, 35.2), (-9.2, 35.8), (9.0, 35.8), (9.0, 39.6), (17.0, 39.6), (17.0, 48.2), (9.0, 48.2), (9.0, 47.4), (-20.5, 47.4)]))
    # The offices: a lower west part and a taller one beside it.
    p.append(part(s.box(-1.2, 17.0, 8.6, 19.6), 0, 10.6))
    p.append(part(s.box(-1.4, 17.2, 8.2, 19.6), 9.4, 11.0))
    p.append(part(s.box(7.6, 18.8, 19.6, 29.2), 0, 12.6))
    o.append(s.ring([(-1.2, 8.6), (17.0, 8.6), (17.0, 19.6), (18.8, 19.6), (18.8, 29.2), (7.6, 29.2), (7.6, 19.6), (-1.2, 19.6)]))
    # The Peshmerga museum behind the main building, and the long gallery along the east wall.
    block(-25.5, -6.0, 54.6, 66.4, 6.8, 0.2)
    o.append(s.box(-25.5, -6.0, 54.6, 66.4))
    block(-32.5, 40.5, 75.4, 87.2, 4.6, 0.3)
    o.append(s.box(-32.5, 40.5, 75.4, 87.2))
    # The hall: four roof bays, each high on its south edge and falling to the north, behind a flat strip on the west.
    p.append(part(s.box(62.0, 105.0, 53.2, 63.0), 0, 8.0))
    for a0, a1 in ((62.0, 71.7), (71.7, 82.9), (82.9, 93.8), (93.8, 105.0)):
        p.append([[s.box(a0, a1, 63.0, 85.8)], 0, 8.8, 1.8, 'skillion', 22, 0])
    o.append(s.box(62.0, 105.0, 53.2, 85.8))
    # The heritage museum, the cafe.
    block(52.5, 64.5, 20.5, 44.0, 5.4, 0.3)
    o.append(s.box(52.5, 64.5, 20.5, 44.0))
    block(84.0, 98.0, 22.5, 43.5, 4.6, 0.3)
    o.append(s.box(84.0, 98.0, 22.5, 43.5))
    # The cells, north: a long block and one across its south end.
    p.append(part(s.ring([(127.0, 28.4), (156.0, 29.0), (152.0, 45.4), (127.0, 45.4)]), 0, 5.4))
    p.append(part(s.box(114.8, 127.0, 28.4, 54.0), 0, 5.8))
    o.append(s.ring([(114.8, 28.4), (156.0, 29.0), (152.0, 45.4), (127.0, 45.4), (127.0, 54.0), (114.8, 54.0)]))
    mark = ['#########.#',
            '#####.#####',
            '#####.#####',
            '#.#.#.#.#.#',
            '#.#.###.#.#',
            '#####.#####',
            '#.#.#.#.#.#',
            '#.#.###.#.#',
            '#####.#####',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': o, 'p': p, 'v': 62, 'g': mark}
