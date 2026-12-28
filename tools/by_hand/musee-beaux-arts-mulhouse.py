"""Musee des Beaux-Arts, 4 place Guillaume Tell, Mulhouse: the Villa Steinbach, a manufacturer's house of 1788 with a wing of 1924.

A plain three-storey house under a tall hipped roof, and a lower wing of three storeys that runs back from its garden front at a slant.
The high buildings that touch the wing on the east are not the museum's.

Sources: photographs from the square (beaux-arts.musees-mulhouse.fr, guide-tourisme-france.com); mulhouse.fr and Wikipedia for the dates;
OpenStreetMap for the outline; IGN's aerial photograph and LiDAR HD. Measured, to about half a metre: outline, house 11.2 m at the eaves
and 18.3 m at the ridge, wing 11 and 15 m. The small dormer to the street and the entrance steps are left out.

Frame: h.site(71.5, 47.74578, 7.33853): `along` runs east-north-east with the house, `out` runs from the street to the garden, in metres.
"""


def draw(h):
    s = h.site(71.5, 47.74578, 7.33853)
    return {
        'o': [s.ring([(-16.5, -12.7), (4.1, -12.7), (4.1, -3.6), (8.3, -5.4), (17.0, 14.9), (10.3, 17.8), (4.2, 2.9), (-16.5, 2.9)])],
        'p': [
            h.part(s.box(-16.5, 4.1, -12.7, 2.9), 0, 18.3, 7.1, 'hipped'),
            h.part(s.ring([(1.9, -2.7), (8.3, -5.4), (17.0, 14.9), (10.3, 17.8)]), 0, 15.0, 4.0, 'hipped'),
        ],
        'v': 15,
        'g': [
            '..##.......',
            '.####......',
            '######.###.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
        ],
    }
