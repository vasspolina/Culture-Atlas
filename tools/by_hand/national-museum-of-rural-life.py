"""National Museum of Rural Life, Kittochside, near East Kilbride: the exhibition building by Page and Park for National
Museums Scotland and the National Trust for Scotland, opened in 2001.

A long timber-clad and rendered shed under slate slopes. The roof is a ridge that runs once round the building and then winds
inwards like a spiral, with flat gutters between, and ends at a tall skylight. The north side opens in a deep glazed porch,
and beside it stands a free concrete slab as high as a farm silo.
Measured: the plan (OpenStreetMap, the walls corrected by up to 2 m) and all heights (Scottish Government open lidar, phase 5,
50 cm cells, above the yard in front of the porch, 132.35 m above sea): eaves 9.5, ridges 13.6, flats 10.7, skylight 19.4,
slab 22.5.
Seen: the east side, the porch from the north-east, both from several distances, and the whole from the air (Alamy).
Read off the photographs: where the porch starts and ends. Estimated: its depth, its three posts. The south and west sides are
known from above and from the air. The ground falls some 4.6 m to the west, where a lower storey shows; it is not drawn, nor is
the footbridge to the east door, which starts from a bank. Left out: roof windows, tractor, walls, the farm half a mile away.

`along` runs west along the porch side, to the right as one faces it; `out` runs north to the yard; metres.
"""


def draw(h):
    s = h.site(251, 55.775389, -4.221333)
    EAVES, FLAT, RIDGE = 9.5, 10.7, 13.6
    N, S, W, E = 341, 161, 251, 71                       # the ways a slope can fall

    def poly(pts, base, top, roof=0, shape='', falls=None):
        q = h.part(s.ring(pts), base, top, roof, shape)
        q[5] = falls
        return q

    def box(a0, a1, o0, o1, *more):
        return poly([(a0, o0), (a1, o0), (a1, o1), (a0, o1)], *more)

    def outer(pts, falls):
        return poly(pts, EAVES, RIDGE, RIDGE - EAVES, 'skillion', falls)

    def inner(pts, falls):
        return poly(pts, FLAT, RIDGE, RIDGE - FLAT, 'skillion', falls)

    a0, a1, o0, o1 = -41.1, 24.6, -19.1, 19.9
    p = [
        # The walls, set back behind the porch; the soffit over it, and its posts.
        box(a0, a1, o0, 15.9, 0, EAVES), box(a0, -38.4, 15.9, o1, 0, EAVES), box(-12.0, a1, 15.9, o1, 0, EAVES),
        box(-38.4, -12.0, 15.9, o1, 8.4, EAVES),
        # The flat gutters.
        box(-37.0, 20.0, -14.2, 15.3, EAVES, FLAT), box(-33.6, -29.4, o0, -14.2, EAVES, FLAT),
        # The outer slopes: east, north, west, south.
        outer([(a0, o0), (a0, o1), (-36.8, 15.3), (-36.8, o0)], E),
        outer([(a0, o1), (a1, o1), (19.6, 15.3), (-36.8, 15.3)], N),
        outer([(a1, o1), (a1, o0), (19.6, -14.2), (19.6, 15.3)], W),
        outer([(a1, o0), (-29.4, o0), (-27.0, -14.2), (19.6, -14.2)], S),
        # Their inner sides.
        inner([(-36.8, o0), (-36.8, 15.3), (-33.6, 12.2), (-33.6, o0)], W),
        inner([(-36.8, 15.3), (19.6, 15.3), (16.9, 12.2), (-33.6, 12.2)], S),
        inner([(19.6, 15.3), (19.6, -14.2), (16.9, -11.1), (16.9, 12.2)], E),
        inner([(19.6, -14.2), (-27.0, -14.2), (-24.0, -11.1), (16.9, -11.1)], N),
        # The ridge winding inwards.
        inner([(-29.4, o0), (-29.4, 8.4), (-27.0, 5.3), (-27.0, -14.2)], E),
        inner([(-27.0, -14.2), (-27.0, 5.3), (-24.0, 2.4), (-24.0, -11.1)], W),
        inner([(-29.4, 8.4), (12.7, 8.4), (9.6, 5.3), (-27.0, 5.3)], N),
        inner([(-27.0, 5.3), (9.6, 5.3), (6.8, 2.4), (-24.0, 2.4)], S),
        inner([(12.7, 8.4), (12.7, -7.7), (9.6, -4.7), (9.6, 5.3)], W),
        inner([(9.6, 5.3), (9.6, -4.7), (6.8, -1.6), (6.8, 2.4)], E),
        inner([(12.7, -7.7), (-12.0, -7.7), (-12.0, -4.7), (9.6, -4.7)], S),
        inner([(9.6, -4.7), (-12.0, -4.7), (-12.0, -1.6), (6.8, -1.6)], N),
        # The skylight, and the concrete slab in the yard.
        box(-18.7, -12.0, -6.8, -2.4, FLAT, 19.4, 4.6, 'skillion', W),
        box(-7.9, -6.8, 22.3, 27.4, 0, 22.5),
    ]
    p += [box(a - .15, a + .15, 19.4, 19.7, 0, 8.4) for a in (-31.8, -25.2, -18.6)]
    outline = [(a0, o0), (a1, o0), (a1, o1), (-6.8, o1), (-6.8, 27.4), (-7.9, 27.4), (-7.9, o1), (a0, o1)]
    mark = ['.........#.',
            '.........#.',
            '...#.....#.',
            '...##....#.',
            '.#######.#.',
            '########.#.',
            '###########',
            '#####.#.#.#',
            '#####.#.#.#',
            '#####.#.#.#']
    # From the drive on the north-east: the east wall, the porch and the slab.
    return {'o': [s.ring(outline)], 'p': p, 'v': 212, 'g': mark}
