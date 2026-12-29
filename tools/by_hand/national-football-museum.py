"""The National Football Museum in the Urbis building, Cathedral Gardens, Manchester: a glass wedge that climbs in one long
slope from a low tail at the north to a tall rounded prow at Corporation Street, with a beam rising past the top.

Measured: the tail's roof, both pitches of the slope, the level top and the beam, from the Environment Agency's open 1 m laser
survey (first return), which fits OpenStreetMap's outline (way 96396472) once moved 1 m north. The plan is that outline.
Heights are above the pavement at the gardens and the prow (35.8 m above sea level); the ground under the tail lies up to
3 m lower, and the drawing is level.
Estimated from photographs: where the beam leaves the roof and how thick it is.
Seen: the side to the gardens, the prow and the entrance at the tail in photographs, and the whole from the air.

`along` runs east (bearing 90), `out` runs south, metres from h.site's point.
"""


def draw(h):
    s = h.site(90, 53.48555, -2.24194)
    part, ring = h.part, s.ring
    wedge = [(-29.6, -49.4), (-12, -53.5), (2.6, -37.2), (3.5, -35.3), (4.2, -33.3), (4.5, -31.2), (4.5, -29.3), (4.1, -27.6), (-11.9, 23.6), (-12.8, 24.9),
             (-14.1, 25.4), (-15.4, 25.4), (-16.5, 24.8), (-17.1, 23.7), (-20.3, 8.3), (-25.1, -19.6)]
    level = lambda q: .17 * q[0] + .985 * q[1]              # distance up the slope

    def between(lo, hi):                                    # the piece of the wedge between two lines across the slope
        pts = wedge
        for sign, lim in ((1, hi), (-1, -lo)):
            out = []
            for i, q in enumerate(pts):
                r = pts[(i + 1) % len(pts)]
                d, e = sign * level(q) - lim, sign * level(r) - lim
                if d <= 0:
                    out.append(q)
                if d * e < 0:
                    out.append((q[0] + (r[0] - q[0]) * d / (d - e), q[1] + (r[1] - q[1]) * d / (d - e)))
            pts = out
        return ring(pts)
    tail = [(-48.6, -33.9), (-34.2, -68), (-33.1, -69.3), (-31.5, -70.3), (-29.8, -71.1), (-28.3, -71.4), (-26.9, -71.3), (-25.1, -70.7), (-12, -53.5), (-29.6, -49.4), (-29.6, -47.9), (-40.2, -40)]
    p = [
        part(ring(tail), 0, 5.9),
        [[between(-60, -30.5)], 0, 16.3, 10.4, 'skillion', 350, 0],
        [[between(-30.5, 4.2)], 0, 36.7, 20.4, 'skillion', 350, 0],
        part(between(4.2, 60), 0, 36.7),
    ]
    for i in range(5):                                      # the beam, carrying the slope on past the top
        o = 4 + 3.2 * i
        p.append(part(s.box(-15, -13.8, o, o + 3.2), 36.7 + .8 * i, 37.8 + .8 * i))
    outline = ring(tail[:8] + wedge[2:] + [(-29.6, -47.9), (-40.2, -40)])
    # From the gardens: the long slope climbing to the tall end.
    mark = ['..........#',
            '........##.',
            '.......####',
            '......#####',
            '.....######',
            '....#######',
            '...########',
            '..#########',
            '###########',
            '###########']
    return {'o': [outline], 'p': p, 'v': 70, 'g': mark}
