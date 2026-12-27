"""Vrubel Museum of Fine Arts, Omsk: the Vrubel building, ulitsa Lenina 3, the former city trading hall. A three-storey middle
block with a stepped, arched attic stands between two long lower wings under pitched roofs with small domes.

The record's address is Lenina 3, and the museum's own site makes this its main building. The record's pin stands at
Lenina 23, the Governor-General's Palace, the museum's other house 900 m to the south-east; that one is not drawn here.

Sources: OpenStreetMap way 52735094 (the outline and the joints between block and wings); a frontal photograph of the
middle block (appreal.org); a street photograph of 1928 that shows the wings and a dome (pastvu.com 641111); Esri World
Imagery for the roofs and the five domes. OpenStreetMap names the architect Kryachkov.

Measured: the plan. Estimated: all heights, scaled in the frontal photograph from the block's mapped width of 29 m
(cornice 14.2 m, balustrade 15.9 m, attic 17.2 m, wing eaves 11 m); the roofs' rise and the domes' size. The back was not seen.

`along` runs down Lenina at bearing 151 and `out` towards the street, from 54.98834, 73.37261.
"""


def draw(h):
    s = h.site(151, 54.98834, 73.37261)
    part = h.part
    wing_n = s.box(-44.4, -13.7, -12, 10.2)
    wing_s = s.ring([(15.4, -12), (48.2, -12), (45.8, 10.2), (15.4, 10.2)])
    mid = s.box(-13.7, 15.4, -13.6, 11.4)
    p = [
        part(wing_n, 0, 14.2, 3.2, 'hipped'),
        part(wing_s, 0, 14.2, 3.2, 'hipped'),
        part(s.box(-14.0, 15.7, -13.8, 11.7), 0, 5.4),
        part(mid, 5.4, 14.2),
        part(s.box(-14.4, 16.1, -14.2, 12.2), 14.2, 14.7),           # the cornice
        part(s.box(-12.6, 14.3, -12.6, 10.2), 14.7, 17.2, 2.5, 'hipped'),
        part(s.box(-13.5, -4.9, 10.6, 11.4), 14.7, 15.9),            # balustrade, left and right of the attic
        part(s.box(6.7, 15.2, 10.6, 11.4), 14.7, 15.9),
        part(s.box(-4.9, 6.7, 10.4, 11.5), 14.7, 16.3),              # the stepped attic
        part(s.box(-3.4, 5.2, 10.4, 11.5), 16.3, 16.8),
        part(s.box(-1.6, 3.4, 10.4, 11.5), 16.8, 17.2),
        part(s.circle(0.9, -0.5, 4.2, 8), 15.5, 18.0, 1.6, 'pyramidal'),
    ]
    for a in (-25.8, 25.8):
        p.append(part(s.box(a - 4.2, a + 4.2, 8.0, 10.8), 0, 12.6))  # the bay under each street dome
        p.append(part(s.circle(a, 6.6, 3.4, 20), 11.5, 15.4, 2.2, 'dome'))
        p.append(part(s.circle(a, -7.2, 3.0, 20), 11.5, 14.9, 2.0, 'dome'))
    for a in (-10.2, -7.6, -0.5, 2.2, 9.2, 11.9):         # the half-columns of the two upper storeys
        p.append(part(s.box(a - 0.4, a + 0.4, 11.4, 12.0), 5.4, 13.0))
    return {
        'o': [s.ring([(-44.4, -12), (-13.7, -12), (-13.7, -13.6), (15.4, -13.6), (15.4, -12), (48.2, -12), (45.8, 10.2),
                      (15.4, 10.2), (15.4, 11.4), (-13.7, 11.4), (-13.7, 10.2), (-44.4, 10.2)])],
        'p': p,
        'v': 61,
        'g': [
            '....###....',
            '..#######..',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
        ],
    }
