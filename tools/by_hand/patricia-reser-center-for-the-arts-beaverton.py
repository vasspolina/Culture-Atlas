"""Patricia Reser Center for the Arts, Beaverton (Opsis Architecture, opened 2022): a theatre with galleries by a creek.

Two-storey street front of three framed bays, the last a corner pavilion whose upper floor hangs over the glass below; a
glazed lobby on the creek side; behind them the five-sided stone block of the theatre and the taller stage house. The
garage that stands against its west wall is a separate building and is left out.

Plan: OpenStreetMap's outline (way 1027654720), with the roofs read from the aerial.
Heights: no laser scan is newer than the building. Solved from three street photographs by the architects' photographer,
whose cameras were fixed on the plan and on eye level: stage house 18.5 m (17 to 20), theatre block 13 m (12.8 to 13.1),
lobby roof 9 m (8.7 to 9.2), corner pavilion 10.8 m (10.5 to 12.6), entrance bay 9 m, west bay 8.5 m, upper floor 4.2 m.
The low strip on the north-west and the depth of the recesses are estimates; the north wing is taken level with the
lobby, as it looks in the view across the creek.

`along` runs east, `out` runs south, from a point on the theatre block.
"""


def draw(h):
    s = h.site(90, 45.491305, -122.807177)
    P = []

    def add(pts, lo, hi):
        P.append(h.part(s.ring(pts), lo, hi))

    def bay(a, b, top, depth, low):
        """A framed bay on the street from a to b: lower wall set back, a deep frame above with its glass behind."""
        def at(t, d):
            return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t - d)
        w = .5 / abs(b[0] - a[0])
        add([at(.06, low), at(.94, low), at(.94, depth + 3), at(.06, depth + 3)], 0, 4.0)
        add([at(0, 0), at(1, 0), at(1, depth + 3), at(0, depth + 3)], 4.0, 4.6)
        add([at(w, depth), at(1 - w, depth), at(1 - w, depth + 3), at(w, depth + 3)], 4.6, top - .7)
        add([at(0, 0), at(w, 0), at(w, depth + 3), at(0, depth + 3)], 4.6, top - .7)
        add([at(1 - w, 0), at(1, 0), at(1, depth + 3), at(1 - w, depth + 3)], 4.6, top - .7)
        add([at(0, 0), at(1, 0), at(1, depth + 3), at(0, depth + 3)], top - .7, top)
        return at

    # low body round the theatre, the north wing, the strip by the garage
    add([(-23.8, -16.9), (10, -20), (10, 12), (-8.4, 14.5), (-23.8, 17.2)], 0, 8.5)
    add([(-16.9, -33.3), (10.4, -31.6), (9.9, -20), (-16.9, -18)], 0, 9.0)
    add([(-24.6, -27.2), (-16.9, -26.8), (-16.9, -16.9), (-23.9, -16.9)], 0, 5.0)
    # theatre and stage house
    add([(-13.2, -18), (10.3, -16.3), (13.6, -5), (8.5, 6.3), (-13.2, 6.3)], 0, 13.0)
    add([(-21.5, -18.2), (-13.2, -17.8), (-13.2, 6.8), (-21.5, 6.8)], 0, 18.5)
    # lobby: glass wall under an overhanging roof
    add([(9.9, -23.6), (19.0, -23.0), (27.4, 4.5), (27.4, 12), (9.9, 12)], 0, 8.4)
    add([(9.9, -24.4), (20.9, -24.6), (29.4, 3.3), (27.4, 12), (9.9, 12)], 8.4, 9.0)
    # street front
    bay((-24.3, 21.0), (-8.5, 17.9), 8.5, 1.5, 1.2)
    add([(-8.5, 15.9), (-1.9, 14.9), (-1.9, 10), (-8.5, 10)], 0, 8.0)
    at = bay((-1.9, 16.8), (24.7, 15.6), 9.0, 3.2, 3.2)
    add([at(.55, .8), at(.96, .8), at(.96, 3.3), at(.55, 3.3)], 4.6, 8.3)
    # corner pavilion: the upper floor hangs over the glass, its roof over the glass of the east side
    add([(24.7, 15.4), (31.5, 15.4), (31.5, 13.9), (40.9, 13.7), (37.6, 4.7), (27.4, 4.0), (24.7, 8)], 0, 4.2)
    add([(24.7, 15.4), (43.4, 15.4), (39.6, 4.4), (27.4, 3.3), (24.7, 8)], 4.2, 4.9)
    add([(24.7, 15.4), (42.0, 15.4), (38.3, 5.0), (27.4, 4.0), (24.7, 8)], 4.9, 10.1)
    add([(42.0, 15.4), (43.4, 15.4), (43.25, 14.9), (41.8, 14.9)], 4.9, 10.1)
    add([(24.7, 15.4), (43.4, 15.4), (39.6, 3.9), (27.4, 3.0), (24.7, 8)], 10.1, 10.8)

    o = [s.ring([(-23.7, -16.7), (-24.5, -27.4), (-17.4, -26.9), (-16.9, -33.5), (10.4, -31.6), (9.9, -24.4), (20.9, -24.6),
                 (29.2, 3.3), (39.6, 4), (43.4, 15.4), (24.7, 15.6), (-1.9, 16.8), (-1.9, 14.9), (-8.5, 15.9), (-8.5, 17.9),
                 (-24.3, 21.0), (-23.8, 10.4)])]
    return {'o': o, 'p': P, 'v': 300,
            'g': ['.###.......', '.######....', '.######....', '.##########', '.#######..#', '######.#..#',
                  '#..########', '#..#.#.#.#.', '####.###.#.']}
