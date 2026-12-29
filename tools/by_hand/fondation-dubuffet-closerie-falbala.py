"""Closerie Falbala, Fondation Dubuffet, Perigny-sur-Yerres: Jean Dubuffet's walled white garden of resin and sprayed concrete,
built 1970-1973 and covering 1,610 square metres, with the Villa Falbala in the middle.

A folded wall of tall ragged panels shuts in a white floor. The one way in is a gap at the west tip. The villa is a
lumpy white block, higher at the centre, with a lower shelf on its west side.

Sources: photographs from above the wall, at the way in and from inside (parisianavores.paris, irequireart.com, timeout.fr,
centre-europe.com, trip.arrowheadsabroad.com, marieclaire.fr, allposters.com); madparis.fr for the dates and the area; OpenStreetMap
for the outline and the path to the way in; IGN's aerial photograph and LiDAR HD. Measured, to about half a metre: the outline and the
villa (shelf 4.5 m, body 7 m, top 8 m above the floor). Estimated: the wall's heights, 4 to 6 m, from its shadow against the
villa's (the laser survey leaves the thin wall out), its thickness, and which panels are the taller ones. The painted lines are not drawn.

Frame: h.site(0, 48.693628, 2.548956), the middle of the garden: `along` runs north, `out` runs east, in metres.
"""
import math

RING = [(12.0, -27.8), (12.0, -24.1), (13.0, -23.6), (12.2, -22.5), (12.7, -20.8), (15.2, -20.0), (16.3, -18.8), (15.1, -16.5),
        (17.1, -15.9), (18.0, -16.7), (19.0, -16.1), (19.1, -15.2), (20.9, -15.4), (21.4, -17.0), (22.9, -16.7), (24.9, -13.7),
        (23.8, -12.6), (24.5, -11.7), (22.9, -11.6), (22.6, -10.1), (21.5, -9.8), (21.9, -8.1), (24.3, -7.8), (25.1, -6.2),
        (24.9, -5.2), (23.4, -5.6), (23.4, -4.3), (21.0, -2.0), (22.0, -1.3), (21.3, -0.5), (21.5, 0.8), (23.9, 3.6), (23.9, 4.9),
        (22.3, 6.4), (19.8, 5.9), (18.1, 6.0), (17.6, 7.6), (18.7, 8.4), (19.2, 9.6), (18.8, 10.9), (20.1, 11.5), (19.8, 12.7),
        (18.7, 12.8), (17.3, 15.3), (17.1, 16.6), (17.8, 17.2), (18.3, 19.2), (16.5, 20.9), (15.8, 20.1), (14.4, 21.4), (13.7, 23.0),
        (11.0, 23.2), (7.1, 21.8), (5.9, 24.1), (3.8, 24.3), (3.5, 23.0), (1.8, 22.5), (2.2, 20.9), (1.2, 21.1), (0.0, 22.5),
        (-2.0, 23.1), (-3.6, 22.9), (-4.5, 21.8), (-6.4, 23.5), (-11.8, 19.8), (-11.2, 17.2), (-13.0, 15.7), (-14.6, 15.0),
        (-16.8, 15.5), (-16.3, 16.5), (-18.8, 17.7), (-21.3, 17.1), (-22.4, 14.9), (-22.6, 13.3), (-24.6, 10.4), (-23.0, 9.4),
        (-25.1, 8.7), (-23.0, 6.6), (-22.1, 4.2), (-20.7, 4.5), (-18.8, 3.3), (-18.0, -0.7), (-15.4, -6.2), (-13.3, -8.0),
        (-12.0, -5.9), (-11.2, -6.2), (-10.9, -10.8), (-13.2, -10.0), (-11.1, -12.2), (-11.2, -15.1), (-9.8, -15.8), (-7.3, -15.7),
        (-6.6, -14.5), (-3.6, -15.3), (-1.8, -16.6), (-1.1, -18.8), (1.8, -23.9), (4.3, -25.3), (6.6, -27.4), (7.7, -28.7),
        (9.1, -27.3)]
HEIGHTS = [6.0, 4.8, 5.4, 4.4, 5.0, 4.2, 5.2]      # panel tops, repeated along the wall


def draw(h):
    s = h.site(0, 48.693628, 2.548956)
    P = h.part
    r = s.ring

    def panel(a, c):      # a slab 0.8 m thick inside the line from a to c, a little over-long so the slabs meet
        d = math.hypot(c[0] - a[0], c[1] - a[1])
        u = ((c[0] - a[0]) / d, (c[1] - a[1]) / d)
        n = (-u[1] * -0.8, u[0] * -0.8)
        if sum(q[0] * w[1] - w[0] * q[1] for q, w in zip(RING, RING[1:] + RING[:1])) > 0:
            n = (-n[0], -n[1])
        e = 0.15
        a, c = (a[0] - u[0] * e, a[1] - u[1] * e), (c[0] + u[0] * e, c[1] + u[1] * e)
        return r([a, c, (c[0] + n[0], c[1] + n[1]), (a[0] + n[0], a[1] + n[1])])

    # villa: shelf, body, cap
    p = [
        P(r(RING), 0, 0.3),
        P(r([(-7.8, -1.0), (-6.5, -4.2), (-2.5, -6.0), (1.0, -8.0), (4.6, -8.2), (5.4, -5.0), (7.2, -3.6), (5.6, -0.5), (0, 1.0)]), 0.3, 4.8),
        P(r([(-9.2, 2.2), (-7.6, -0.6), (-3.8, -2.0), (0.4, -3.6), (5.2, -3.2), (6.0, 0.2), (8.0, 1.6), (6.4, 4.2), (3.6, 6.2), (0.8, 7.4),
              (-2.0, 10.0), (-6.2, 9.4), (-7.0, 4.6)]), 0.3, 7.0),
        P(r([(-3.6, 0.2), (0.2, -2.0), (3.6, -0.6), (4.2, 2.4), (0.6, 4.4), (-2.8, 3.8)]), 7.0, 8.0),
    ]
    for i in range(len(RING) - 1):      # the side left out, between the last corner and the first, is the way in
        if math.dist(RING[i], RING[i + 1]) < 0.9 and i:
            t = HEIGHTS[(i // 2) % 7] - 0.4
        else:
            t = HEIGHTS[(i // 2) % 7]
        p.append(P(panel(RING[i], RING[i + 1]), 0.3, 6.4 if i in (0, len(RING) - 3, len(RING) - 2) else t))
    return {
        'o': [r(RING)],
        'p': p,
        'v': 70,
        'g': [
            '....####...',
            '...#...##..',
            '..##.#.#.#.',
            '..#.##.#.#.',
            '..#.#.##.#.',
            '#.########.',
            '##.#.##..##',
            '#.##.#...##',
            '#.#.##...##',
            '####.#...##',
        ],
    }
