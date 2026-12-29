"""Dunedin Museum of Natural Mystery, 61 Royal Terrace, Dunedin, New Zealand: the wooden villa of the artist Bruce Mahalski,
who set the museum up in his own house (Otago Daily Times). One storey under iron roofs: two gables face the street with a
small verandah over the door between them; behind them a long gable runs across the house, and a lower one stands at the
back.

Sources: OpenStreetMap way 984836628 (outline from the national mapping agency, named as the museum), kept; the open 1 m
lidar of Dunedin, 2021 (LINZ), read in the house's own frame; Esri World Imagery, which shows every ridge; photographs of
the street front (Otago Daily Times; "The Dunedin Museum of Natural Mystery - Dunedin - New Zealand (cropped).jpg",
Wikimedia Commons).

Measured from the lidar, above the middle level of a plot that falls about a metre to the street: front ridges 6.0 m, long
ridge 6.0, back ridge 5.0, eaves 3.6 to 3.9, and where each ridge runs; 0.1 m is added at the ridges, which 1 m cells
flatten. Estimates: the depth of the verandah and its posts.

`along` runs north-east (bearing 57.7) with the street front, `out` south-east, away from the street, from the point
-45.86561, 170.50445.
"""


def draw(h):
    s = h.site(57.7, -45.86561, 170.50445)
    part = h.part
    p = []
    # Walls: the mapped outline with the verandah's recess taken out of the front.
    p.append(part(s.ring([(-5.6, -7.4), (-1.8, -7.4), (-1.8, -5.0), (1.0, -5.0), (1.0, -7.4), (5.2, -7.4), (5.2, -2.0),
                          (7.4, -2.0), (7.4, 3.2), (4.1, 3.2), (4.1, 7.2), (-5.6, 7.2)]), 0, 3.6))
    # The verandah roof and its two posts.
    p.append(part(s.box(-1.8, 1.0, -7.6, -5.0), 3.3, 3.6))
    for a in (-0.9, 0.9):
        p.append(part(s.circle(a, -7.4, 0.1, 8), 0, 3.3))
    # The two street gables and the low roof between them.
    p.append(part(s.box(-0.5, 5.2, -7.6, 1.8), 3.6, 6.1, 2.5, 'gabled'))
    p.append(part(s.box(-5.7, -1.1, -7.6, 1.8), 3.6, 6.0, 2.4, 'gabled'))
    p.append(part(s.box(-1.1, -0.5, -7.4, 1.8), 3.6, 3.9))
    # The long gable across, and the lower one behind.
    p.append(part(s.box(-5.7, 7.5, -0.6, 4.2), 3.6, 6.1, 2.2, 'gabled'))
    p.append(part(s.box(-5.7, 4.3, 4.2, 7.5), 3.6, 5.1, 1.1, 'gabled'))
    return {
        'o': [s.ring([(5.2, -7.4), (5.2, -2.0), (7.4, -2.0), (7.4, 3.2), (4.1, 3.2), (4.1, 7.2), (-5.6, 7.2), (-5.6, -7.4)])],
        'p': p,
        'v': 148,   # looking south-east from Royal Terrace at the two gables
        'g': [
            '...........',
            '..#.....#..',
            '.###...###.',
            '#####.#####',
            '###########',
            '####...####',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '####.#.####',
        ],
    }
