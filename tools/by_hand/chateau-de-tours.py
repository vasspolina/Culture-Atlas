"""Chateau de Tours: the Guise tower, a round keep with a corbelled crown and a cone roof, the plain three-storey Logis
de Mars that runs south from it, and a lower round tower at the far corner.

Sources: photographs of both long sides, both ends and one from the air (lanouvellerepublique.fr, hunza.pro,
loirelovers.fr, tours.fr, tripadvisor.fr); OpenStreetMap's outline; IGN's aerial photograph and LiDAR HD surface.
Measured, to about half a metre: the outline, the roofs of the house and the keep (32 m). Estimated from photographs:
the keep's corbelled crown and the south tower (a tree hides part of it). The brick chimneys and the Logis des
Gouverneurs, a separate house to the east, are left out.

Frame: h.site(173, 47.3971, 0.6936): `along` runs south with the long facade, `out` west, towards the bridge road.
"""


def draw(h):
    s = h.site(173, 47.3971, 0.6936)
    P = h.part
    p = [
        # house: walls, steep lower slope of the roof, hipped upper roof
        P(s.box(-18.6, 26.0, -9.0, 6.1), 0, 12.3),
        P(s.box(-18.4, 25.8, -8.8, 5.9), 12.3, 13.6),
        P(s.box(-18.0, 25.4, -8.4, 5.5), 13.6, 15.0),
        P(s.box(-18.0, 25.4, -8.4, 5.5), 15.0, 19.6, 4.6, 'hipped'),
        # Guise tower: shaft, corbels, crown, cone
        P(s.circle(-18.0, -8.1, 5.5, 40), 0, 21.6),
        P(s.circle(-18.0, -8.1, 5.8, 40), 21.6, 22.3),
        P(s.circle(-18.0, -8.1, 6.1, 40), 22.3, 24.8),
        P(s.circle(-18.0, -8.1, 6.4, 40), 24.8, 32.0, 7.0, 'cone'),
        # south tower
        P(s.circle(27.0, -8.2, 4.5, 36), 0, 14.8),
        P(s.circle(27.0, -8.2, 4.8, 36), 14.8, 20.2, 5.2, 'cone'),
    ]
    import math
    keep = [(-18.0 + 5.8 * math.cos(math.radians(t)), -8.1 + 5.8 * math.sin(math.radians(t))) for t in range(105, 346, 15)]
    low = [(27.0 + 4.5 * math.cos(math.radians(t)), -8.2 + 4.5 * math.sin(math.radians(t))) for t in range(-165, 91, 15)]
    return {
        'o': [s.ring([(-18.6, 6.1)] + keep + low + [(26.0, 6.1)])],
        'p': p,
        'v': 125,
        'g': [
            '..#........',
            '.###.......',
            '#####......',
            '#####......',
            '#####.#####',
            '.##########',
            '.###.#.#.#.',
            '.##########',
            '.###.#.#.#.',
            '.##########',
        ],
    }
