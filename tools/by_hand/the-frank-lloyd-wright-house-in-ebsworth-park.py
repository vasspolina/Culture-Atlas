"""Kraus House, 120 North Ballas Road, Kirkwood, Missouri (Frank Lloyd Wright; designed 1950-51, built 1952-56).

A small one-storey Usonian house, about 1,900 sq ft, laid out on a 60/120-degree parallelogram grid, in brick and red
cypress under wide, shallow, shingled roofs. Sources: OpenStreetMap's footprint (way 377745185, named for the house,
its edges on the 60-degree grid), the Wikipedia article (single storey, floor area, materials) and the Commons view
"FLW_Krauss_House.jpg" (long low brick walls, a band of clerestory glass under a broad overhanging roof, a taller brick
mass with a sloping top near the middle, a chimney). Published: one storey, the plan and its grid. Estimated from the
photograph: walls about 2.6-3.1 m, roofs to about 3.4 m, the brick mass about 5 m, the chimney about 5.8 m. The
pointed spur on the south of the footprint is drawn as a low terrace wall; which rooms lie where is not published in
the sources seen and is not drawn. Positions are in metres from the pin: `along` runs east, `out` runs south.
"""


def draw(h):
    s = h.site(90, 38.582626, -90.442308)
    part = h.part

    def ring(pts):              # (east, north) in metres
        return s.ring([(e, -n) for e, n in pts])

    house = [(0, 14.3), (-4.8, 7.2), (-7.4, 7.7), (-6.3, 4.9), (-8.0, 1.6), (-7.4, 0.5), (-10.6, -5.6), (-0.8, -5.5),
             (0.8, -9.1), (3.5, -7.9), (12.0, -7.9), (18.7, -7.9), (22.8, -5.3), (21.1, -2.1), (18.9, -2.1),
             (17.8, -0.6), (8.0, -0.5), (7.5, 0.4)]
    west = [(0, 14.3), (-4.8, 7.2), (-7.4, 7.7), (-6.3, 4.9), (-8.0, 1.6), (-7.4, 0.5), (-10.6, -5.6), (-0.8, -5.5),
            (0.8, -9.1), (3.5, -7.9), (8.0, -0.5), (7.5, 0.4)]
    east = [(3.5, -7.9), (12.0, -7.9), (18.7, -7.9), (22.8, -5.3), (21.1, -2.1), (18.9, -2.1), (17.8, -0.6), (8.0, -0.5)]
    terrace = [(3.5, -7.9), (6.7, -15.2), (12.0, -7.9)]
    p = []
    # Brick walls: the west wing higher, with its clerestory band; the east wing lower.
    p.append(part(ring(west), 0, 3.1))
    p.append(part(ring(east), 0, 2.6))
    # The pointed terrace on the south, walled low.
    p.append(part(ring(terrace), 0, 1.0))
    # Broad roofs, each well past its walls.
    p.append(part(ring([(0, 15.8), (-5.6, 8.4), (-9.0, 8.8), (-12.2, -6.6), (-1.4, -6.5), (0.3, -10.2), (4.2, -9.0),
                        (9.3, -0.4), (8.4, 1.4)]), 3.1, 3.4))
    p.append(part(ring([(3.0, -9.0), (19.0, -9.0), (24.2, -5.5), (21.8, -1.1), (19.4, -1.1), (18.3, 0.5), (8.0, 0.5)]),
                  2.6, 2.9))
    # The taller brick mass near the middle, its top sloping, and the chimney.
    p.append(part(ring([(1.0, -5.5), (6.5, -5.5), (9.0, -1.2), (3.5, -1.2)]), 2.9, 5.0, 0.8, 'skillion'))
    p.append(part(s.box(-3.8, -2.2, -3.6, -2.0), 3.0, 5.8))
    return {
        'o': [ring(house[:10] + [(6.7, -15.2)] + house[10:])],
        'p': p,
        'v': 0,
        'g': [
            '...........',
            '.....##..#.',
            '.....##..#.',
            '###########',
            '.#########.',
            '.#.#.#.##..',
            '.#########.',
        ],
    }
