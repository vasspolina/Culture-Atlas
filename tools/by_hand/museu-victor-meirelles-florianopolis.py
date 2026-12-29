"""Museu Victor Meirelles, Rua Victor Meirelles 59, Florianopolis: the painter's birthplace, a white two-storey corner house of
the late 18th or early 19th century under a tiled roof, now joined by a glazed court and a lift shaft to a plain annex behind.

The outline is OpenStreetMap's; its step at the end of the house agrees with the tiled roof in satellite imagery, which also
gives the annex's white roof and the dark glass of the court. The house comes from two photographs of its corner, the court
and the shaft from one taken inside the court. No height is published: the eaves (6.3 m) are scaled from the doors, taken as
2.6 m; the ridge, the glass roof (6.9 m), the shaft (9.6 m) and the annex (10 m) are estimates. The annex was seen only from
the court and from above, so its walls are left plain.

along runs north-east up the street; out runs to the street.
"""


def draw(h):
    B = 47.4
    s = h.site(B, -27.598050, -48.549300)
    part = h.part
    A0, A1, A2, S = 18.45, 30.5, 42.2, 28.5
    p = [
        # The house, with the string course between its floors.
        part(s.box(A0, A1, 21.7, S), 0, 6.3),
        part(s.box(A0 - 0.08, A1, 21.7, S + 0.08), 3.3, 3.45),
        [[s.box(A0 - 0.45, A1 + 0.2, 21.5, S + 0.45)], 6.2, 8.3, 2.0, 'hipped', B + 90, 0],
        # The annex behind, with a parapet round its roof.
        part(s.box(22.3, A2, 12.5, 21.6), 0, 9.6),
        [[s.box(22.3, A2, 12.5, 21.6), s.box(22.7, A2 - 0.4, 12.9, 21.2)], 9.6, 10.0, 0, '', None, 0],
        # The court: the old garden wall on the street, the glass above and behind it, the lift shaft at the house.
        part(s.box(A1, A2, S - 0.4, S), 0, 3.5),
        part(s.box(A1 + 0.1, A2 - 0.2, 21.6, S - 0.5), 0, 6.9),
        part(s.box(A1 + 0.3, A1 + 2.6, 21.7, 24.2), 0, 9.6),
    ]
    outer = s.ring([(A0, 21.7), (A0, S), (A2, S), (A2, 12.5), (22.3, 12.5), (22.3, 21.7)])
    mark = ['..#######..',
            '.#########.',
            '###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.']
    # Seen from the crossing, where the two white fronts meet.
    return {'o': [outer], 'p': p, 'v': 5, 'g': mark}
