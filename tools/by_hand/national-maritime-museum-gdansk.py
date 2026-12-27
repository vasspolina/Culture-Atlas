"""National Maritime Museum in Gdansk, main seat on Olowianka island: the three granaries Panna, Miedz and Oliwski, ruined
in 1945, rebuilt in 1985 (pomorskie.travel) and opened as the museum's main building, and the low brick range at no.
12/13 that joins them on the north. The museum ship Soldek, moored beside them, is a ship and is left out.

Sources: OpenStreetMap ways 373530780 (Panna), 67850723 (Miedz), 373530779 (Oliwski) and 373530778 (no. 12/13) for the
plan; the museum's own aerial photograph from the river (nmm.pl, spichlerze_1), which shows the three gables, their
storeys, the low range with its dormers and the wall-dormer in the middle; Esri World Imagery from above (the ridges
square to the river, the flat dark roof behind the quay range, the hipped tiled roof at its north end). No height is
published: the granaries' eaves at 14.5 m and ridges at about 23 m, and the low range at 4 to 9.5 m, are scaled from people
on the quay in the museum's photograph and good to about 1.5 m. The street side was seen only from above.

Points are metres east and north of the record's pin, which stands on the Oliwski granary.
"""


def draw(h):
    part = h.part
    e = h.site(0)
    ring = lambda pts: e.ring([(n, x) for x, n in pts])
    panna = ring([(11.3, -22.6), (9.8, -37.7), (-21.6, -33.1), (-19.3, -18.6)])
    miedz = ring([(13.1, -8.6), (11.3, -22.6), (-19.3, -18.6), (-16.9, -3.6)])
    oliwski = ring([(14.4, 3.9), (13.1, -8.6), (-16.9, -3.6), (-15.1, 8.4)])
    p = [part(panna, 0, 23.2, 8.7, 'gabled'), part(miedz, 0, 23.0, 8.5, 'gabled'), part(oliwski, 0, 21.8, 7.3, 'gabled')]
    # No. 12/13: the glazed joint, the flat-roofed middle, the tiled range on the quay, the hipped roof at the north end.
    p.append(part(ring([(-12.5, 8.0), (12.6, 4.2), (13.8, 11.7), (-11.4, 15.1)]), 0, 7.5))
    p.append(part(ring([(-3.5, 14.0), (14.5, 11.6), (16.3, 19.4), (18.6, 35.3), (22.1, 49.9), (3.5, 52.8), (1.8, 41.0)]), 0, 8.0))
    p.append(part(ring([(-13.8, 15.4), (-2.8, 13.9), (.8, 38.0), (-10.2, 39.6)]), 0, 9.6, 5.4, 'gabled'))
    p.append(part(ring([(-9.8, 42.1), (4.5, 40.0), (6.4, 52.4), (-8.0, 54.5)]), 0, 10.5, 5.0, 'hipped'))
    p.append(part(ring([(-10.2, 39.6), (4.0, 37.6), (4.5, 40.0), (-9.8, 42.1)]), 0, 7.0))
    # The wall-dormer in the middle of the quay range, and the two rows of small dormers.
    p.append(part(ring([(-13.2, 24.2), (-7.5, 23.4), (-6.9, 27.4), (-12.6, 28.2)]), 0, 8.6, 2.0, 'gabled'))
    for n in (17.3, 20.4, 30.4, 32.6, 34.8, 37.0):
        x = -13.8 + (n - 15.4) * .149
        p.append(part(ring([(x + 1.6, n), (x + 4.2, n - .4), (x + 4.4, n + 1.1), (x + 1.8, n + 1.5)]), 5.0, 7.3))
    o = ring([(-21.6, -33.1), (9.8, -37.7), (11.3, -22.6), (13.1, -8.6), (14.4, 3.9), (12.6, 4.2), (14.5, 16.6), (16.3, 19.4),
              (18.6, 35.3), (18.5, 37.8), (20.3, 37.5), (22.1, 49.9), (-6.6, 54.3), (-8.0, 54.5), (-9.8, 42.1), (-10.2, 39.6),
              (-13.8, 15.4), (-11.4, 15.1), (-12.5, 8.0), (-15.1, 8.4), (-16.9, -3.6), (-19.3, -18.6)])
    # Three gables side by side on the quay.
    mark = ['.#...#...#.',
            '###.###.###',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [o], 'p': p, 'v': 60, 'g': mark}
