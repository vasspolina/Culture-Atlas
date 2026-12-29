"""Alte Feste, Robert Mugabe Avenue, Windhoek: the German fort of 1890-93, white walls round a long court, four battlemented
towers set cornerwise at its corners, and a verandah on posts along the west side, over the slope to the town.

The outline, the court and the four towers are OpenStreetMap's (62 m long, as published), checked on Esri's satellite
picture, which also gives the width of the verandah. The heights are scaled from the towers' mapped widths on seven
Flickr photographs of the west, north and court sides: towers about 8 m, verandah floor 2.3 m and roof edge 5.6 m
above the foot of the west wall. The south side is known only from above. The ground is drawn level at the west foot,
so the court stands on it at that level too, though really it lies higher. The post spacing is estimated.
`along` runs south-south-east with the long sides (156.4 degrees), `out` runs west-south-west to the verandah.
"""


def draw(h):
    s = h.site(156.4, -22.569327, 17.088365)
    part, box = h.part, s.box

    def lean(ring, base, top, roof, to):
        q = part(ring, base, top, roof, 'skillion')
        q[5] = to
        return q

    west, east, south, north = 246.4, 66.4, 156.4, 336.4
    p = [
        # West wing: rooms, then the raised stone verandah with its balustrade and lean-to roof.
        lean(box(-29.5, 28.5, 13.6, 20.6), 0, 6.5, 0.8, east),
        part(box(-29.5, 28.5, 20.6, 25.7), 0, 2.3),
        part(box(-29.5, -1.6, 25.4, 25.7), 2.3, 3.2),
        part(box(1.6, 28.5, 25.4, 25.7), 2.3, 3.2),
        lean(box(-29.6, 28.6, 20.6, 26.0), 5.5, 6.2, 0.6, west),
        # East wing, the wide one, falling to the court; the narrow north and south wings.
        lean(box(-31, 30, -16, -2.5), 0, 6.3, 1.1, west),
        lean(box(-30.8, -24.4, -2.5, 17.5), 0, 4.6, 0.6, south),
        lean(box(23.2, 29.7, -2.5, 16.5), 0, 4.6, 0.6, north),
        # The steps up to the verandah.
        part(box(-1.6, 1.6, 25.7, 26.7), 0, 1.8),
        part(box(-1.6, 1.6, 26.7, 27.7), 0, 1.2),
        part(box(-1.6, 1.6, 27.7, 28.7), 0, 0.6),
    ]
    for i in range(14):
        a = -28 + i * 4.3
        p.append(part(box(a - 0.2, a + 0.2, 25.3, 25.7), 3.2, 5.6))
    # The towers: mapped corners in metres east and north of the site, with a merlon at each corner and mid-side.
    k = s.k
    towers = [([(-35.8, 17.6), (-33.9, 23.0), (-28.4, 21.0), (-30.3, 15.6)], 8.0),
              ([(-6.2, 35.3), (-8.5, 30.0), (-3.7, 27.9), (-1.4, 33.2)], 8.2),
              ([(23.3, -22.9), (16.6, -20.1), (13.7, -26.8), (20.5, -29.7)], 8.2),
              ([(-12.4, -36.3), (-10.0, -30.9), (-3.5, -33.7), (-5.9, -39.1)], 8.0)]
    for en, top in towers:
        c = [s.of([s.lon + e / k, s.lat + n / 111320]) for e, n in en]
        m = (sum(x for x, _ in c) / 4, sum(y for _, y in c) / 4)

        def at(u, v):
            """A point of the square: u and v from -1 to 1 along its two sides."""
            w = [(1 - u) * (1 - v), (1 + u) * (1 - v), (1 + u) * (1 + v), (1 - u) * (1 + v)]
            return (sum(q * x for q, (x, _) in zip(w, c)) / 4, sum(q * y for q, (_, y) in zip(w, c)) / 4)

        p.append(part(s.ring(c), 0, top - 0.5))
        for u in (-1, 0, 1):
            for v in (-1, 0, 1):
                if u or v:
                    u0, u1 = (u * 0.8 - 0.2, u * 0.8 + 0.2)
                    v0, v1 = (v * 0.8 - 0.2, v * 0.8 + 0.2)
                    if u:
                        u0, u1 = sorted((u, u * 0.88))
                    if v:
                        v0, v1 = sorted((v, v * 0.88))
                    if u and v:
                        u0, u1 = sorted((u, u * 0.7))
                        v0, v1 = sorted((v, v * 0.7))
                    p.append(part(s.ring([at(u0, v0), at(u1, v0), at(u1, v1), at(u0, v1)]), top - 0.5, top))
    outline = [(-35.9, 17.6), (-33.9, 23.0), (-28.4, 21.0), (-8.5, 30.0), (-6.2, 35.3), (-1.4, 33.2), (2.7, 35.1),
               (26.3, -21.5), (23.3, -22.9), (20.5, -29.7), (13.7, -26.8), (-3.5, -33.7), (-5.9, -39.1), (-12.4, -36.3)]
    ring = s.ring([s.of([s.lon + e / k, s.lat + n / 111320]) for e, n in outline])
    # A battlemented tower at each end and the long verandah between.
    mark = ['#.#.....#.#',
            '###.....###',
            '###.....###',
            '###########',
            '#.#######.#',
            '###.#.#.###',
            '###.#.#.###',
            '###########',
            '###########']
    return {'o': [ring], 'p': p, 'v': 95, 'g': mark}
