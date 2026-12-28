"""Ekebergparken, Kongsveien 23, Oslo: Lund's House, the sculpture park's own museum, shop, visitor centre and office, a white two-storey wooden
villa in the Swiss style with a slate gabled roof on wide eaves. The park itself, its artworks and the restaurant are not drawn.

Plan: OpenStreetMap, whose outline is the roof's edge, checked against the national lidar and the aerial. Measured (lidar, above the ground at the
entrance, 62.5 m above sea): roof edge 7.5 m, ridge 10.9. The ground falls about 2 m towards the south-west, where the stone base shows.
From photographs of the south and east sides: the walls stand about 0.9 m inside the roof edge, and a shallow bay with the entrance stands forward
in the middle of the east side (its depth, 0.9 m, and ends are estimated). A projection the map shows on the west side is left out: no photograph
seen shows it. Chimneys, rooflights and the eaves' brackets are left out.

`along` runs north (bearing 0) with the entrance side, `out` east, up the slope.
"""


def draw(h):
    s = h.site(0, 59.8987, 10.7597)
    roof = s.box(-19.5, -3.1, -9.2, 3.5)
    p = [h.part(s.box(-18.6, -3.9, -8.3, 2.3), 0, 7.9),
         h.part(s.box(-12.5, -5.9, 2.3, 3.2), 0, 7.5),
         h.part(roof, 7.4, 10.9, 3.4, 'gabled')]
    return {'o': [s.ring([(-18.6, -8.3), (-3.9, -8.3), (-3.9, 2.3), (-5.9, 2.3), (-5.9, 3.2), (-12.5, 3.2), (-12.5, 2.3), (-18.6, 2.3)])],
            'p': p, 'v': 315,
            'g': ['...##......',
                  '..#######..',
                  '.#########.',
                  '###########',
                  '.#########.',
                  '.#.#.#.#.#.',
                  '.#########.',
                  '.#.#.#.#.#.',
                  '.#########.']}
