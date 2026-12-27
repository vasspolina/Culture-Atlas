"""U Thong National Museum (opened 1966, refitted from 2021 on), as it has stood since the refit: two long white two-storey
galleries side by side under low gabled roofs with deep eaves, a narrower flat-roofed hall between them that runs further
north and ends in a flat metal canopy. The name fence and the open frame at the south end are left out.

Plan: OpenStreetMap maps none of it. The roofs (39 x 16.4, 44 x 12.4 and 39 x 16 m) are measured on five dated Esri satellite
pictures, 2022 to 2026, good to about 1 m. The look is from two photographs of the north-east corner, before and after the
refit. No height is published: the eaves (5.8 m) and ridges (8) are scaled there against a fence taken as 2.2 m high; the
hall between (5.4) and the canopy (4.5) are estimates. The long side building to the west,
which no photograph names, is left out. The entrance side looks north.
`along` runs 11 degrees, north towards the entrance; `out` runs 101 degrees, east.
"""


def draw(h):
    s = h.site(11, 14.37306, 99.8916)
    p = []

    def add(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The two galleries: walls, and gabled roofs with deep eaves.
    for a0, a1, o0, o1 in ((-22.2, 17.3, -25.6, -9.2), (-23.3, 15.3, 5.9, 22)):
        add(a0 + 1.2, a1 - 1.2, o0 + 1.7, o1 - 1.7, 0, 5.8)
        add(a0, a1, o0, o1, 5.7, 8, 2.1, 'gabled')
    # The hall between, its roof edge, and the links to both galleries at the south end.
    add(-19.5, 22.5, -6.6, 4.2, 0, 5)
    add(-20.5, 23.5, -7.4, 5, 5, 5.4)
    add(-20.5, -17.5, -11, 7.6, 0, 3.6)
    # The metal canopy before the entrance, on posts.
    add(23.5, 31, -6.2, 2.6, 4.2, 4.5)
    for a in (26, 30.5):
        for o in (-5.8, 2.2):
            add(a - .15, a + .15, o - .15, o + .15, 0, 4.2)
    # From the north: two low gables, the canopy between.
    mark = ['..#.....#..',
            '.###...###.',
            '#####.#####',
            '.#.#####.#.',
            '.#.#.#.#.#.',
            '.###.#.###.']
    return {'o': [s.box(-21, 16.1, -23.9, -10.9), s.box(-19.5, 22.5, -6.6, 4.2), s.box(-22.1, 14.1, 7.6, 20.3)],
            'p': p, 'v': 206, 'g': mark}
