"""KunstHausWien (Museum Hundertwasser), Untere Weissgerberstrasse 13, Vienna: the former Thonet furniture factory
rebuilt by Friedensreich Hundertwasser with the architect Peter Pelikan, opened in 1991.

Measured: the outline, OpenStreetMap way 182095321 (Kunsthaus Wien): a 34.5 m street front, a main building 15 m deep
and two wings running back through the garden. The City of Vienna's 2025 aerial photograph fits it; from above the main
roof is a garden, with trees over most of it. From photographs on Wikimedia Commons (street front 2021 and earlier, the
garden front, the roof edge): a ground floor and four storeys under a cornice, then a parapet with a waving top; a
two-storey dark glass bay, its left corner rounded, standing on columns over the entrance; a further storey set back on
the garden side at the north end, with a planted roof; a dark glass annex with a sloping top against the garden front at
the south end; and low one-storey wings.
Estimated: every height, counted in storeys of about 3.3 m (cornice 16.5 m, parapet 17.4 to 18.4 m, set-back storey
21 m, annex 11 m falling to 7.5 m, wings 4.5 m), the bay's place along the front and its 1.8 m projection. The trees are
not drawn.
`along` runs along the street front from its north corner south-east; `out` runs square to it, south-west into the
street, so the building lies at negative `out`.
"""
import math


def draw(h):
    s = h.site(146.4, 48.2111822, 16.3931065)
    p = []
    # The main building to its cornice, then the parapet whose top rises and falls.
    p.append(h.part(s.box(0, 34.5, -15.0, 0), 0, 16.5))
    n = 23
    for i in range(n):
        a = 34.5 * i / n
        top = round(17.9 + 0.5 * math.sin(2 * math.pi * (a + 3) / 17.0), 2)
        p.append(h.part(s.box(a, a + 34.5 / n, -0.5, 0), 16.5, top))
        p.append(h.part(s.box(a, a + 34.5 / n, -15.0, -14.5), 16.5, round(35.8 - top, 2)))
    # The glass bay on its columns over the entrance.
    bay = s.ring([(9.0, 0), (9.2, 0.9), (9.9, 1.6), (10.8, 1.8), (17.5, 1.8), (17.5, 0)])
    p.append(h.part(bay, 3.6, 11.4))
    for a in (10.2, 13.7, 17.2):
        p.append(h.part(s.circle(a, 1.4, 0.3, 10), 0, 3.6))
    # The storey set back on the roof at the north end, and its planted roof.
    p.append(h.part(s.box(0.3, 12.0, -14.6, -6.0), 16.5, 20.4))
    p.append(h.part(s.box(0.0, 12.8, -15.0, -5.2), 20.4, 21.0))
    # The small roof house near the south end.
    p.append(h.part(s.box(26.5, 32.5, -10.5, -4.0), 16.5, 19.3))
    # The dark glass annex against the garden front, its top falling away from the house.
    for i, top in enumerate((11.0, 9.8, 8.6, 7.5)):
        p.append(h.part(s.box(18.5, 27.0, -15.0 - 2.2 * (i + 1), -15.0 - 2.2 * i), 0, top))
    # The low wings either side of the garden court.
    p.append(h.part(s.ring([(0.2, -14.9), (0.4, -31.3), (6.5, -31.2), (6.2, -17.5), (3.9, -17.5), (3.8, -14.9)]), 0, 4.5))
    p.append(h.part(s.ring([(17.4, -14.9), (17.6, -30.3), (27.7, -30.4), (27.8, -33.6), (31.1, -33.7), (30.5, -14.9)]), 0, 4.5))
    outline = [s.ring([(0, 0), (34.5, 0), (34.6, -15.0), (30.5, -15.0), (31.1, -33.7), (27.8, -33.6), (27.7, -30.4),
                       (17.6, -30.3), (17.4, -14.9), (3.8, -14.9), (3.9, -17.5), (6.2, -17.5), (6.5, -31.2),
                       (0.4, -31.3)])]
    # Its mark: the chequered front under a waving parapet, the glass bay on its columns.
    mark = ['.##.....##.',
            '####...####',
            '###########',
            '#.##.##.#.#',
            '##..#..##.#',
            '#.#####.#.#',
            '###...###.#',
            '#.#####.#.#',
            '###...##.##',
            '#.#####.#.#',
            '###.#.#####']
    # Seen from the street, looking north-east at the front.
    return {'o': outline, 'p': p, 'v': 56, 'g': mark}
