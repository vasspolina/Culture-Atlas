"""The National Museum of Pancevo, in the Magistrat, the old town hall on the main square, built 1833-38 to designs by a
Major Heimann of the military frontier (zzskpancevo.org). A two-storey front under a big tiled roof, its middle standing
forward and higher under a pediment, with a balcony on four columns; two long lower wings run back round a yard.

Measured: the outline (OpenStreetMap, checked on Esri's aerial picture) and the place of the ridges (from above). Serbia has
no open heights, so the front's were solved from five photographs together (three square on, one oblique, one from a high
window: sr.wikipedia.org, pancevac-online.rs, tripadvisor and others) with the mapped 51 m of the front: eaves 11.7 m,
cornice of the middle 13.2, point of the pediment 16.9 (all +-0.2), main ridge 20.5 (+-0.5).
Estimated: the two wings, eaves 9.5 and ridge 14.5 m. They are described as somewhat lower and are known from above only,
so are the flat end of the east wing and its stair; the depth of the porch.

`along` runs with the front, west to east; `out` runs towards the square (south-south-east).
"""


def draw(h):
    s = h.site(67.7, 44.87146, 20.64052)
    part, b = h.part, s.box

    def plane(pts, way):
        """One side of the pediment's roof, falling towards the bearing `way`."""
        return [[s.ring(pts)], 13.1, 16.9, 3.7, 'skillion', way, 0]

    p = [
        # The front range and its roof.
        part(b(-25.5, 25.9, -10.3, 8.1), 0, 11.7),
        part(b(-25.5, 25.9, -10.8, 8.5), 11.5, 20.5, 8.8, 'gabled'),
        # The middle, higher and a little forward, and the roof behind its pediment.
        part(b(-7.6, 8.4, 5.5, 9.1), 0, 13.2),
        plane([(-8.6, 2.7), (0.4, 2.7), (0.4, 9.6), (-8.6, 9.6)], 247.7),
        plane([(0.4, 2.7), (9.4, 2.7), (9.4, 9.6), (0.4, 9.6)], 67.7),
        # The balcony on its columns.
        part(b(-5.2, 6.0, 9.1, 10.9), 4.9, 5.4),
        # The wings: the west one, the east one with its stair and flat end.
        part(b(-23.3, -11.5, -63.9, -10.3), 0, 9.5),
        part(b(-23.3, -11.5, -63.9, -4.0), 9.4, 14.5, 5.0, 'gabled'),
        part(b(11.6, 22.4, -63.7, -10.3), 0, 9.5),
        part(b(11.6, 22.4, -60.0, -4.0), 9.4, 14.5, 5.0, 'gabled'),
        part(b(22.4, 25.2, -39.9, -34.3), 0, 9.5),
    ]
    for a in (-4.5, -2.0, 2.8, 5.3):
        p.append(part(s.circle(a, 10.3, .42, 12), 0, 4.9))
    o = s.ring([(-25.5, -10.3), (-23.3, -10.3), (-23.3, -63.9), (-11.5, -63.9), (-11.5, -10.3), (11.6, -10.3), (11.6, -63.7),
                (22.4, -63.7), (22.4, -39.9), (25.2, -39.9), (25.2, -34.3), (22.4, -34.3), (22.4, -10.3), (25.9, -10.3),
                (25.9, 8.1), (8.4, 8.1), (8.4, 9.1), (-7.6, 9.1), (-7.6, 8.1), (-25.5, 8.1)])
    # From the square: the pediment before the long roof, the arched windows, the porch.
    mark = ['###########',
            '#####.#####',
            '###.....###',
            '...#####...',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.##...##.#',
            '#.#.#.#.#.#',
            '###.#.#.###']
    return {'o': [o], 'p': p, 'v': 318, 'g': mark}
