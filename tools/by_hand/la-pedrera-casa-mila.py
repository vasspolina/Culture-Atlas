"""La Pedrera (Casa Mila), Passeig de Gracia 92 / Carrer de Provenca 261-265, Barcelona (Antoni Gaudi, 1906 to 1912).

OpenStreetMap outlines the house well (relation 8974896, "Casa Mila", height 26, nine levels): the corner plot with
its undulating front round the chamfer, the two party walls and the two courtyards, the round one off the Passeig and
the oval one off Provenca; World Imagery of the roof agrees with it, and shows a third, small light well between the
courts, the white crest that runs round the street fronts and the stair exits standing on the terrace. Its parts stand
at storey counts, so the building is drawn here instead, from the views of the chamfer (Wikimedia Commons, "Casa Mila -
Barcelona, Spain - Jan 2007.jpg" and "Casa Mila, general view.jpg") and the published facts (Wikipedia): nine levels
(basement, ground floor, mezzanine, main floor, four upper floors and the attic under 270 catenary arches), a front of
six storeys with the top floor and the attic set back behind it, 1,323 m2 a floor, six stair exits and 28 chimneys on
the terrace. No height is published but OpenStreetMap's 26 m; the rest is estimated from the photographs by counting
storeys: the stone front to about 21.5 m, its wavy crest to 24 m, the set-back floor to 25.5 m, the white-tiled attic
hump to 27.5 m, and the stair towers to 30-33 m (the tallest, with the four-armed cross, on the Provenca side of the
corner). The crest's waves and the towers' places are drawn as seen, not measured.

Positions are metres east and north of the pin (the frame's `along` runs north, `out` east); the pin lies on the
roof, north of the round court. The chamfer faces south onto the crossing; the Provenca front runs north-east from it,
the Passeig de Gracia front west-north-west.
"""
import math

# The ground, as OpenStreetMap outlines it: from the NW party wall's street end (on the Passeig) round the party walls,
# then down the Provenca front, round the chamfer and up the Passeig front. Street front: points 13 to 99.
OUTLINE = [(-16.5, -4.0), (0.8, 12.2), (1.5, 10.9), (1.8, 8.8), (2.5, 8.2), (3.3, 8.2), (5.8, 10.6), (8.4, 12.0),
           (10.6, 15.6), (16.0, 19.7), (18.7, 22.4), (20.0, 24.9), (21.5, 26.2), (41.9, 5.7), (40.8, 5.0), (40.7, 4.2),
           (39.0, 3.7), (38.8, 3.0), (38.0, 2.4), (37.9, 1.4), (36.6, 1.1), (36.3, 0.6), (34.7, -0.6), (34.5, -1.9),
           (33.1, -2.3), (32.1, -3.2), (32.1, -4.0), (31.2, -4.3), (30.6, -5.6), (30.6, -6.6), (29.3, -6.6),
           (28.1, -7.6), (27.3, -8.7), (27.5, -9.5), (26.7, -9.6), (26.6, -8.8), (25.5, -8.3), (23.0, -10.9),
           (23.0, -12.0), (23.8, -12.0), (24.1, -12.5), (22.2, -13.4), (21.4, -14.1), (21.4, -14.9), (20.4, -15.3),
           (19.2, -16.5), (19.3, -17.3), (18.2, -17.3), (17.0, -18.4), (17.0, -18.9), (16.3, -18.9), (14.8, -20.1),
           (15.3, -21.3), (15.0, -21.8), (14.3, -22.0), (13.1, -23.2), (13.2, -23.8), (11.6, -24.9), (11.6, -25.6),
           (9.4, -25.6), (8.9, -26.3), (8.0, -25.5), (6.0, -25.2), (4.8, -25.4), (4.1, -25.9), (3.6, -25.8),
           (3.4, -25.0), (3.8, -24.2), (3.3, -23.0), (-0.6, -23.3), (-1.2, -24.0), (-0.7, -25.6), (-1.2, -26.2),
           (-1.7, -25.9), (-1.9, -24.8), (-5.0, -24.7), (-5.7, -25.3), (-6.3, -24.7), (-8.4, -25.4), (-8.9, -25.2),
           (-8.9, -24.4), (-9.5, -23.3), (-10.1, -23.2), (-10.2, -22.6), (-10.9, -21.8), (-11.6, -21.8),
           (-11.6, -21.2), (-13.2, -19.5), (-13.9, -19.3), (-15.9, -16.0), (-18.4, -13.4), (-19.3, -12.8),
           (-19.9, -12.9), (-20.0, -12.1), (-20.7, -11.4), (-21.2, -11.5), (-21.2, -10.8), (-22.0, -10.5),
           (-22.1, -9.9), (-22.6, -9.6)]
