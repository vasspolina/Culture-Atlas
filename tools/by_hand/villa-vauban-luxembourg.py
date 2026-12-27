"""Villa Vauban, art museum of the City of Luxembourg, 18 avenue Emile Reuter: a house of 1873 by the city architect
Jean-Francois Eydt in a park, with an extension of 2010 by Philippe Schmit clad in perforated copper (Wikipedia).

The white villa stands forward, two tall storeys on a stone base under a steep slate roof with a flat top slope. The dark
extension wraps round it at the back and on the east, its flat-looking roof folded into slopes that fall to the entrance.

Measured: every roof height from the national lidar survey of Luxembourg (2024, half-metre grid, height above ground); the
outline from OpenStreetMap, which fits it. Seen in photographs: the park front and the entrance on its right (Flickr), the
roofs from above (Esri World Imagery). Estimated from the photographs: the height of the villa's cornice (11.2 m), its
dormers and base, and the entrance steps. The north side was seen from the air only.

`along` runs east-north-east with the park front (bearing 74), `out` south-south-east, to the park.
"""


def draw(h):
    s = h.site(74, 49.61305, 6.1225)
    part, box = h.part, s.box
    p = []

    def fold(pts, top, rise, to):
        p.append([[s.ring(pts)], 0, top, rise, 'skillion', to, 0])

    # The villa: stone base, walls, cornice, the steep slate slope in steps, the low roof on top.
    a0, a1, o0, o1 = -8.2, 4.8, -4.4, 13.2
    p.append(part(box(a0 - .15, a1 + .15, o0, o1 + .15), 0, 1.7))
    p.append(part(box(a0, a1, o0, o1), 0, 11.2))
    p.append(part(box(a0 - .4, a1 + .4, o0 - .4, o1 + .4), 10.8, 11.3))
    for i in range(4):
        d = .1 + .22 * i
        p.append(part(box(a0 + d, a1 - d, o0 + d, o1 - d), 11.3 + .6 * i, 11.9 + .6 * i))
    p.append(part(box(a0 + .8, a1 - .8, o0 + .8, o1 - .8), 13.7, 15.6, 1.9, 'hipped'))
    # The dormers: one under a small gable and two round windows to the park, three more down the east side.
    p.append(part(box(-2.6, -.8, 11.4, 13.1), 11.3, 14, .8, 'gabled'))
    p[-1][6] = 1
    for a in (-6.4, 3):
        p.append(part(box(a - .7, a + .7, 11.8, 13.1), 11.5, 13.4))
    for o in (-1, 4.4, 9.8):
        p.append(part(box(3.2, 4.7, o - .7, o + .7), 11.5, 13.4))
    # The extension: the wing behind the villa, its roof in folds.
    fold([(-20.6, -20.3), (-7.8, -19.6), (-7.8, -10), (-20.7, -10)], 9.1, 1.2, 344)
    fold([(-20.7, -10), (-7.8, -10), (-8.4, -4.5), (-20.7, -3.8)], 9.1, 2.6, 164)
    fold([(-7.8, -19.6), (.7, -19), (1.2, -4.4), (-8.4, -4.4)], 9.3, .6, 344)
    fold([(.7, -19), (26.2, -21), (27.9, -11.9), (15.1, -9.9), (1.1, -10.4)], 8.9, 2.2, 164)
    # The part on the east that comes forward to the entrance, and the steps before it.
    fold([(1.1, -10.4), (15.1, -9.9), (11.6, 8), (4.7, 8.4), (4.8, -4.4), (1.2, -4.4)], 7.4, 2.9, 164)
    for i in range(3):
        p.append(part(box(4.9, 12.4, 8, 9.4 + .8 * (3 - i)), 0, .35 * (i + 1)))

    outline = s.ring([(4.8, 8.4), (4.8, 13.2), (-8.2, 13.2), (-8.4, -4.5), (-20.7, -3.8), (-20.6, -20.3), (.7, -19), (26.2, -21), (27.9, -11.9), (15.1, -9.9), (11.6, 8)])
    # The white villa with its steep roof, and the low dark extension on either side.
    mark = ['..#####....',
            '.#######...',
            '.##.#.##...',
            '.#######...',
            '.#.#.#.#...',
            '.#.#.#.#...',
            '.#######...',
            '##.#.#.####',
            '##.#.#.####',
            '###########']
    return {'o': [outline], 'p': p, 'v': 344, 'g': mark}
