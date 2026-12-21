"""Museum of Contemporary Art Belgrade, Ušće 10, New Belgrade (Ivan Antić and Ivanka Raspopović, 1960-1965; renovated 2007-2017).

From the photographs of the entrance front on Wikimedia Commons ("Beograd - Muzej Savremene Umetnosti (MoCAB).jpg",
"Novi Beograd - Museum of contemporary art, Feb 2011.jpg"), the Serbian Wikipedia article (six truncated two-storey
cubes, turned 45 degrees to a rectangular ground floor, their cut tops glazed) and OpenStreetMap's outline (way 36005092),
which is kept as it is. The outline gives the plan: a ground-floor rectangle about 27.6 by 47 m, and six cubes in two
rows of three, each a diamond in plan with a half-diagonal of 9.4 m (13.3 m sides), their corners touching. No heights
are published; they are estimated from the 2011 photograph, scaled by the cubes' 18.7 m spacing: top of the cubes about
21.7 m, the cut corners about 17 m, the rectangle between the cubes about 14 m. The entrance canopy's place is the main
entrance OpenStreetMap maps; its length (about 9 m) is from the photographs. `along` runs across the building, from the
entrance front (south-west, along = -13.8) to the back; `out` runs along its length, south-east positive.
"""


def draw(h):
    s = h.site(53, 44.819594, 20.4424)
    part = h.part
    p = []
    # The ground floor and the glazed fill between the cubes: one rectangle.
    p.append(part(s.box(-13.8, 13.8, -23.5, 23.5), 0, 14.0))
    # The six cubes, as diamonds: walls to the cut corners, then the cut top in steps, narrowing to a square.
    r, eave, top, steps = 9.4, 17.0, 21.7, 4
    for ca in (-9.5, 9.5):
        for co in (-18.7, 0.0, 18.7):
            p.append(part(s.ring([(ca - r, co), (ca, co - r), (ca + r, co), (ca, co + r)]), 0, eave))
            for i in range(steps):
                z0 = eave + (top - eave) * i / steps
                z1 = eave + (top - eave) * (i + 1) / steps
                w = r * (1 - (i + 1) / steps / 2)        # the square that clips the diamond at this height
                c = r - w                                 # how far each corner is cut back
                p.append(part(s.ring([(ca - w, co - c), (ca - c, co - w), (ca + c, co - w), (ca + w, co - c),
                                      (ca + w, co + c), (ca + c, co + w), (ca - c, co + w), (ca - w, co + c)]), z0, z1))
    # The entrance canopy on the south-west front, between the middle and the south-east cube.
    p.append(part(s.box(-23.0, -13.8, 5.5, 12.5), 6.6, 7.8))
    # The outline as OpenStreetMap maps it, in (along, out).
    outline = [(-18.9, -18.6), (-13.9, -13.7), (-13.9, -4.8), (-18.8, 0.1), (-13.8, 5.1), (-13.8, 9.0), (-13.7, 14.1),
               (-18.5, 18.9), (-9.0, 28.3), (-3.7, 23.0), (4.5, 22.8), (5.5, 27.6), (19.2, 18.8), (14.1, 13.7),
               (14.0, 5.2), (18.9, 0.2), (13.9, -4.7), (13.8, -13.7), (18.7, -18.7), (9.2, -28.0), (4.7, -23.5),
               (-4.8, -23.4), (-9.6, -28.0)]
    # Its mark: the entrance front, three cut cubes with flat tops and valleys between them.
    mark = ['.#...#...#.',
            '###.###.###',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the park in front of the entrance: the camera looks north-east at the south-west front.
    return {'o': [s.ring(outline)], 'p': p, 'v': 53, 'g': mark}