# The street front above the ground floor, on a plainer line than the ground's (no door recesses, no balcony bumps):
# from the NE party wall down Provenca, round the chamfer and up the Passeig to the NW party wall.
FRONT = [(41.9, 5.7), (32.1, -3.2), (24.1, -12.5), (14.8, -20.1), (11.6, -25.0), (3.6, -25.8), (-1.5, -25.5),
         (-8.9, -25.0), (-15.9, -16.0), (-22.6, -9.6)]
# The oval court off Provenca and the round court off the Passeig (OpenStreetMap), and the small light well between
# them (from the aerial view).
COURT_B = [(20.4, -2.4), (20.4, -0.6), (22.6, 1.3), (24.2, 3.6), (26.1, 3.6), (27.1, 6.1), (27.1, 8.3), (24.0, 11.1),
           (20.9, 10.5), (19.9, 9.8), (14.2, 4.0), (12.5, 1.0), (12.4, -1.1), (13.6, -3.0), (17.5, -4.0)]
COURT_A = [(-7.4, -10.5), (-1.9, -11.4), (0.6, -12.4), (3.3, -10.4), (3.4, -9.7), (2.8, -7.6), (1.9, -5.9),
           (-0.3, -4.3), (-1.5, -4.0), (-4.7, -5.0), (-6.2, -6.1), (-7.3, -8.5)]
WELL = [(7.2 + 2.3 * math.cos(2 * math.pi * i / 16), -1.0 + 2.6 * math.sin(2 * math.pi * i / 16)) for i in range(16)]


def inset(ring, dist):
    """Move each edge of a ring (clockwise, as OUTLINE is) inwards by its own distance; corners where moved edges meet."""
    n = len(ring)
    lines = []
    for i in range(n):
        (x0, y0), (x1, y1) = ring[i], ring[(i + 1) % n]
        L = math.hypot(x1 - x0, y1 - y0)
        nx, ny = (y1 - y0) / L, -(x1 - x0) / L       # right of the edge = inside of a clockwise ring
        lines.append(((x0 + nx * dist[i], y0 + ny * dist[i]), (x1 - x0, y1 - y0)))
    out = []
    for i in range(n):
        (p, u), (q, w) = lines[i - 1], lines[i]
        den = u[0] * w[1] - u[1] * w[0]
        if abs(den) < 1e-6 * math.hypot(*u) * math.hypot(*w):
            out.append(q)
            continue
        t = ((q[0] - p[0]) * w[1] - (q[1] - p[1]) * w[0]) / den
        out.append((p[0] + u[0] * t, p[1] + u[1] * t))
    return out


def grow(ring, by):
    """A court's ring widened by `by` metres, from its middle."""
    cx, cy = sum(x for x, _ in ring) / len(ring), sum(y for _, y in ring) / len(ring)
    return [(cx + (x - cx) * (1 + by / math.hypot(x - cx, y - cy)), cy + (y - cy) * (1 + by / math.hypot(x - cx, y - cy)))
            for x, y in ring]


