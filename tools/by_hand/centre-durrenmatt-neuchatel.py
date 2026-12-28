"""Centre Dürrenmatt Neuchâtel, Pertuis-du-Sault 74: Friedrich Dürrenmatt's house on the slope above Neuchâtel, with Mario
Botta's additions: a square slate tower beside the house, and a gallery in the hillside behind a great curved wall.

Measured: terrace, tower, link and house roofs from swisstopo's lidar surface (2024 to 2025), above the foot of the curved wall
at its door (563.2 m above sea), read against the swisstopo aerial photograph and OpenStreetMap's outline of the house.
Photographs show the curved wall and house from the valley, the tower from the terrace and the curve from its west end.
The ground here is flat, so walls that stand in the hillside show their whole height. The hill is about 10 m higher at the
back. Estimated: the arc of the curved wall (radius 32 m, fitted to lidar edges and the aerial, about a metre either way), the
widths of the stone rim and of the glass strip in the terrace, and the lower edge of the metal bay on the tower.

`along` runs east-north-east with the house front, `out` south-south-east down to the valley.
"""
import math


def draw(h):
    s = h.site(66.5, 47.001234, 6.936459)
    part, box = h.part, s.box
    ca, co = -9, -15.4      # the middle of the curved wall's circle
    d0, d1 = 48, 128.7

    def on(r, d):
        return (ca + r * math.cos(math.radians(d)), co + r * math.sin(math.radians(d)))
    p = []
    # The gallery under the terrace: paving, the strip of glass along the curve, and the curved wall with its rim.
    n = 24
    deck = [on(28.6, d0 + (d1 - d0) * i / n) for i in range(n + 1)]
    p.append(part(s.ring([(12.3, 4.9)] + [on(32, d0)] + deck + [on(32, d1), (-29.2, 4.9)]), 0, 7.1))
    p.append(part(s.arc(ca, co, 28.6, 30.2, d0 + 4, d1 - 4), 0, 6.5))
    p.append(part(s.arc(ca, co, 30.2, 32, d0, d1), 0, 7.3))
    # The slate tower, with a round metal bay on its west side.
    p.append(part(box(-13.6, -6.2, -4, 4.8), 0, 15.3))
    p.append(part(s.ring([(-13.6, -.5), (-14.2, -.1), (-14.5, .5), (-14.6, 1.1), (-14.5, 1.7), (-14.2, 2.3), (-13.6, 2.7)]), 9.2, 13))
    # The glazed link, a little behind the tower's face.
    p.append(part(box(-6.2, -2.9, -3.8, 3.9), 0, 13.8))
    # The house: walls, a thin roof that stands out all round, and the raised part at the back of the roof.
    p.append(part(box(-2.9, 8.9, -4.5, 4.8), 0, 15.9))
    p.append(part(box(-3.4, 9.5, -5.1, 5.4), 15.9, 16.2))
    p.append(part(box(-3.1, 5.6, -4.7, .2), 16.2, 18))
    rim = [on(32, d0 + (d1 - d0) * i / n) for i in range(n + 1)]
    outer = s.ring([(-13.6, 4.9), (-13.6, 2.7), (-14.6, 1.1), (-13.6, -.5), (-13.6, -4), (-6.2, -4), (-6.2, -3.8), (-2.9, -3.8), (-2.9, -4.5),
                    (8.9, -4.5), (8.9, 4.9), (12.3, 4.9)] + rim + [(-29.2, 4.9)])
    mark = ['....#.###..',
            '....#.#.#..',
            '....#####..',
            '....###.#..',
            '###########',
            '###########',
            '.#########.',
            '..###.###..',
            '...##.##...']
    # From the valley, looking up at the curved wall.
    return {'o': [outer], 'p': p, 'v': 330, 'g': mark}
