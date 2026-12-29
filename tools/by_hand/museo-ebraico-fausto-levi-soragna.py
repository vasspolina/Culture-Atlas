"""Museo Ebraico Fausto Levi and the synagogue of Soragna, Via Cavour 43, Soragna (the old "Casa Grande delli Hebrei";
the synagogue inside it opened in 1855).

A three-storey town house of five bays in a terrace; the prayer room lies at the back, under the same rear roof.
Sources: photographs of the street front from the south-west (aejm.org, whichmuseum) and the Esri aerials.

Plan: OpenStreetMap's outline (front 15 m; the photographs give the same ratio to the houses beside it). Heights: the
region's survey map gives 14 m for the house (through EUBUCCO v0.2) and 13 for its neighbours; fitting the camera of
two photographs to the front gives the wall top at 11.7 and 12.6 above the street. Drawn: eaves 12, ridge 14. The front
roof falls to the street and ends in a small step above the lower rear roof, as the aerials show. Estimated: the step
(0.8 m), the rear roof's slope and its eaves (10.3 m).
`along` runs south down the street front from its north corner, `out` to the west, over the street.
"""


def draw(h):
    s = h.site(195.4, 44.92725, 10.123)
    A, B, C, D, F, G = (-9.1, 7.7), (-9.4, 1.2), (-6.8, 1.2), (-6.8, -11.2), (5.2, -11.2), (5.9, 7.7)
    N, M = (-6.8, -.5), (5.6, -.5)                                 # the ends of the ridge
    a = h.part(s.ring([A, B, C, N, M, G]), 0, 14, 2, 'skillion')
    a[5] = 285.4
    b = h.part(s.ring([N, D, F, M]), 0, 13.2, 2.9, 'skillion')
    b[5] = 105.4
    # Its mark: the five-bay front with its door in the middle.
    g = ['###########', '...........', '.#.#.#.#.#.', '.#.#.#.#.#.', '...........', '.#.#.#.#.#.', '.#.#.#.#.#.', '...........',
         '.#.#.#.#.#.', '.....#.....', '.....#.....']
    return {'o': [s.ring([A, B, C, D, F, G])], 'p': [a, b], 'v': 75, 'g': g}
