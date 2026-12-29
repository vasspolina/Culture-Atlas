"""Landmark Theatre, Ilfracombe, on the sea front (Tim Ronalds Architects, named in press captions).

Two tall truncated cones of pale brick, open at the top, with a low round drum against the western one, standing on a
grassed terrace that rises to the hill and ends towards the sea in a stone wall; the eastern cone stands clear at the end
over a glazed ground floor.

Measured, from the Environment Agency's 1 m lidar surface, above the forecourt at the eastern cone (10.9 m above sea):
circles fitted to both cones every 2 m of height (east 17.5 m, radius 8.8 m at 6 m to 5.3 m at the rim; west 18.8 m,
8.4 m at 10 m to 5.3 m), the roofs sunk inside the rims, the drum (rim 10.8 m, roof 10.2 m), the slope of the terrace.
Plan of the terrace from OpenStreetMap (way 237497894); the lidar is moved 1.7 m west to fit it, a compromise good to
about 1 m. Estimated: the glazed ground floor (3.6 m), scaled from a photograph from the promenade; the terrace is made
of two planes, and the hill it runs into on the west is not drawn.
Seen: north-east, north, east, and the west with the drum in front.

`along` runs east (bearing 90), `out` runs south, away from the sea.
"""


def draw(h):
    s = h.site(90, 51.2104, -4.12287)
    part = h.part
    p = []

    # The terrace: level towards the town, rising to the north-west, with the ramp down to the promenade at its end.
    ground = [(-19.6, 23.1), (-14.9, 28.4), (-12.4, 31.7), (-.2, 20.4), (5.9, 16.3), (11.1, 13), (16.9, 9.9), (17.1, 4.8),
              (8, 4.8), (5, -3), (8.6, -12), (8.6, -19.4), (-39.4, -20.8), (-40.4, -5.4), (-34.9, 3.9)]
    p.append(part(s.ring(ground), 0, 4))
    p.append([[s.ring([(-39.4, -20.8), (8.6, -19.4), (6, 2), (-34.9, 3.9), (-40.4, -5.4)])], 4, 8, 4, 'skillion', 155, 0])
    p.append([[s.ring([(8.6, -19.4), (18.4, -19.1), (18.1, -11.8), (8.6, -11.8)])], 0, 5, 4, 'skillion', 90, 0])

    def cone(a, o, levels, step):
        """Courses from a list of (height, radius), and the open rim above the last but one level."""
        z = levels[0][0]
        floor, top = levels[-2][0], levels[-1][0]

        def r(x):
            for (z0, r0), (z1, r1) in zip(levels, levels[1:]):
                if x <= z1:
                    return r0 + (r1 - r0) * (x - z0) / (z1 - z0)
            return levels[-1][1]
        n = round((floor - z) / step)
        for i in range(n):
            lo, hi = z + (floor - z) * i / n, z + (floor - z) * (i + 1) / n
            p.append(part(s.circle(a, o, round(r((lo + hi) / 2), 2), 40), round(lo, 2), round(hi, 2)))
        n = max(1, round((top - floor) / step))
        for i in range(n):
            lo, hi = floor + (top - floor) * i / n, floor + (top - floor) * (i + 1) / n
            m = r((lo + hi) / 2)
            p.append(part(s.arc(a, o, m - .5, m, 0, 360, 40), round(lo, 2), round(hi, 2)))

    # The drum, the western cone, the eastern cone on its glazed ground floor.
    cone(-22.4, -.8, [(4, 9.8), (10.2, 8.4), (10.8, 8.3)], 1.05)
    cone(-11.6, 2.5, [(4, 10), (8, 8.8), (12, 7.5), (16, 6), (18.8, 5.3)], 1)
    p.append(part(s.circle(13.5, -3.2, 8.9, 32), 0, 3.6))
    cone(13.5, -3.2, [(3.6, 9.5), (6, 8.8), (10, 7.5), (15.2, 5.8), (17.5, 5.2)], 1)

    outline = s.ring([(-19.6, 23.1), (-14.9, 28.4), (-12.4, 31.7), (-.2, 20.4), (5.9, 16.3), (11.1, 13), (16.9, 9.9), (17.1, 5.6),
                      (19.8, 3.8), (22, .9), (23, -2.6), (22.5, -6), (20.8, -9), (18.1, -11.5), (18.4, -19.1), (8.6, -19.4),
                      (-39.4, -20.8), (-40.4, -5.4), (-34.9, 3.9)])
    # From the sea: the two cones and the terrace wall.
    mark = ['...........',
            '..###......',
            '..###..###.',
            '..###..###.',
            '.#####.###.',
            '.#####.###.',
            '.##########',
            '###########',
            '###########',
            '.#.#.######']
    return {'o': [outline], 'p': p, 'v': 215, 'g': mark}
