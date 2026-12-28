"""Galeria Bielska BWA, ul. 3 Maja 11, Bielsko-Biala: a flat-roofed gallery that steps down along the street in bays.

Sources: Poland's open lidar surface (0.5 m cells), the OpenStreetMap outline (it agrees with the lidar) and
photographs of the street front, the corner and the courtyard side (pinacoteca.pl, niezlasztuka.net, projektbb.pl,
goingapp.pl, galeriabielska.pl).
Measured: the roof levels and the parapets of every step, front and back, from the street; the plan.
Estimated from the photographs: the height of the street floor (3.8 m), how far it stands back under the upper floor
(about half a metre), and the piers between its shop windows.
The courtyard behind lies about 3.3 m above the street; the drawing stands on the street level all round. The puppet
theatre against the south end is another building and is left out, with the low link behind it. The angled wall
panels, wooden slats, mural and roof machinery are left out.

`along` runs along the street front towards the south (bearing 176.5), `out` away from the street.
"""


def draw(h):
    s = h.site(176.5, 49.824669, 19.044558)
    F, UP = -9.25, 3.8
    p = []

    # the street floor, set back under the upper floor
    p.append(h.part(s.ring([(-19.4, 7.1), (-19.4, -7.7), (-18.2, -8.7), (21.9, -8.7), (22.6, -2.6), (17.0, -2.6),
                            (17.0, 1.0), (7.1, 1.0), (7.1, 2.6), (2.1, 2.6), (2.1, 4.2), (-2.8, 4.2), (-2.8, 5.6),
                            (-7.7, 5.6), (-7.7, 7.1)]), 0, UP))
    # piers between the windows, and the frame of the entrance
    for a in (-2.8, 2.1, 7.1, 12.0, 17.0, 21.7):
        p.append(h.part(s.box(a - .35, a + .35, F, -8.7), 0, UP))
    p.append(h.part(s.box(-13.0, -12.0, F, -8.7), 0, UP))
    p.append(h.part(s.box(-9.0, -7.5, F, -8.7), 0, UP))
    p.append(h.part(s.box(-12.0, -9.0, F, -8.7), 3.0, UP))

    # the upper floor in five steps: (from, to, back, roof, parapet in front, parapet behind)
    for a0, a1, back, roof, fr, bk in ((-7.7, -2.8, 5.6, 10.45, 11.1, 10.7), (-2.8, 2.1, 4.2, 9.85, 10.45, 10.3),
                                       (2.1, 7.1, 2.6, 9.3, 9.8, 9.45), (7.1, 17.0, 1.0, 8.85, 9.2, 9.0),
                                       (17.0, 22.1, -2.6, 9.0, 9.2, 9.15)):
        p.append(h.part(s.box(a0, a1, F, back), UP, roof))
        p.append(h.part(s.box(a0, a1, F, F + .35), roof, fr))
        p.append(h.part(s.box(a0, a1, back - .35, back), roof, bk))
    # the highest block, on the corner, which is cut off
    c = [(-19.9, 7.1), (-19.9, -7.9), (-19.4, -8.75), (-18.4, F), (-7.7, F), (-7.7, 7.1)]
    q = [(-19.55, 6.75), (-19.55, -7.8), (-19.15, -8.5), (-18.3, -8.9), (-7.7, -8.9), (-7.7, 6.75)]
    p.append(h.part(s.ring(c), UP, 11.0))
    p.append(h.part(s.ring([c[5]] + c[:5] + [q[4], q[3], q[2], q[1], q[0], q[5]]), 11.0, 11.7))

    outline = [(-19.9, 7.1), (-19.9, -7.9), (-19.4, -8.75), (-18.4, F), (22.1, F), (22.6, -2.6), (17.0, -2.6),
               (17.0, 1.0), (7.1, 1.0), (7.1, 2.6), (2.1, 2.6), (2.1, 4.2), (-2.8, 4.2), (-2.8, 5.6), (-7.7, 5.6),
               (-7.7, 7.1)]
    return {
        'o': [s.ring(outline)],
        'p': p,
        'v': 240,
        'g': ['.......####',
              '.....######',
              '...###.#.#.',
              '######.#.#.',
              '######.#.#.',
              '######.#.#.',
              '######.#.#.',
              '###########',
              '.#.#.#.####',
              '.#.#.#.#.##'],
    }
