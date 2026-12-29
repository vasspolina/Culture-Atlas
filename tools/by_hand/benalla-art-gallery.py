"""Benalla Art Gallery, on the bank of Lake Benalla.

Two brick galleries raised on posts, one at each end, with a lower flat-roofed foyer and rooms between them. Their roofs
carry rows of folded, four-sided roof lights that rise to a point and are glazed on the south-facing sides: fourteen on
the north-west gallery, eight on the south-east one. By Munro and Sargeant, 1975 (Victorian Heritage Database). It is drawn
as it stood before the building works that began in 2025.

Measured: outline from OpenStreetMap; the raised blocks, the roof lights and the bridge from the State of Victoria's
aerial picture, with its lean (about 1 m at the roof) taken off.
Estimated: heights, scaled from the 22 m end wall in a photograph: 2.8 m under the galleries, 8.2 m to their wall tops,
1.8 m more to the points of the roof lights, 6.6 m for the middle; the depth of the closed rooms under the galleries.
The sunshades on the terrace, solar panels and plant are left out.
Seen: the south-east end, the north-west gallery across the lake, the whole lake side, and the aerial picture.

`along` runs with the lake, to the south-east; `out` runs away from the lake.
"""
import math


def draw(h):
    s = h.site(130, -36.552222, 145.979486)
    p = []
    L, W, H, M = 2.8, 8.2, 1.8, 6.6      # under the galleries, wall top, roof lights, middle roof

    def add(pts, b, t):
        p.append(h.part(s.ring(pts), b, t))

    def tooth(a, o, da, do, side=2.0, tail=4.4):
        """A roof light: its point at (a, o), leaning out towards (da, do); two sloping sheets fall back from it."""
        end = (a - da * tail, o - do * tail)
        for k in (-1, 1):
            c = (a - da * side - do * k * side, o - do * side + da * k * side)
            ex, ey = end[0] - c[0], end[1] - c[1]
            nx, ny = -ey, ex
            if nx * (c[0] - a) + ny * (c[1] - o) < 0:
                nx, ny = -nx, -ny
            q = h.part(s.ring([(a, o), c, end]), W, W + H, H, 'skillion')
            q[5] = round((130 + math.degrees(math.atan2(ny, nx))) % 360, 1)
            p.append(q)

    nw = [(-26.1, -12.4), (-21.6, -12.6), (-19.3, -10.2), (-12.4, -10.5), (-8.9, -13.5), (-7.7, -13.3), (-0.2, -6.6),
          (-0.2, -2.4), (1.7, -0.1), (-0.3, 2.1), (-13.9, 2.4), (-16.0, 4.5), (-21.4, 5.0), (-26.1, 0.3)]
    se = [(12.7, -21.4), (26.6, -21.0), (26.9, -11.6), (24.8, -10.2), (24.9, -0.4), (12.4, -0.4), (9.8, -2.9),
          (12.0, -5.1), (11.4, -12.3), (8.6, -14.6)]
    mid = [(-21.4, 4.9), (-21.6, 13.8), (-12.7, 14.0), (-10.1, 11.9), (-6.3, 16.5), (-3.0, 14.1), (-2.9, 11.8), (1.8, 11.9),
           (1.6, 16.5), (7.8, 16.6), (10.7, 13.2), (17.0, 13.3), (16.8, -0.4), (12.4, -0.4), (12.0, -8.6), (-2.4, -8.6),
           (-0.2, -6.6), (-0.2, -2.4), (1.7, -0.1), (-0.3, 2.1), (-13.9, 2.4), (-16.0, 4.5)]
    add(nw, L, W)
    add(se, L, W)
    add(mid, 0, M)
    # roof lights
    for a in (-22.9, -18.5):
        tooth(a, -9.9, 1, 0)
    for a in (-22.9, -18.5, -14.0, -9.6, -5.2, -0.5):
        for o in (-5.9, -1.8):
            tooth(a, o, 1, 0)
    for a in (16.9, 21.1):
        tooth(a, -14.3, 0, 1, 2.0, 6.0)
        for o in (-9.8, -5.4, -1.0):
            tooth(a, o, 0, 1)
    # closed rooms under the galleries, set back from the lake
    add([(-23.0, -5.5), (-3.0, -5.5), (-3.0, 2.0), (-21.0, 2.5), (-23.0, 0.5)], 0, L)
    add([(13.0, -11.0), (22.0, -11.0), (22.0, -0.6), (13.0, -0.6)], 0, L)
    # posts
    for a, o in ((-25.6, -11.9), (-25.6, -6.0), (-25.6, 0.0), (-21.0, -11.5), (-15.5, -10.0), (-8.9, -12.3), (-3.6, -9.0),
                 (13.0, -20.9), (19.6, -20.7), (26.1, -20.4), (26.3, -12.0), (24.3, -5.5), (24.3, -0.9), (10.0, -14.6)):
        p.append(h.part(s.box(a - .3, a + .3, o - .3, o + .3), 0, L))
    # terrace towards the lake, and the entrance bridge at the south-east end
    add([(-4.2, -13.6), (9.4, -14.4), (11.4, -12.3), (11.8, -8.6), (-2.4, -8.6), (-5.6, -11.6)], 2.4, L)
    p.append(h.part(s.box(16.9, 22.6, 2.0, 9.4), 2.4, L))
    for x in (2.6, 8.8):
        p.append(h.part(s.box(21.6, 22.2, x - .3, x + .3), 0, 2.4))

    o = [s.ring([(-26.1, -12.4), (-21.6, -12.6), (-19.3, -10.2), (-12.4, -10.5), (-8.9, -13.5), (8.6, -14.6), (12.7, -21.4),
                 (26.6, -21.0), (26.9, -11.6), (24.8, -10.2), (24.9, -0.4), (16.8, -0.4), (17.0, 13.3), (10.7, 13.2),
                 (7.8, 16.6), (1.6, 16.5), (1.8, 11.9), (-2.9, 11.8), (-3.0, 14.1), (-6.3, 16.5), (-10.1, 11.9),
                 (-12.7, 14.0), (-21.6, 13.8), (-21.4, 5.0), (-26.1, 0.3)])]
    g = ['#..#..#..#.',
         '##.##.##.##',
         '###########',
         '#.........#',
         '#.........#',
         '#.........#',
         '###########',
         '.#..#..#..#',
         '.#..#..#..#']
    return {'o': o, 'p': p, 'v': 265, 'g': g}
