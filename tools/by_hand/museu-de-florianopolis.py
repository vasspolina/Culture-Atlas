"""Museu de Florianopolis, in the former Casa de Camara e Cadeia, Praca XV de Novembro 214, Florianopolis: the town hall and
gaol, works begun in 1771 and handed over in 1780, remade in an eclectic style in the early 20th century (the museum's site):
a two-storey yellow block with five bays, a balustrade round the roof, a curved crest over the door and a tiled hipped roof.

The outline (22.5 by 18.5 m) is OpenStreetMap's. The front comes from a photograph in the press and two on the museum's site,
one of them old and showing the south-west side as well; the roof from satellite imagery. No height is published:
the cornice (9.2 m), balustrade (10.3 m) and crest (11.6 m) are scaled from the front door, taken as 3.6 m; the rise of the
roof is a guess.

along runs south-west with the front; out runs north-west to the square.
"""


def draw(h):
    s = h.site(228.2, -27.598050, -48.549300)
    part = h.part
    pts = [s.of(q) for q in h.site(90, -27.598050, -48.549300).ring([(-50.9, 3.4), (-34.1, -11.6), (-21.8, 2.1), (-38.6, 17.1)])[:4]]
    a0, a1 = min(q[0] for q in pts), max(q[0] for q in pts)
    o0, o1 = min(q[1] for q in pts), max(q[1] for q in pts)
    c = (a0 + a1) / 2
    p = [
        part(s.box(a0 + 0.3, a1 - 0.3, o0 + 0.3, o1 - 0.3), 0, 9.2),
        part(s.box(a0 + 0.15, a1 - 0.15, o0 + 0.15, o1 - 0.15), 0, 0.9),
        part(s.box(a0 + 0.15, a1 - 0.15, o0 + 0.15, o1 - 0.15), 4.7, 5.0),
        part(s.box(a0 - 0.1, a1 + 0.1, o0 - 0.1, o1 + 0.1), 8.8, 9.3),
        [[s.box(a0 + 0.3, a1 - 0.3, o0 + 0.3, o1 - 0.3), s.box(a0 + 0.7, a1 - 0.7, o0 + 0.7, o1 - 0.7)], 9.3, 10.3, 0, '', None, 0],
        [[s.box(a0 + 1.3, a1 - 1.3, o0 + 1.3, o1 - 1.3)], 9.2, 12.2, 3.0, 'hipped', 318.2, 0],
    ]
    # The piers of the balustrade at the corners and between the bays of the front.
    for a in (a0 + 0.5, a0 + 4.5, a0 + 8.6, a1 - 8.6, a1 - 4.5, a1 - 0.5):
        p.append(part(s.box(a - 0.35, a + 0.35, o1 - 0.9, o1 - 0.15), 9.3, 10.6))
    for a in (a0 + 0.5, a1 - 0.5):
        p.append(part(s.box(a - 0.35, a + 0.35, o0 + 0.15, o0 + 0.9), 9.3, 10.6))
    # The curved crest over the door.
    p.append(part(s.box(c - 1.9, c + 1.9, o1 - 0.9, o1 - 0.1), 9.3, 10.7))
    p.append(part(s.box(c - 1.5, c + 1.5, o1 - 0.9, o1 - 0.1), 10.7, 11.3))
    p.append(part(s.box(c - 0.9, c + 0.9, o1 - 0.9, o1 - 0.1), 11.3, 11.6))
    # The balconies of the upper floor.
    for i in range(5):
        a = c + (i - 2) * 4.1
        p.append(part(s.box(a - 0.9, a + 0.9, o1 - 0.3, o1 + 0.35), 5.0, 6.0))
    mark = ['....###....',
            '###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.##.##.#.',
            '.#.#...#.#.',
            '.###...###.']
    return {'o': [s.box(a0, a1, o0, o1)], 'p': p, 'v': 138, 'g': mark}
