"""Serlachius Museum Gösta, Joenniemi, Mänttä: the Joenniemi manor (1935, built for Gösta Serlachius) and the timber
pavilion beside it (MX_SI with Huttunen-Lipasti-Pakkanen, competition 2011, opened June 2014), joined by a glazed
corridor. The record names two sites; its pin stands on this one, at the corridor between manor and pavilion. The other
site, Gustaf (the old G. A. Serlachius head office in the town centre), is not drawn here.

The manor is a red-brick house of two storeys over a raised ground floor under a high hipped roof of green copper with
dormers and tall chimneys, with a low west wing. The pavilion is a long building of glulam frames and vertical timber
boarding, broken into fragments down the slope towards Lake Melasjärvi: a north block with the entrance canopy, a low
flat-roofed middle block, and the large south block on the lake. Its roofs slope down towards the middle of the
building (so the middle stays out of the manor's sight lines) and rise at the two ends.

Sources: OpenStreetMap (ways 835471536 Joenniemen kartano, 835471537 the corridor, 835471538 Gösta-paviljonki), whose
outlines match recent satellite imagery and are used as they are, split into the pavilion's blocks where the imagery
shows the roof breaks; three photographs published by ArchDaily (the entrance canopy beside the manor, the corridor,
the west side among trees). Published: the pavilion 135 m long and 17 m high at its highest point, 5,700 m2 gross.
Estimated from the photographs: the north block's wall 7 m at the corridor rising to 11.5 m at the canopy end, the
middle block 6 m, the south block rising from 7 m to 17 m at the lake end (the published height, read as the lake
front), the slopes drawn as steps; the manor's eaves 9.5 m and ridge 16.5 m, its chimneys 19 m, the west wing 6 m,
the corridor 4 m.

`along` runs north and `out` runs east, in metres from the pin; the manor lies at out = 14 to 55, the pavilion at
out = -22 to 7, from along = 30 (the canopy end) to -104 (the lake end).
"""

PAV_A = [(-12.4, 25.4), (7.0, 30.1), (5.9, -5.2), (5.8, -8.3), (3.9, -9.1), (-2.7, -12.6), (-13.8, -16.9),
         (-13.5, -7.9)]
PAV_LINK = [(3.9, -9.1), (1.9, -21.7), (-6.4, -21.1), (-2.7, -12.6)]
PAV_B = [(1.9, -21.7), (6.3, -22.4), (6.0, -44.0), (-4.6, -39.1), (-9.9, -41.6), (-15.9, -33.4), (-14.9, -21.2),
         (-6.4, -21.1)]
PAV_C = [(-4.6, -39.1), (-1.5, -49.5), (5.8, -55.6), (4.3, -104.1), (-22.3, -100.6), (-19.3, -73.3), (-7.9, -73.0),
         (-7.7, -67.6), (-19.0, -66.7), (-17.4, -47.0), (-9.9, -41.6)]
PAVILION = [(-12.4, 25.4), (7.0, 30.1), (6.3, 8.0), (6.3, 6.9), (5.9, -5.2), (5.8, -8.3), (3.9, -9.1), (1.9, -21.7),
            (6.3, -22.4), (6.0, -44.0), (-4.6, -39.1), (-1.5, -49.5), (5.8, -55.6), (4.3, -104.1), (-22.3, -100.6),
            (-19.3, -73.3), (-7.9, -73.0), (-7.7, -67.6), (-19.0, -66.7), (-17.4, -47.0), (-9.9, -41.6),
            (-15.9, -33.4), (-14.9, -21.2), (-6.4, -21.1), (-2.7, -12.6), (-13.8, -16.9), (-13.5, -7.9)]
MANOR = [(25.3, 2.4), (55.1, 2.6), (55.2, -13.3), (26.5, -13.5), (26.5, -16.4), (14.3, -16.5), (14.3, -9.3),
         (25.3, -9.2)]
CORRIDOR = [(5.9, -5.2), (25.3, 2.4), (25.3, -0.4), (14.4, -4.8), (5.8, -8.3)]


def band(poly, n0, n1):
    """The piece of a polygon (east, north) between two norths."""
    def clip(pts, keep, cross):
        out = []
        for i, p in enumerate(pts):
            q = pts[i - 1]
            if keep(p):
                if not keep(q):
                    out.append(cross(q, p))
                out.append(p)
            elif keep(q):
                out.append(cross(q, p))
        return out

    def at(n):
        return lambda a, b: (a[0] + (b[0] - a[0]) * (n - a[1]) / (b[1] - a[1]), n)
    pts = clip(poly, lambda p: p[1] >= n0, at(n0))
    return clip(pts, lambda p: p[1] <= n1, at(n1)) if pts else []


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):              # (east, north) -> ring
        return s.ring([(n, e) for e, n in pts])

    p = []
    # Pavilion, north block: rising from the corridor to the canopy end, in steps.
    lo, hi, n_lo, n_hi, k = 7.0, 11.5, -17.0, 30.1, 6
    for i in range(k):
        a, b = n_lo + (n_hi - n_lo) * i / k, n_lo + (n_hi - n_lo) * (i + 1) / k
        piece = band(PAV_A, a, b)
        if len(piece) >= 3:
            p.append(part(ring(piece), 0, round(lo + (hi - lo) * (i + 0.5) / k, 1)))
    p.append(part(ring(PAV_LINK), 0, 5.0))
    p.append(part(ring(PAV_B), 0, 6.0))
    # South block: rising from the middle to the lake front, in steps.
    lo, hi, n_hi, n_lo, k = 7.0, 17.0, -39.1, -104.1, 8
    for i in range(k):
        b, a = n_hi - (n_hi - n_lo) * i / k, n_hi - (n_hi - n_lo) * (i + 1) / k
        piece = band(PAV_C, a, b)
        if len(piece) >= 3:
            p.append(part(ring(piece), 0, round(lo + (hi - lo) * (i + 1) / k, 1)))
    # The glazed corridor to the manor.
    p.append(part(ring(CORRIDOR), 0, 4.0))
    # Manor: main block under a hipped copper roof, the low west wing, chimneys.
    p.append(part(ring([(25.3, 2.4), (55.1, 2.6), (55.2, -13.3), (25.3, -13.5)]), 0, 16.5, 7.0, 'hipped'))
    p.append(part(ring([(14.3, -9.3), (25.4, -9.2), (25.4, -16.4), (14.3, -16.5)]), 0, 6.0, 2.0, 'hipped'))
    for e, n in ((31.0, -5.5), (49.5, -5.5)):
        p.append(part(ring([(e - 1, n - 1), (e + 1, n - 1), (e + 1, n + 1), (e - 1, n + 1)]), 14.0, 19.0))

    return {
        'o': [ring(PAVILION), ring(MANOR), ring(CORRIDOR)],
        'p': p,
        'v': 320,
        'g': [
            "..#...#....",
            ".#######...",
            "#########..",
            "#.#.#.#.###",
            "#########.#",
            "#.#.#.#.#.#",
            "###########",
        ],
    }
