"""Musee Ziem, 9 boulevard du 14 Juillet, Martigues: a plain three-storey block, once a customs barracks, the museum since
1982. One long tiled roof with its ridge parallel to the boulevard, a front of five bays behind plane trees, and
steps up to a door under a stone hood.

Sources: photographs of the front (snippetsofparis.com, provence-alpes-cotedazur.com, frequence-sud.fr, street pictures on
Panoramax, 2025 and 2026); OpenStreetMap; IGN aerial photograph and LiDAR HD. Measured: the outline (20 x 19 m), ridge
at 14.1 m, eaves at 12.1 m. Estimated: the steps and hood. The low houses against both ends, which the photographs do not show to be
part of the museum, are left out; so is an extension that was designed but not built.

Frame: h.site(36) at the pin: `along` runs north-east with the front, `out` runs south-east to the boulevard, in metres.
"""


def draw(h):
    s = h.site(36)
    P = h.part
    body = s.ring([(-2.2, 8.6), (18.0, 8.6), (18.5, -10.2), (-1.8, -10.2)])
    p = [
        P(body, 0, 14.1, 2.0, 'gabled'),
        P(s.box(-2.4, 18.2, 8.5, 9.0), 11.7, 12.1),
        P(s.box(-2.3, 18.1, 8.5, 8.8), 0, 1.4),
        P(s.box(6.5, 9.7, 8.5, 9.2), 4.4, 5.1),
        P(s.box(5.6, 10.6, 8.6, 9.9), 0, 1.0),
        P(s.box(5.2, 11.0, 8.6, 10.4), 0, 0.67),
        P(s.box(4.8, 11.4, 8.6, 10.9), 0, 0.33),
    ]
    return {
        'o': [body],
        'p': p,
        'v': 306,
        'g': [
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#####.#####',
            '####...####',
        ],
    }
