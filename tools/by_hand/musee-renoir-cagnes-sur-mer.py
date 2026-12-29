"""Musee Renoir, domaine des Collettes, Cagnes-sur-Mer: the house Auguste Renoir had built on the estate, by the architect Jules Febvre
(1907, as the Ministry of Culture's record says).

A square stone house under low tiled roofs. On the garden side the basement opens under a terrace on arches, with a flight of steps
at its west end; at the east end a bay two storeys high carries a balcony on its roof. A round-topped gable rises over the east side.

Sources: photographs of the garden front (Cote d'Azur tourism, the museum's site), the outline in OpenStreetMap, IGN's aerial photograph
and LiDAR HD. Measured, to about half a metre and above the garden terrace: the plan, eaves 10.7 m, ridge 12.5 m, round gable 13 m,
north-east corner 10.4 m, bay 6.8 m, arched terrace 2.8 m. The ground on the north side is 1.8 m higher. Estimated: the arches (drawn as
openings between piers), the parapets and the steps. Left out: the farmhouse and the garden studio, which stand apart, and the chimneys.

Frame: h.site(108, 43.66758, 7.156954): `along` runs east-south-east, `out` south-south-west to the garden, in metres.
"""


def draw(h):
    s = h.site(108, 43.66758, 7.156954)
    P, b = h.part, s.box

    def across(q):
        q[6] = 1
        return q
    p = [
        # the house: hipped to the west, gabled to the east, with a wing's gable to the north
        P(b(-11.8, 4.5, -16.4, -2.5), 0, 12.5, 1.8, 'hipped'),
        across(P(b(-5.0, 4.5, -16.4, -2.5), 10.7, 12.5, 1.8, 'gabled')),
        P(b(-11.8, -4.6, -16.7, -9.5), 0, 11.9, 1.2, 'gabled'),
        P(b(-1.3, 1.7, -15.6, -9.5), 10.7, 12.9, 1.0, 'gabled'),
        across(P(b(3.5, 4.5, -12.4, -6.4), 0, 13.0, 1.4, 'round')),
        P(b(-0.4, 4.5, -18.4, -16.4), 0, 10.4),
        # the bay and its roof balcony
        P(b(-1.1, 4.5, -2.5, -0.5), 0, 5.9),
        P(b(-1.1, 4.5, -0.8, -0.5), 5.9, 6.8), P(b(-1.1, -0.8, -2.5, -0.8), 5.9, 6.8), P(b(4.2, 4.5, -2.5, -0.8), 5.9, 6.8),
        # the terrace on arches
        P(b(-11.8, -1.1, -2.5, -0.5), 2.2, 2.9),
        P(b(-11.8, -1.1, -0.8, -0.5), 2.9, 3.7),
    ]
    p += [P(b(a, a + w, -1.0, -0.5), 0, 2.2) for a, w in ((-11.8, 1.0), (-8.4, .8), (-5.2, .8), (-2.0, .9))]
    # steps at its west end, down towards the garden
    p += [P(b(-13.6, -11.8, -2.3 + .75 * k, -1.55 + .75 * k), 0, 2.9 - .48 * k) for k in range(6)]
    o = [(-11.8, -16.7), (-4.6, -16.7), (-4.6, -16.4), (-0.4, -16.4), (-0.4, -18.4), (4.5, -18.4), (4.5, -0.5), (-11.8, -0.5)]
    return {
        'o': [s.ring(o)],
        'p': p,
        'v': 38,
        # the garden front: windows, the bay on the right, arches and steps below
        'g': [
            '#########..',
            '#########..',
            '#.##.##.#..',
            '#.##.##.###',
            '###########',
            '#.##.##.#.#',
            '#.##.##.#.#',
            '###########',
            '##.##.#####',
            '##.##.##.##',
        ],
    }
