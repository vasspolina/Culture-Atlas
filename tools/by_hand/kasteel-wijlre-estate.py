"""Buitenplaats Kasteel Wijlre, near Gulpen, Limburg: a moated castle of 1652-54 and its U-shaped coach house round a court,
with the Hedge House, the gallery of concrete, glass and steel that Wiel Arets Architects built in the garden in 2001. The estate
shows art in all three.

The castle is one long block under a steep hipped roof with a square turret on the ridge and two vaulted terraces over the
moat. The Hedge House is a low concrete body with roof slopes that fall away from one ridge, cut by a path that runs in under them.

Sources: Wiel Arets Architects' photographs of the Hedge House; photographs of the castle from the west (fietsnetwerk.nl) and
across the moat (eghn.org); the national aerial photograph; for the dates hmdb.org and the buildings register. Measured: the plan
(BAG), every roof slope of the three buildings (3DBAG, from the 2024 height survey), the terraces and the turret's top (AHN).
Estimated: the turret's width and the depth of the Hedge House's west wing roof. Heights are above the garden round the Hedge House;
the castle court lies about 1.4 m higher. The sunken ramp to the underground gallery, dormers and chimneys are left out.

Frame: h.site(67, 50.83024, 5.89177), the record's pin, which lies on the Hedge House: `along` runs east-north-east, `out`
south-south-east.
"""


def draw(h):
    s = h.site(67, 50.83024, 5.89177)
    p = []
    E, S, W, N = 67, 157, 247, 337      # the ways a roof can fall in this frame

    def slope(pts, low, high, way, base=None):
        q = h.part(s.ring(pts), low if base is None else base, high, high - low, 'skillion')
        q[5] = way
        p.append(q)

    # the castle, its turret, and the two terraces over the moat
    p.append(h.part(s.box(-93.3, -84.9, -36.4, -10.35), 0, 15.0, 4.8, 'hipped'))
    p.append(h.part(s.box(-89.9, -88.5, -23.8, -22.4), 14.4, 17.2))
    p.append(h.part(s.box(-90.2, -88.2, -24.1, -22.1), 17.2, 18.3, 1.1, 'pyramidal'))
    p.append(h.part(s.box(-97.8, -93.3, -35.4, -29.6), 0, 1.9))
    p.append(h.part(s.box(-97.8, -93.3, -18.0, -10.6), 0, 1.9))

    # the coach house: walls, then the inner and outer slopes of its three wings
    u = [(-69.9, -37.2), (-44.6, -37.4), (-44.6, -11.7), (-69.7, -11.9), (-69.7, -18.2), (-53.4, -18.1), (-53.4, -30.9), (-69.9, -30.7)]
    p.append(h.part(s.ring(u), 0, 4.6))
    ne, se, nw, sw = (-49.05, -34.0), (-49.05, -15.0), (-67.2, -33.9), (-67.2, -15.1)
    slope([u[1], u[2], se, ne], 4.6, 8.7, E)
    slope([u[6], ne, se, u[5]], 4.6, 8.7, W)
    slope([u[0], u[1], ne, nw], 4.6, 8.7, N)
    slope([u[7], nw, ne, u[6]], 4.6, 8.7, S)
    slope([u[0], nw, u[7]], 4.6, 8.7, W)
    slope([u[3], sw, se, u[2]], 4.6, 8.7, S)
    slope([u[4], u[5], se, sw], 4.6, 8.7, N)
    slope([u[3], u[4], sw], 4.6, 8.7, W)

    # the Hedge House: the slopes north, west, east and south of the path's end
    slope([(-1.35, 4.9), (-1.4, -6.25), (-15.0, -6.1), (-9.5, .5), (-9.3, .5), (-9.3, 4.9)], 3.0, 5.3, N, 0)
    slope([(-15.9, .5), (-9.5, .5), (-15.0, -6.1), (-15.8, -6.1)], 2.7, 4.3, W, 0)
    slope([(.5, 6.3), (5.7, 10.5), (5.6, 1.8), (12.5, 1.7), (12.4, -3.3), (.5, -3.2)], 3.2, 5.3, E, 0)
    slope([(-9.2, 12.5), (5.7, 12.3), (5.7, 10.5), (.5, 6.3), (.5, 4.9), (-9.3, 4.9)], 3.7, 5.3, S, 0)

    hedge = [(-9.3, .5), (-15.9, .5), (-15.8, -6.1), (-1.4, -6.25), (-1.35, 4.9), (.5, 4.9), (.5, -3.2), (12.4, -3.3), (12.5, 1.7), (5.6, 1.8), (5.7, 12.3), (-9.2, 12.5)]
    return {
        'o': [s.ring(hedge), s.ring(u), s.box(-93.3, -84.9, -36.4, -10.35)],
        'p': p,
        'v': 215,
        # the castle over its terraces, seen across the moat
        'g': ['.....#.....',
              '.....#.....',
              '.#########.',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '####...####',
              '#..#...#..#'],
    }
