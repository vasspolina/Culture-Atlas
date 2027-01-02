"""The Mowlem, Shore Road, Swanage: the seafront theatre and cinema, a stone-faced box over a glazed ground floor, with the
first-floor restaurant standing out over the promenade on columns.

Outline: OpenStreetMap way 267159154, which the lidar confirms. Measured: Environment Agency 1 m lidar, moved about
2 m onto the map, above the pavement at the front (3.0 m above sea level): main roof 11.6 m, restaurant 7.2 m,
pavement canopy 3.1 m and how far each reaches. From photographs of the beach front, the north side and the street corner:
the open space under the restaurant, its six columns, the glazed wall behind them in line with the main walls and
the canopy along the two street sides. Estimated: the canopy's thickness and where the columns stand, within 0.5 m.
The whole building belongs to the theatre's own charity, which lets four units in it to a shop, a cafe, a bar and an
ice cream parlour (its accounts to September 2025).
`along` runs east-north-east towards the sea (bearing 70.7), `out` runs south along the sea front.
"""


def draw(h):
    s, p = h.site(70.7, 50.60933, -1.95681), h.part
    parts = [
        p(s.box(-14.3, 12, -13.4, 10.3), 0, 11.6),
        p(s.box(12, 17, -13.4, 10.3), 3.1, 7.2),                                             # the restaurant
        *[p(s.box(16.2, 16.6, o - 0.2, o + 0.2), 0, 3.1) for o in (-12.5, -7.9, -2.9, 2.1, 7.1, 9.8)],
        p(s.ring([(-16.5, 10.3), (-16.5, -14.2), (-15.2, -15.5), (8.9, -15.5), (8.9, -13.4), (-14.3, -13.4), (-14.3, 10.3)]), 2.5, 3.1),
    ]
    return {'o': [s.ring([(-16.5, 10.3), (-16.5, -14.2), (-15.2, -15.5), (8.9, -15.5), (8.9, -13.4), (17, -13.4), (17, 10.3)])],
            'p': parts, 'v': 212,
            'g': ['...########',
                  '...########',
                  '...########',
                  '######.####',
                  '#.#.##.####',
                  '######.####',
                  '######.####',
                  '.#.#.######',
                  '.#.#.#.#.##',
                  '.#.#.#.#.##']}
