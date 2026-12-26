"""Villa Carlotta, Tremezzina, on Lake Como (built for the Clerici, late 17th century; the clock gable and the balconies
of the middle added for Giovanni Battista Sommariva, early 19th century).

Plan: OpenStreetMap's outline, a plain block 41 m by 19 m, its front to the lake. Roof (hipped, a short ridge running
forward to the clock gable, chimneys) from the straight-down aerial (Esri World Imagery). No published height was
found: the heights are estimated from "LAGO DI COMO - TREMEZZO - VILLA CARLOTTA - panoramio.jpg" and "Tremezzo - Villa
Carlotta vista frontale.jpg" (Wikimedia Commons), scaled by the front's width: three floors to a cornice at about
14 m, the clock gable to about 19.4 m. The villa stands on a terrace well above the lake road; the terraces, stairs and
fountain below it are not drawn, so 0 is the terrace at its door. The gardener's house to the west is left out.

`along` runs with the lake front, bearing 60 (east-north-east); `out` runs toward the lake.
"""


def draw(h):
    s = h.site(60.5, 45.9864, 9.2307)
    part = h.part
    a0, a1, back, front = -11.4, 29.8, -4.6, 14.8
    m = (a0 + a1) / 2
    p = [
        part(s.box(a0, a1, back, front), 0, 13.6),
        part(s.box(a0 - 0.6, a1 + 0.6, back - 0.6, front + 0.6), 13.6, 14.2),
        part(s.box(a0 - 0.3, a1 + 0.3, back - 0.3, front - 0.4), 14.2, 18.6, 4.4, 'hipped'),
        part(s.box(a0, a1, front - 0.4, front + 0.2), 14.2, 15.2),        # the parapet over the front
        part(s.box(m - 3.4, m + 3.4, front - 9.6, front - 0.4), 14.2, 18.4, 2.4, 'gabled'),
    ]
    p[-1][5] = 60.5         # the short ridge runs back from the clock gable
    # The clock gable: its curved outline in steps.
    for half, z0, z1 in ((7.0, 15.2, 15.7), (5.4, 15.7, 16.2), (4.2, 16.2, 16.8), (3.3, 16.8, 18.1), (2.9, 18.1, 18.6), (2.2, 18.6, 19.0), (1.3, 19.0, 19.4)):
        p.append(part(s.box(m - half, m + half, front - 0.5, front + 0.2), z0, z1))
    p.append(part(s.circle(m, front - 0.2, 0.45, 10), 19.4, 21.0))
    # The middle bay: the frame of the three openings, a balcony on each upper floor.
    for a in (m - 2.6, m + 2.6):
        p.append(part(s.box(a - 0.5, a + 0.5, front, front + 0.35), 0, 13.6))
    p.append(part(s.box(m - 2.8, m + 2.8, front, front + 1.2), 4.4, 5.3))
    p.append(part(s.box(m - 2.8, m + 2.8, front, front + 1.2), 8.9, 9.9))
    p.append(part(s.box(a0 - 0.15, a1 + 0.15, back - 0.15, front + 0.15), 4.4, 4.7))
    # The urns on the parapet.
    for a in (a0 + 0.4, a0 + 6.8, m - 7.6, m + 7.6, a1 - 6.8, a1 - 0.4):
        p.append(part(s.circle(a, front - 0.1, 0.35, 8), 15.2, 16.7))
    # Chimneys, where the aerial shows them.
    for a, q in ((-5.5, 2.0), (2.5, -1.2), (17.0, -1.6), (24.5, 0.4), (26.2, 9.0), (-7.4, 9.0)):
        p.append(part(s.box(a - 0.5, a + 0.5, q - 0.4, q + 0.4), 14.2, 18.0))
    o = [s.box(a0, a1, back, front)]
    # Its mark: the clock gable over a front of three floors.
    mark = ['.....#.....',
            '....###....',
            '....#.#....',
            '#..#####..#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # From the lake.
    return {'o': o, 'p': p, 'v': 330, 'g': mark}
