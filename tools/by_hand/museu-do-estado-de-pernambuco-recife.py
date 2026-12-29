"""Museu do Estado de Pernambuco, Avenida Rui Barbosa 960, Graças, Recife.

A cream villa on a raised base: a colonnade of ten columns across the front, turning both corners, carries a terrace
with a balustrade; the upper floor stands back from it under a stepped parapet that hides a red hipped roof with a
raised lantern. Behind it, across the garden, the museum's plain exhibition halls. From Flickr photographs (two from
the air, three from the garden) and four dated satellite pictures.

Measured on OpenStreetMap's outline and the satellite pictures: every plan. Estimated from the photographs, against
the width of the front (21.9 m): the heights of the villa (terrace 6.3 m, cornice 10.9 m, parapet 12 m, lantern 14 m).
The halls behind are only known from above and by one glimpse over the trees: their heights (5 to 8 m) are guesses.

`along` runs up the front from its south corner to the north, `out` goes back from the street (east).
"""


def draw(h):
    s = h.site(352.4, -8.044851, -34.901867)
    part = h.part
    p = []
    W = 21.9
    # The base, the front steps between their side walls.
    p.append(part(s.box(0, W, 0, 9.4), 0, 1.6))
    for i in range(6):
        p.append(part(s.box(W / 2 - 3.8, W / 2 + 3.8, -3.6 + 0.6 * i, -3.0 + 0.6 * i), 0, round(0.25 * (i + 1), 2)))
    for a in (W / 2 - 4.4, W / 2 + 3.8):
        p.append(part(s.box(a, a + 0.6, -1.8, 0), 0, 1.7))
        p.append(part(s.box(a, a + 0.6, -3.6, -1.8), 0, 0.9))
    # The colonnade: ten columns in front, two more down each side.
    col = [(0.5 + (W - 1.0) * i / 9, 0.5) for i in range(10)] + [(a, o) for a in (0.5, W - 0.5) for o in (4.4, 8.4)]
    for a, o in col:
        p.append(part(s.circle(a, o, 0.3, 8), 1.6, 5.1))
    # Its entablature and terrace, and the balustrade.
    p.append(part(s.box(-0.3, W + 0.3, -0.3, 9.4), 5.1, 6.3))
    for b in ((0, W, 0, 0.35), (0, 0.35, 0.35, 9.4), (W - 0.35, W, 0.35, 9.4), (0.35, 2.4, 9.05, 9.4), (W - 2.4, W - 0.35, 9.05, 9.4)):
        p.append(part(s.box(*b), 6.3, 7.4))
    # The villa itself, its cornice, the parapet with the raised name panels, the roof and the lantern.
    a0, a1, o0, o1 = 2.4, 19.4, 4.0, 21.0
    p.append(part(s.box(a0, a1, o0, o1), 0, 10.9))
    p.append(part(s.box(a0 - 0.4, a1 + 0.4, o0 - 0.4, o1 + 0.4), 10.6, 11.0))
    for b in ((a0, a1, o0, o0 + 0.4), (a0, a1, o1 - 0.4, o1), (a0, a0 + 0.4, o0 + 0.4, o1 - 0.4), (a1 - 0.4, a1, o0 + 0.4, o1 - 0.4)):
        p.append(part(s.box(*b), 11.0, 12.0))
    m, n = (a0 + a1) / 2, (o0 + o1) / 2
    p.append(part(s.box(m - 4.6, m + 4.6, o0, o0 + 0.4), 12.0, 12.6))
    p.append(part(s.box(a0, a0 + 0.4, n - 2.6, n + 2.6), 12.0, 12.6))
    p.append(part(s.box(a0 + 0.5, a1 - 0.5, o0 + 0.5, o1 - 0.5), 10.9, 13.2, 2.2, 'hipped'))
    p.append(part(s.box(m - 2.4, m + 2.4, n - 3.0, n + 3.0), 11.8, 14.0, 1.0, 'gabled'))
    # The small stair wing on the north side.
    p.append(part(s.box(a1, a1 + 5.2, 13.6, 19.3), 0, 8.6, 1.2, 'hipped'))
    # The exhibition halls behind the garden.
    p.append(part(s.box(-2.6, 34.0, 48.0, 57.2), 0, 8.0))
    p.append(part(s.box(-4.0, 8.8, 34.4, 48.0), 0, 7.0))
    p.append(part(s.box(9.0, 21.8, 33.6, 48.0), 0, 5.5))
    p.append(part(s.box(21.8, 33.2, 36.8, 48.0), 0, 5.0))
    o = [s.ring([(0, 0), (W, 0), (W, 9.4), (a1, 9.4), (a1, 13.6), (a1 + 5.2, 13.6), (a1 + 5.2, 19.3), (a1, 19.3), (a1, o1), (a0, o1), (a0, 9.4), (0, 9.4)]),
         s.ring([(-4.0, 34.4), (8.8, 34.4), (9.0, 33.6), (21.8, 33.6), (21.8, 36.8), (33.2, 36.8), (34.0, 48.0), (34.0, 57.2), (-2.6, 57.2)])]
    # Its mark: the upper floor over the colonnade, and the steps.
    mark = ['...#####...',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '...#####...']
    return {'o': o, 'p': p, 'v': 50, 'g': mark}
