"""Museo Archeologico Nazionale, Cagliari: the museum's own block inside the Cittadella dei Musei, the museum quarter built in the old royal arsenal
between 1956 and 1979 by Libero Cecchini and Piero Gazzola (sardegnacultura.it). A broad gabled block on the bastion, a wing that turns down to
the south-west under one leaning roof, and a low arm that reaches into the garden beside the entrance.

Measured: Sardinia's open 1:10,000 map of 2022, which outlines and names this block apart from the Pinacoteca Nazionale and the wax museum it touches; the
region's 1 m surface model (roof ridge 14.9, eaves 11.7, leaning roof 14.3 down to 8.6, arm 8.8); its aerial of 2025. Heights count from the
paved way at the south-west, 102.5 m above the sea; the terrace behind the block lies 5.7 m higher and the garden 4 m, so less of the walls shows there.
Photographs: the entrance under the low end of the leaning roof (sardegnacultura.it), the same end from the arsenal gate (travel365.it) and the quarter
from the air (dreamstime thumbnail). No clear view of the garden side was found; it is drawn from the surface model.
Estimated: how far the roof stands out over the garden wall (2.6 m, read off the surface model). Left out: the machines on the roof, garden
walls and steps, and the neighbours: Pinacoteca, wax museum, chapel, university.

Frame: h.site(29, 39.2225303, 9.1166833): `along` runs north-north-east, `out` east-south-east; the garden side faces `+out`.
"""


def draw(h):
    s = h.site(29, 39.2225303, 9.1166833)
    r = lambda pts, *a: h.part(s.ring(pts), *a)
    lean = r([(-23.1, -3.8), (-19.4, -4.8), (-8.9, -15.1), (-6, -15), (-6, 4.9), (-11.1, 9.6), (-9.9, 13.2), (-17.7, 14.6), (-24.8, 6.9), (-22.3, 4.7), (-20.8, 3.8)],
             0, 14.4, 5.9, 'skillion')
    lean[5] = 169                                                                          # its roof falls to the south
    roof = r([(-6, -15), (-2.2, -14.9), (1.9, -19.2), (23.9, -19), (23.9, 2), (-4, 2), (-6, 3.6)], 11.4, 14.9, 3.2, 'gabled')
    roof[5] = 119
    return {
        'o': [s.ring([(23.9, -.7), (0, -.6), (-11.1, 9.6), (-7.2, 20.9), (.6, 22.2), (-1.5, 35.6), (-6.3, 34.8), (-8.1, 28.6), (-12.4, 27.9), (-16.5, 16.2), (-24.8, 6.9),
                      (-22.3, 4.7), (-20.8, 3.8), (-23.1, -3.8), (-19.4, -4.8), (-8.9, -15.1), (-2.2, -14.9), (1.9, -19.2), (20.4, -18.9), (22.1, -16.4), (23.9, -18.1)])],
        'p': [
            r([(-6, -15), (-2.2, -14.9), (1.9, -19.2), (20.4, -18.9), (22.1, -16.4), (23.9, -18.1), (23.9, -.7), (0, -.6), (-6, 4.9)], 0, 11.4),   # main block
            roof,
            lean,                                                                          # south-west wing
            r([(-9, -9.2), (-2.6, -8.6), (-3, -2.8)], 13, 15.9),                           # light well where the two roofs meet
            r([(-9.9, 13.2), (-7.2, 20.9), (-12.4, 27.9), (-16.5, 16.2), (-17.7, 14.6)], 0, 8.8),   # arm into the garden
            r([(-7.2, 20.9), (.6, 22.2), (-1.5, 35.6), (-6.3, 34.8), (-8.1, 28.6), (-12.4, 27.9)], 0, 8.8),
        ],
        'v': 350,
        'g': ['......##...',
              '....######.',
              '..#########',
              '.##########',
              '####.#.#.##',
              '###########',
              '####.#.#.##',
              '###########'],
    }
