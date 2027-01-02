"""Takahashi City Nariwa Museum, by Tadao Ando (1994): a square concrete block and a long wing under one level roof, cut by a
slanting wall that runs out over the pond, with a ramp along it to the entrance.

Plan: the architect's second-floor plan (architecture-history.org), scaled and placed on the aerial picture of Japan's mapping
agency (20 pixels a metre both ways). OpenStreetMap's outline is the walled site, not the building, and is not used.
Heights are solved from four photographs together against the plan (okayamastyle.com, kimama218.jp, note.com, yamagiwa.co.jp),
all to within a few pixels, good to about .3 m: roofs, west wall and the frame on the pond 10.65 m, the walls of the inner
court 11.7 m, the slanting wall 9 m, the underside of the long wing's roof 9.3 m, the south terrace 4.4 m, the ramp from
5.5 m down to 2.8 m at its corner. The architect's axonometric drawing has the same steps between these levels. Zero is the
pond, which lies just under the paving.
Estimated: the north terrace (5.7 m, from the ten steps down to the south one) and the low rooms on the north (3.1 m, read
against the east wall in a photograph). Garden walls and the weirs in the pond are left out.
`along` runs east-north-east (77 degrees), `out` runs south-south-east to the pond and the hill.
"""


def draw(h):
    s = h.site(77, 34.780728, 133.536660)
    ROOF, COURT, WALL = 10.65, 11.7, 9
    cut = lambda a: -4.2 + .393 * (a + 23.25)      # the slanting wall's north face, in plan
    p = []
    def box(a0, a1, o0, o1, low, top):
        p.append(h.part(s.box(a0, a1, o0, o1), low, top))
    def steps(edge, line, low, high):
        """A solid flight, falling from `line` to `edge`."""
        q = s.slope(edge, line, low, high)
        q[1] = 0
        p.append(q)
    def ramp(edge, line, low, high, n):
        """A sloping slab in n lengths, each about .4 m thick."""
        at = lambda k, j: tuple(edge[j][c] + (line[j][c] - edge[j][c]) * k / n for c in (0, 1))
        for k in range(n):
            a, b = low + (high - low) * k / n, low + (high - low) * (k + 1) / n
            q = s.slope([at(k, 0), at(k, 1)], [at(k + 1, 0), at(k + 1, 1)], round(a, 2), round(b, 2))
            q[1] = max(0, round(a - .4, 2))
            p.append(q)
    # The square block, the room in the corner of the inner court, and the long wing with its roof over the water.
    p.append(h.part(s.ring([(-14.9, -15), (9.5, -15), (9.5, -2.2), (34.9, -2.2), (34.9, 5.8), (14.75, 5.8), (14.75, 13.6),
                            (-6.9, 13.6), (-6.9, cut(-6.9)), (-13, cut(-13)), (-13, -4.3), (-14.9, -4.3)]), 0, ROOF))
    box(34.9, 46.2, -2.2, 13.5, 0, ROOF)
    box(14.75, 34.9, 5.8, 13.5, 9.3, ROOF)
    # The terraces west of it: the upper one, the steps, and the lower one down to the pond.
    p.append(h.part(s.ring([(-27.9, -14.5), (-14.9, -14.5), (-14.9, -4.3), (-13, -4.3), (-13, cut(-13)), (-23.25, -4.2), (-23.25, 4), (-27.9, 4)]), 0, 5.7))
    steps([(-27.9, 8.4), (-23.25, 8.4)], [(-27.9, 4), (-23.25, 4)], 4.4, 5.7)
    p.append(h.part(s.ring([(-27.9, 8.4), (-23.25, 8.4), (-23.25, 16.3), (-15.6, 16.3), (-15.6, 21.5), (-27.9, 21.5)]), 0, 4.4))
    steps([(-10.7, 16.3), (-10.7, 21.5)], [(-15.6, 16.3), (-15.6, 21.5)], 2.3, 4.4)
    box(-10.7, -9, 16.3, 21.5, 0, 2.3)
    steps([(-4.1, 16.3), (-4.1, 21.5)], [(-9, 16.3), (-9, 21.5)], .3, 2.3)
    box(-4.1, 9.5, 13.6, 21.5, 0, .3)
    # The outer walls of the square.
    box(-28.4, -27.9, -15, 21.5, 0, ROOF)
    box(-27.9, -14.9, -15, -14.5, 0, ROOF)
    # The walls of the inner court, which stand above the roof, and the beam that closes them.
    box(-23.25, -22.7, -4.2, 16.3, 0, COURT)
    box(-22.7, 4.2, 15.75, 16.3, 0, COURT)
    p.append(h.part(s.ring([(-23.25, -4.2), (4.2, cut(4.2)), (4.2, cut(4.2) + .6), (-23.25, -3.6)]), 0, COURT))
    box(3.65, 4.2, cut(4.2), 13.6, ROOF, COURT)
    box(3.65, 4.2, 13.6, 15.75, 10.4, COURT)
    # The frame that stands in the pond.
    box(3.6, 9.5, 21, 21.5, 0, ROOF)
    box(8.9, 9.5, 13.6, 21, 9.5, ROOF)
    # The slanting wall and its return at the east end.
    p.append(h.part(s.ring([(14.75, cut(14.75)), (51.1, cut(51.1)), (51.45, 24.9), (14.75, cut(14.75) + .6)]), 0, WALL))
    box(50.9, 51.45, -.3, 24.6, 0, WALL)
    # The ramp along both, on round piers.
    ramp([(50.5, 25.2), (49.9, 26.5)], [(16.3, 11.9), (15.9, 13.2)], 2.8, 5.5, 9)
    p.append(h.part(s.ring([(50.5, 25.2), (51.45, 24.9), (51.45, 24.4), (52.95, 24.4), (52.95, 27.7), (49.9, 26.5)]), 2.4, 2.8))
    ramp([(51.45, .1), (52.95, .1)], [(51.45, 24.4), (52.95, 24.4)], .3, 2.8, 12)
    p.append(h.part(s.circle(52, 26.3, .45, 16), 0, 2.4))
    p.append(h.part(s.circle(32, 18.8, .3, 16), 0, 3.9))
    # The low rooms on the north.
    box(-20.4, 1.1, -19.3, -15, 0, 3.1)
    outer = [(-28.4, -15), (-20.4, -15), (-20.4, -19.3), (1.1, -19.3), (1.1, -15), (9.5, -15), (9.5, -2.2), (46.2, -2.2), (46.2, 0),
             (52.95, 0), (52.95, 27.7), (15.9, 13.2), (9.5, 13.6), (9.5, 21.5), (-28.4, 21.5)]
    mark = ['.........##',
            '.......####',
            '.....######',
            '####.######',
            '#..########',
            '#.#########',
            '#.###......',
            '#.#########',
            '#.#########',
            '...........',
            '##.##.##.##']
    return {'o': [s.ring(outer)], 'p': p, 'v': 302, 'g': mark}
