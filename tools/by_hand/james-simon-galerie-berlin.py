"""James-Simon-Galerie, Bodestrasse, Berlin: the entrance building of the Museum Island by David Chipperfield Architects,
opened in 2019, on the narrow strip between the Kupfergraben canal and the Neues Museum.

Measured: the plan, OpenStreetMap ways 194422265 (the building), 1539415823 and 1539415824 (its colonnade and hall) and
1442698898 (the low colonnade round the court of the Neues Museum); they fit Berlin's 2024 true orthophoto. The heights
come from Berlin's surface model (bDOM, one-metre cells, 2026), over the street at 35.0 m above sea level: colonnade
roof 14.4 m, hall roof 13.9 m, terrace and head of the stairs 5.5 m, low colonnade 6.3 m. The canal lies about 4 m under
the street, so the real plinth reaches further down on that side than the drawing, which starts at street level.
From photographs (Wikimedia Commons, from Bodestrasse, from the canal bridge and on the stairs, 2019): the slender
columns on the plinth, the open south end with a second row behind, the broad stairs between the colonnade and the
white wall that carries the name. Estimated: the columns are drawn thicker (0.5 m) and fewer than they are, about one
for every two; the depth of the glazed rooms behind them; the flights of the stairs.
The neighbours are drawn by their own files (neues-museum.py, pergamonmuseum.py).
`along` runs along the canal front towards Bodestrasse, south-east (bearing 139); `out` runs square to it, south-west
over the canal, so the Neues Museum lies at negative `out`.
"""


def draw(h):
    s = h.site(139.25, 52.51995, 13.397)
    p = []
    plinth = s.ring([(-46.0, 2.4), (53.9, 2.4), (53.7, 10.2), (26.7, 10.3), (-15.4, 17.7), (-46.0, 17.6)])
    # The plinth with its terrace over the canal, and the closed hall behind.
    p.append(h.part(plinth, 0, 5.5))
    p.append(h.part(s.box(-45.8, 32.7, -12.0, 2.4), 0, 13.9))
    # The glazed rooms in the colonnade, and its roof slab.
    p.append(h.part(s.box(-45.8, 24.0, 2.4, 6.2), 5.5, 13.5))
    p.append(h.part(s.box(-46.0, 53.9, 2.4, 10.3), 13.5, 14.4))

    def column(a, o, lo, hi, half=0.25):
        p.append(h.part(s.box(a - half, a + half, o - half, o + half), lo, hi))

    # The tall columns: along the canal, across the south end, and the row behind at the open end.
    for i in range(24):
        column(-45.5 + 99.1 * i / 23, 9.95, 5.5, 13.5)
    for o in (2.75, 5.15, 7.55):
        column(53.6, o, 5.5, 13.5)
    for a in (34.5, 38.3, 42.1, 45.9, 49.7):
        column(a, 2.75, 5.5, 13.5)
    # The stairs, climbing north-west from the street to the hall.
    n = 8
    for i in range(n):
        a1 = 52.5 - 19.8 * i / n
        p.append(h.part(s.box(a1 - 19.8 / n, a1, -12.0, 2.4), 0, round(5.5 * (i + 1) / n, 2)))
    # The low colonnade round the court: wall on this side, columns to the court, open at the street end.
    p.append(h.part(s.box(-43.6, 54.2, -12.5, -12.0), 0, 5.7))
    p.append(h.part(s.ring([(-43.3, -35.2), (-36.8, -35.0), (-36.7, -15.9), (61.2, -16.7), (63.2, -32.1), (68.2, -32.1),
                            (65.8, -12.0), (-43.6, -12.0)]), 5.7, 6.3))
    for i in range(5):
        column(-36.9 + 97.8 * i / 4, -16.2, 0, 5.7)
    for a, o in ((58.0, -12.4), (62.0, -12.4), (65.5, -12.4), (66.4, -18.5), (67.2, -25.0), (67.8, -31.6), (63.4, -31.6),
                 (62.5, -24.0), (-37.2, -25.5)):
        column(a, o, 0, 5.7)
    outline = [s.ring([(-46.0, 17.6), (-15.4, 17.7), (26.7, 10.3), (53.7, 10.2), (54.2, -12.0), (65.8, -12.0),
                       (68.2, -32.1), (63.2, -32.1), (61.2, -16.7), (-36.7, -15.9), (-36.8, -35.0), (-43.3, -35.2),
                       (-43.6, -12.1), (-45.8, -12.1)])]
    # Its mark: the row of thin columns on the high plinth, the stairs beside it.
    mark = ['########...',
            '########...',
            '#.#.#.#....',
            '#.#.#.#....',
            '#.#.#.#....',
            '#.#.#.#....',
            '#.#.#.#....',
            '########...',
            '########.##',
            '#########.#',
            '###########']
    # Seen from the south across the canal bridge: the colonnade running away to the left, the stairs on the right.
    return {'o': outline, 'p': p, 'v': 10, 'g': mark}
