"""Museo Regional de Arqueologia Ruben Chevez Van Dorne, on the central park of La Democracia, Escuintla.

A former school, remodelled by the tourism institute Inguat: a small L of one tall storey. The east front, on the
street by the park, is a white wall with two dark doors and the letters M U S E O, and above it a deep band of open
red-brick lattice under a thin roof edge. It stands on a planted terrace held by a wall of round stones, with steps.

Sources: the photographs of the front and of the patio in a University of San Carlos report (DIGI, INF-2010-021, 2010),
OpenStreetMap way 443736823 (the L, named) and Esri World Imagery, where the metal roof has the same shape. The plan is
the mapped one. Heights are estimated against the door: terrace 0.9 m, white wall to 4.6 m, lattice to 6.3 m. The fall
of the roof towards the patio is a guess from the low eave in the patio photograph.

`along` runs along the front from its south corner to its north corner (bearing 354), `out` towards the street.
"""


def draw(h):
    s = h.site(354.3, 14.22976389 - 6.1 / 111200, -90.94771111 + 6.3 / 107900)
    part = h.part
    L, D = 22.3, 9.9
    p = []
    # The front range: the white wall, then the lattice band and the roof falling to the patio.
    p.append(part(s.box(0, L, -D, 0), 0, 4.6))
    roof = part(s.box(0, L, -D, 0), 4.6, 6.2, 1.6, 'skillion')
    roof[5] = 264.3
    p.append(roof)
    # The lattice band itself, and the roof edge over it.
    p.append(part(s.box(0.2, L - 0.2, -0.6, 0.1), 4.6, 6.2))
    p.append(part(s.box(-0.1, L + 0.1, -0.9, 0.5), 6.2, 6.4))
    # The north arm on the side street.
    p.append(part(s.box(L - 10.4, L, -D - 6.3, -D), 0, 4.6))
    # The terrace with its stone wall, and the steps before the south door.
    p.append(part(s.box(0, 6.4, 0, 2.6), 0, 0.9))
    p.append(part(s.box(8.6, L, 0, 2.6), 0, 0.9))
    p.append(part(s.box(6.4, 8.6, 0, 1.3), 0, 0.9))
    p.append(part(s.box(6.4, 8.6, 1.3, 2.6), 0, 0.45))
    return {
        'o': [s.ring([(0, 0), (L, 0), (L, -D - 6.3), (L - 10.4, -D - 6.3), (L - 10.4, -D), (0, -D)])],
        'p': p,
        'v': 285,
        'g': [
            '###########',
            '#.#.#.#.#.#',
            '.#.#.#.#.#.',
            '###########',
            '###########',
            '##...###.##',
            '##...###.##',
            '##...###.##',
            '##...###.##',
            '...........',
            '####...####',
        ],
    }
