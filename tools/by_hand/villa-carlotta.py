"""Villa Carlotta, Tremezzina, on Lake Como (built for the Clerici, late 17th century; the clock gable
added for Giovanni Battista Sommariva, early 19th century).

Plan: OpenStreetMap's outline, a plain block 41 m by 19 m, its front to the lake. Roof (hipped, a short ridge running
forward to the clock gable) from the straight-down aerial (Esri World Imagery). No published height was
found: the heights are estimated from "LAGO DI COMO - TREMEZZO - VILLA CARLOTTA - panoramio.jpg" and "Tremezzo - Villa
Carlotta vista frontale.jpg" (Wikimedia Commons), scaled by the front's width: three floors to the eaves at about
14 m, the clock gable to about 19.4 m. The balconies, chimneys, cornice and urns are left out. The villa stands
on a terrace well above the lake road; the terraces, stairs and
fountain below it are not drawn, so 0 is the terrace at its door. The gardener's house to the west is left out.

`along` runs with the lake front, bearing 60 (east-north-east); `out` runs toward the lake.
"""


def draw(h):
    s = h.site(60.5, 45.9864, 9.2307)
    part = h.part
    a0, a1, back, front = -11.4, 29.8, -4.6, 14.8
    m = (a0 + a1) / 2
    p = [
        part(s.box(a0, a1, back, front), 0, 14.2),
        part(s.box(a0, a1, back, front - 0.4), 14.2, 18.6, 4.4, 'hipped'),
        part(s.box(a0, a1, front - 0.4, front), 14.2, 15.2),        # the parapet over the front
        part(s.box(m - 3.4, m + 3.4, front - 9.6, front - 0.4), 14.2, 18.4, 2.4, 'gabled'),
    ]
    p[-1][5] = 60.5         # the short ridge runs back from the clock gable
    # The clock gable: its curved outline in steps.
    for half, z0, z1 in ((7.0, 15.2, 15.7), (5.4, 15.7, 16.2), (4.2, 16.2, 16.8), (3.3, 16.8, 18.1), (2.9, 18.1, 18.6), (2.2, 18.6, 19.0), (1.3, 19.0, 19.4)):
        p.append(part(s.box(m - half, m + half, front - 0.5, front), z0, z1))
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
