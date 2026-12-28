"""Masaki Art Museum, Tadaoka, opened 1968 to the founder's own design (osaka-info.jp).

A plain white two-storey block on a stone base, with a flat roof slab, a porch at the head of a stair on the garden side
and one square tower on the roof. From photographs of the garden front (osaka-info.jp, artagenda.jp) and two aerial
pictures (the Geospatial Information Authority of Japan and Esri). The plan is OpenStreetMap's; the height, 7.7 m, is
measured in the town's 3D model (Project PLATEAU, 2020). Estimated from the photographs: the porch (4.1 m), its floor
(1.5 m) and the roof tower (10.7 m). The low projections at the back were seen only from above and are drawn at full height. The
founder's house in the same garden, a separate listed building, is left out.
`along` runs 136 degrees (south-east), `out` runs 226 degrees, away from the garden and the street.
"""


def draw(h):
    s = h.site(136, 34.494649, 135.392138)
    body = [(-12.6, -5.9), (-12.6, 3), (-6.9, 3), (-6.9, 4), (.3, 4), (.3, 5.6), (6.5, 5.6), (6.5, 4.2), (8.3, 4.2), (8.3, 3.1), (11, 3.1), (11, -5.9)]
    p = [
        h.part(s.ring(body), 0, 7.4),
        # The roof slab, a little wider than the walls.
        h.part(s.box(-13, 11.4, -6.4, 3.1), 7.3, 7.7),
        h.part(s.box(-.4, 1.8, -3, -.8), 7.7, 10.7),
        # The porch: its floor, its roof and the stair down to the garden.
        h.part(s.box(-5.8, -.6, -8, -5.9), 0, 1.5),
        h.part(s.box(-6, -.4, -8.2, -5.9), 3.8, 4.2),
        h.part(s.box(-4.2, -2.2, -8.9, -8), 0, 1.1),
        h.part(s.box(-4.2, -2.2, -9.8, -8.9), 0, .7),
        h.part(s.box(-4.2, -2.2, -10.7, -9.8), 0, .35),
    ]
    mark = ['....##.....',
            '....##.....',
            '###########',
            '#.........#',
            '#....#.#..#',
            '#...######.',
            '#....#.#..#',
            '#....#.#..#',
            '###########']
    return {'o': [s.ring(body), s.box(-5.8, -.6, -8, -5.9)], 'p': p, 'v': 210, 'g': mark}
