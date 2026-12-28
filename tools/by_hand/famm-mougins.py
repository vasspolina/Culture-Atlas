"""FAMM, Femmes Artistes du Musee de Mougins, 32 rue du Commandeur, Mougins: an old stone village house, the former Musee d'Art Classique de
Mougins, opened as FAMM in June 2024.

One long narrow house under a tiled roof with a ridge along it. It bends near its north end, where the entrance is.

Sources: a photograph of the street front (Cote d'Azur tourism), a drone view of the village (on the museum's site), the outline in
OpenStreetMap, IGN's aerial photograph and LiDAR HD. Measured, to about half a metre: the outline, the eaves (8.4 m above the street)
and the ridge (9.5 m). The ground is about 2 m lower behind the house; the drawing stands on the street's
level. Left out: the raised landing at the door, whose place could not be measured, and the houses joined to it at the south end.

Frame: h.site(158, 43.601158, 6.99574): `along` runs south-south-east down the street, `out` west-south-west towards it, in metres.
"""


def draw(h):
    s = h.site(158, 43.601158, 6.99574)
    south = [(-2.1, -4.9), (10.8, -4.5), (10.7, 2.4), (-2.1, 2.4)]
    north = [(-9.0, -1.7), (-2.1, -4.9), (-2.1, 2.4), (-4.6, 3.2), (-7.3, 4.3)]
    p = [
        h.part(s.ring(south), 0, 9.5, 1.1, 'gabled'),
        h.part(s.ring(north), 0, 8.4),
        # the bent end's roof: its ridge meets the long one
        h.part(s.ring([(-9.0, -1.7), (-2.1, -4.9), (-2.1, 2.4), (-7.3, 4.3)]), 8.3, 9.5, 1.1, 'gabled'),
    ]
    p[2][6] = 1
    return {
        'o': [s.ring([(-9.0, -1.7), (-2.1, -4.9), (10.8, -4.5), (10.7, 2.4), (-2.1, 2.4), (-4.6, 3.2), (-7.3, 4.3)])],
        'p': p,
        'v': 50,
        # the stone front: the row of three windows, shuttered windows and the wide door
        'g': [
            '###########',
            '#.#.#.#####',
            '#.#.#.##.##',
            '########.##',
            '###########',
            '#####.##.##',
            '#####.##.##',
            '###########',
            '#....##.###',
            '#....##.###',
        ],
    }