def draw(h):
    s = h.site(0, 41.3954, 2.161762)
    part = h.part

    def ring(pts):
        r = [s.at(n, e) for e, n in pts]
        return r + [r[0]]

    def body(outer, holes, base, top, roof=0, shape=''):
        return [[ring(outer)] + [ring(c) for c in holes], base, top, roof, shape, None, 0]

    p = []
    # The house to the top of the stone front's troughs, with its two courts and the light well open to the sky.
    p.append(body(OUTLINE, [COURT_B, COURT_A, WELL], 0, 21.5))

    # The upper storeys on a plainer line: the street front smoothed, the party walls kept straight.
    plain = [OUTLINE[0], OUTLINE[12]] + FRONT                  # party walls: (-16.5,-4) .. (21.5,26.2) .. (41.9,5.7)
    party = {0, 1}                                             # edges 0 and 1 run along the neighbours; the last
    nparty = len(plain) - 1                                    # edge (-22.6,-9.6) -> (-16.5,-4) does too
    def setback(d):
        return inset(plain, [0.0 if (i in party or i == nparty) else d for i in range(len(plain))])

    # The crest: the stone front rising and falling above the troughs, in pieces along the street, 2.5 m deep.
    crest = setback(2.5)
    wave = [1.2, 2.4, 1.0, 2.0, 0.8, 1.8, 2.5, 1.4, 2.2, 0.9, 1.9, 1.1, 2.3, 1.0, 1.7]
    k = 0
    for i in range(2, len(plain) - 1):
        o0, o1, i0, i1 = plain[i], plain[i + 1], crest[i], crest[i + 1]
        n = max(1, round(math.hypot(o1[0] - o0[0], o1[1] - o0[1]) / 5.0))
        def at(p, q, t):
            return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
        for j in range(n):
            t0, t1 = j / n, (j + 1) / n
            p.append(body([at(o0, o1, t0), at(o0, o1, t1), at(i0, i1, t1), at(i0, i1, t0)], [], 21.5,
                          round(21.5 + wave[k % len(wave)], 1)))
            k += 1

    # The set-back top floor behind the crest, and the attic's white-tiled hump over the catenary arches.
    p.append(body(setback(2.5), [grow(COURT_B, 1.0), grow(COURT_A, 1.0), grow(WELL, 0.6)], 21.5, 25.5))
    p.append(body(setback(5.0), [grow(COURT_B, 2.5), grow(COURT_A, 2.5), grow(WELL, 1.6)], 25.5, 26.7))
    p.append(body(setback(6.5), [grow(COURT_B, 3.5), grow(COURT_A, 3.5), grow(WELL, 2.4)], 26.7, 27.5))

    # The six stair exits, swelling towers with tiled or stone caps; the tallest, on the Provenca side of the corner,
    # carries the four-armed cross.
    def tower(e, n, r, top, cap):
        p.append(part(s.circle(n, e, r, 20), 25.5, top - cap - 1.0))
        p.append(part(s.circle(n, e, r * 0.85, 20), top - cap - 1.0, top - 0.8, cap, 'dome'))
        p.append(part(s.circle(n, e, 0.45, 8), top - 1.0, top))
    tower(16.7, -9.8, 2.6, 33.0, 2.2)
    tower(-12.6, -10.2, 2.1, 30.8, 1.8)
    tower(33.0, 6.0, 2.0, 30.5, 1.6)
    tower(0.4, 1.8, 2.0, 30.0, 1.6)
    tower(9.5, 7.5, 1.9, 29.8, 1.5)
    tower(29.0, 15.0, 1.9, 29.8, 1.5)
    # The chimney groups, the "warriors": clustered stacks on the terrace, the twin one over the chamfer in front.
    for e, n, top in ((3.4, -18.0, 30.0), (5.6, -17.6, 30.0), (-5.0, -15.5, 29.4), (24.0, -6.5, 29.2), (9.0, -11.5, 29.0),
                      (25.0, 14.5, 29.0), (-8.0, -1.0, 28.8), (11.5, 13.5, 28.8)):
        p.append(part(s.circle(n, e, 0.9, 12), 26.0, top - 1.0))
        p.append(part(s.circle(n, e, 1.1, 12), top - 1.0, top, 0.8, 'dome'))

    o = [ring(OUTLINE), ring(COURT_B), ring(COURT_A)]
    # Its mark: the chamfer's front, wavy floors over the ground arcade, the attic hump and the cross tower.
    mark = ['.......#...',
            '..#...###..',
            '.###.#####.',
            '.#########.',
            '###########',
            '#.##.#.##.#',
            '###########',
            '##.#.##.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from the crossing of the Passeig and Provenca: the camera looks north at the chamfer.
    return {'o': o, 'p': p, 'v': 5, 'g': mark}
