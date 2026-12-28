"""Hiroshima Prefectural Art Museum beside the Shukkeien garden, by Nikken Sekkei (1996): long brick bars under low vaults.

From two photographs of the west front from the crossing (the prefecture's page, which gives architect and date, and
museum.or.jp), two satellite pictures and OpenStreetMap's outline. The city's 3D model (Project PLATEAU, 2024) has it as one block
and gives a measured top of 27.7 m, used for the vault of the long north bar. The other heights are read from the photographs
against it (south vaults 26.5 m, their shoulders 21.5 and 17.5 m, the glazed block in front 12.5 m, the colonnade round
the forecourt 5.2 m) or, for the parts no photograph shows (the aisle and the store wing on the garden side, the flat roofs
between the vaults), estimated from how far the two satellite pictures shift them: 16 to 22 m.
`along` runs east-south-east (106 degrees) with the street, `out` runs south; the ground is drawn flat.
"""


def draw(h):
    s = h.site(106, 34.399908333, 132.466275)
    p = [
        # The long north bar, with the glazed block across its west front and the lobby aisle towards the garden.
        h.part(s.box(-60.5, 15, -7, 7.6), 0, 25.6),
        h.part(s.box(-61.5, 15, -7.2, 5.2), 25.6, 27.7, 2.1, 'round'),
        h.part(s.box(-63.5, -42, -7.4, 9.6), 0, 12.5),
        h.part(s.ring([(-34, -7), (-34, -12), (-26, -15.5), (-19.4, -13.9), (38.7, -12.3), (43, -12.2), (43, -7)]), 0, 16),
        # The east end: a set-back roof on the north, a flat bar and a last vault.
        h.part(s.box(15, 45, -7, 2.5), 0, 19),
        h.part(s.box(2.5, 38, 2.5, 10.5), 0, 22),
        h.part(s.box(38, 51.7, -4.2, 10.5), 0, 21.5),
        h.part(s.box(38, 52.2, -4.4, 8), 21.5, 23.5, 2, 'round'),
        # The south bars: two vaults end to end, with the link and the stepped shoulders on the street.
        h.part(s.box(-38.3, 2.6, 10.5, 20), 0, 24.4),
        h.part(s.box(-39.3, 2.6, 10.2, 20.3), 24.4, 26.5, 2.1, 'round'),
        h.part(s.box(-34.2, 2.6, 7.6, 10.5), 0, 17.5),
        h.part(s.box(2.6, 7.3, 10.5, 25.7), 0, 20),
        h.part(s.box(7.3, 50.5, 10.5, 21.5), 0, 24.4),
        h.part(s.box(7.3, 51.5, 11.5, 21.8), 24.4, 26.5, 2.1, 'round'),
        h.part(s.box(-34.6, 2.6, 20, 23), 0, 21.5),
        h.part(s.box(-34.6, 2.6, 23, 26.5), 0, 17.5),
        h.part(s.box(7.3, 44.6, 21.5, 24.5), 0, 21.5),
        h.part(s.box(7.3, 44.6, 24.5, 27.8), 0, 17.5),
        # The store wing to the north.
        h.part(s.box(-43.2, -34, -47.5, -7), 0, 13),
        h.part(s.box(-34, -23.8, -47.8, -7), 0, 14.2),
        h.part(s.box(-34, -23.8, -45.2, -19.8), 14.2, 16, 1.8, 'round'),
    ]
    # The stone colonnade on the two open sides of the forecourt.
    p += [h.part(s.box(-62.5, -60, 9.6, 26), 3.8, 5.2), h.part(s.box(-60, -34.6, 23.5, 26), 3.8, 5.2)]
    p += [h.part(s.box(-62.3, -60.3, o, o + 1.4), 0, 3.8) for o in (12.5, 16.9, 21.3, 24.5)]
    p += [h.part(s.box(a, a + 1.4, 24.2, 25.9), 0, 3.8) for a in (-55.5, -50, -44.5, -39)]
    o = [(-43.2, -47.4), (-42, -7.2), (-63.5, -7.4), (-63.5, 9.6), (-62.5, 26), (2.6, 27), (2.6, 25.7), (7.3, 25.8), (7.3, 27.9), (44.6, 28.1), (44.7, 25.3),
         (51.7, 25.5), (52.5, -4.2), (45.4, -6.3), (43, -12.2), (-19.4, -13.9), (-23.8, -15.5), (-23.8, -47.9)]
    mark = ['.###.......',
            '#####.###..',
            '#####.###..',
            '#####.####.',
            '#####.#####',
            '###########',
            '###########',
            '#.#.#.#.#.#']
    return {'o': [s.ring(o)], 'p': p, 'v': 70, 'g': mark}
