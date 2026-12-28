"""Hans Erni Museum, in the grounds of the Swiss Museum of Transport in Lucerne: a long six-sided box of two closed floors standing on
a smaller glazed ground floor and six columns, with beams along the roof from each corner to a raised six-sided middle.

Measured: plan of the box and all roof heights, from swisstopo's lidar surface (2020) less its terrain model, above the ground around it
(435.1 m above sea): roof edge 12.0 m, beams rising from about 12.6 at the corners to 14.0 at the middle, two round rooflights 14.6. The
OpenStreetMap outline lies 1 to 1.5 m inside this on the north sides, so it is not used.
Estimated from photographs of the west end, both long sides and the north-east corner: the underside of the box (2.9 m), the ground
floor's plan and the columns. The grey-finned wall under the east end is taken to run its full width. The low office annex at the south
corner is simplified from the lidar and aerial. Left out: covered garden walks, pond, sculpture, the name on the roof.

`along` runs east-north-east with the long axis (bearing 66.5), `out` south-south-east.
"""
import math

B = 66.5


def draw(h):
    s = h.site(B, 47.05191, 8.33682)
    ca, co = -3.65, 1.3          # centre
    hexa = [(-20.25, -6.5), (0, -13), (20.25, -6.5), (20.25, 6.5), (0, 13), (-20.25, 6.5)]

    def ring(k):
        return s.ring([(ca + a * k, co + o * k) for a, o in hexa])
    p = [h.part(ring(.68), 0, 2.9),
         h.part(ring(1), 2.9, 12)]
    # wall under the east end
    p.append(h.part(s.box(15.2, 16.4, -4.9, 7.5), 0, 2.9))
    for a, o in hexa:
        # column, then the roof beam
        x, y = ca + a * .8, co + o * .8
        p.append(h.part(s.box(x - .4, x + .4, y - .4, y + .4), 0, 2.9))
        d = math.hypot(a, o)
        u, w = (a / d, o / d), (-o / d * .4, a / d * .4)
        e, i = (ca + a, co + o), (ca + a * .2, co + o * .2)
        e = (e[0] - u[0] * .1, e[1] - u[1] * .1)
        q = h.part(s.ring([(e[0] + w[0], e[1] + w[1]), (i[0] + w[0], i[1] + w[1]), (i[0] - w[0], i[1] - w[1]), (e[0] - w[0], e[1] - w[1])]),
                   12, 14, 1.4, 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)
    p.append(h.part(ring(.25), 12, 14))
    for a, o in ((-1.9, -4.9), (-6.1, 7)):
        p.append(h.part(s.circle(a, o, 1.5, 20), 12, 14.6))
    # office annex
    p.append(h.part(s.ring([(-2.5, 14.2), (6.3, 11.3), (6.3, 17), (4.5, 17)]), 0, 2.8))
    p.append(h.part(s.ring([(-2.5, 14.2), (6.3, 11.3), (6.3, 12.4), (-1, 15.4)]), 2.8, 5))
    return {'o': [ring(1)], 'p': p, 'v': 92,
            'g': ['...........',
                  '#.........#',
                  '###########',
                  '#..#.#.#..#',
                  '#..#.#.#..#',
                  '###########',
                  '#..#.#.#..#',
                  '#..#.#.#..#',
                  '###########',
                  '..#.....#..',
                  '..#.....#..']}
