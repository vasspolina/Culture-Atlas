"""St Paul's Abbey in the Lavant valley (Stift St. Paul im Lavanttal), Benedictine; the museum is in the abbey's ranges.

The Romanesque church with two west towers and a transept, the cloister on its north side, and the long ranges that close
the hilltop on three sides, with a tower on the north-west corner. Measured, from Austria's open 1 m laser surface model
(BEV, ALS DSM 2023), counted from 405 m, about the foot of the outer walls: ridges of the ranges 25, nave 29.1, church towers
39.8 and corner tower 35.6 in the model (their tips drawn 1.5 m higher), low wing in the east court 12.3. Plan: OpenStreetMap's
outlines, which fit the same model. The hilltop inside the walls lies 4 to 7 m above that level and is drawn as one flat
terrace; outside the hill falls away further on the west, which a flat map cannot show. From photographs (heute.at,
kaernten.orf.at, tourispo.ch): where the tower walls end, the gables on the south tower, the apses; these are estimates.
The gatehouse range at the foot of the hill, the gardens and the school are left out, and so are the arcades.
`along` runs east with the church, `out` south.
"""
import math


def draw(h):
    B = 99.2
    s = h.site(B, 46.70059, 14.873088)
    p = []

    def add(pts, *r):
        p.append(h.part(s.ring(pts), *r))

    def box(a0, a1, o0, o1, *r):
        p.append(h.part(s.box(a0, a1, o0, o1), *r))

    def plane(pts, base, top, drop, a, o):
        """A sloping roof piece: `top` at its high side, falling by `drop` toward (a, o)."""
        q = h.part(s.ring(pts), base, top, drop, 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)

    # The terrace inside the walls, and the higher cloister garth.
    terrace = [(-51, -23), (52, -23), (52, 27), (28, 33), (0, 34), (-12, 38), (-38.4, 46), (-51, 46)]
    add(terrace, 0, 4.8)
    box(-20.5, -5.5, -21.7, -11.8, 4.8, 7.5)
    # The outer ranges: west with its south block, north, east.
    add([(-66.7, -39.3), (-50.7, -39.3), (-50.7, 43.5), (-38.4, 43.5), (-38.4, 62.3), (-66.7, 62.3)], 0, 16.1)
    add([(-60, -39.4), (69.2, -37.3), (69.2, -22), (-60, -22.4)], 0, 16.1)
    box(51.9, 69.2, -30, 25, 0, 16.1)
    for a0, a1, o0, o1 in ((-67.7, -50.1, -39.5, 62.7), (-67.7, -37.6, 43, 62.7), (-67.7, 70, -39.4, -21.3), (51.3, 70, -38.4, 25.7)):
        box(a0, a1, o0, o1, 16.1, 25.1, 9, 'hipped')
    # The corner tower.
    add([(-70.1, -39.1), (-67.9, -44.5), (-61.9, -44.5), (-59.8, -41.3), (-59.8, -37.5), (-62.5, -34.5), (-67.5, -34.5)], 0, 37, 9.4, 'pyramidal')
    # Wings on either side of the cloister, the chapel on the east one, the walk along the church.
    box(-31.5, -20.5, -25, -7.6, 0, 17.2)
    box(-32.4, -20.5, -27, -7, 17.2, 24.6, 7.4, 'gabled')
    box(-5.5, 10.8, -25, -12, 0, 15.6)
    plane([(-5.6, -28), (6.3, -28), (6.3, -12.5), (-5.6, -12.5)], 15.6, 25.2, 9.6, -1, 0)
    plane([(6.3, -28), (11.3, -28), (11.3, -12.5), (6.3, -12.5)], 15.6, 25.2, 6.4, 1, 0)
    add([(10.8, -21), (20.8, -20.9), (23, -18.6), (23, -14.8), (20.8, -12.8), (10.8, -12.8)], 0, 21.2, 4.2, 'hipped')
    # The church: aisles, nave, transept, choir with its three apses.
    box(-28.6, 0, -11.8, -2.7, 0, 14.4)
    plane([(-28.6, -11.8), (0, -11.8), (0, -2.7), (-28.6, -2.7)], 14.4, 18, 3.4, 0, -1)
    box(-28.6, 0, 7.8, 12.3, 0, 14.2)
    plane([(-28.6, 7.8), (0, 7.8), (0, 12.5), (-28.6, 12.5)], 14.2, 19.2, 5, 0, 1)
    box(-33.8, 0, -2.7, 7.8, 0, 22)
    box(-27, 6, -3, 8.2, 22, 29.1, 7.1, 'gabled')
    plane([(-33.9, -3), (-27, -3), (-27, 8.2), (-33.9, 8.2)], 22, 28.4, 6.4, -1, 0)
    q = h.part(s.box(-.2, 11.4, -13, 16.1), 0, 29.5, 9.7, 'gabled')
    p.append(q)
    q = h.part(s.box(5.6, 17.9, -2.4, 8.8), 0, 29.3, 7.2, 'gabled')
    q[5] = B - 90
    p.append(q)
    for a, o, r, eave, top in ((17.8, 3.3, 4, 14.5, 21), (11.2, 12.2, 2.5, 11, 15), (11.2, -5.6, 2.5, 11, 15)):
        p.append(h.part(s.arc(a, o, 0.01, r, -90, 90, 10), 0, eave))
        for k in range(4):
            p.append(h.part(s.arc(a, o, 0.01, r * (1 - k / 4), -90, 90, 10), eave + (top - eave) * k / 4, eave + (top - eave) * (k + 1) / 4))
    # The two west towers; the south one has a gable on each side.
    for o0, o1 in ((-7.9, -2.4), (7.2, 12.7)):
        box(-34.4, -28.7, o0, o1, 0, 29.4)
        box(-34.6, -28.5, o0 - .2, o1 + .2, 29.4, 41.3, 11.9, 'pyramidal')
    for d in (0, 90):
        q = h.part(s.box(-34.4, -28.7, 7.2, 12.7), 29.4, 33, 3.6, 'gabled')
        q[5] = (B + d) % 360
        p.append(q)
    # The low wing in the east court.
    box(24.2, 52, -2.1, 9.8, 0, 12.3, 3.6, 'hipped')
    o = [s.ring([(-70.1, -39.1), (-67.9, -44.5), (-61.9, -44.5), (-59.8, -41.3), (-59.8, -39.4), (69.2, -37.3), (69.2, 25), (52, 25), (52, 27), (28, 33),
                 (0, 34), (-12, 38), (-38.4, 46), (-38.4, 62.3), (-66.7, 62.3), (-66.7, -34.5)])]
    mark = ['..#...#....',
            '..#...#....',
            '.###.###...',
            '.###.###...',
            '.#.#.#.#...',
            '.###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#']
    mark[5] = '.##########'
    # From the south-west: the open side of the hilltop, with the church and its towers between the ranges.
    return {'o': o, 'p': p, 'v': 25, 'g': mark}
