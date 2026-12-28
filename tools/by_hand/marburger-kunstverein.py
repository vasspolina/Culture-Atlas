"""Marburger Kunstverein, Gerhard-Jahn-Platz 5, Marburg: the exhibition building the city put up for it in 1999/2000
(the Kunstverein's own site), foyer and hall on the ground floor, gallery and second hall above. It is built against the
Cineplex cinema, a separate address behind it, which is left out (architektur-bildarchiv.de names both, 2000).

A glass entrance hall with a sharp corner faces the Biegenstrasse to the north-west; behind it a long yellow-rendered
block, almost without windows, steps forward along the lane to the south-west, with a narrow upright strip of dark glass
where the two meet. One flat roof.

Measured: Hesse's open 1 m surface and terrain models (roof 12.4 m above the square at the entrance, level all over); the
walls from the state's building model (LoD2, DEHE06210000Eb4X), which agree with the surface model; OpenStreetMap way
408851796 is about a metre off. Photographs seen: the entrance corner from the square (four), the block from across the
Biegenstrasse. Estimated: the strip of dark glass (1.3 m wide). Left out: the metal sunshades round the top.

Frame: h.site(131.5, 50.808738, 8.773141), the record's pin: `along` runs south-east from the entrance front, `out`
south-west, towards the lane.
"""


def draw(h):
    s = h.site(131.5, 50.808738, 8.773141)
    P = [
        h.part(s.ring([(-6.2, 2.4), (-4.7, -10.9), (6.7, -10.7), (6.7, 1.5)]), 0, 12.4),          # glass entrance hall
        h.part(s.ring([(6.7, 3.6), (6.7, -10.7), (8, -10.7), (8, 3.6)]), 0, 12.4),                # strip of dark glass
        h.part(s.ring([(8, 4.6), (8, -10.7), (37.7, -10.1), (37.4, 2.7)]), 0, 12.4),              # the halls
    ]
    return {
        'o': [s.ring([(-6.2, 2.4), (-4.7, -10.9), (37.7, -10.1), (37.4, 2.7), (8, 4.6), (8, 3.6), (6.7, 3.6), (6.7, 1.5)])],
        'p': P,
        'v': 97,
        'g': ['######.....',
              '#.#.#######',
              '#######...#',
              '#.#.###...#',
              '#######...#',
              '#.#.###...#',
              '#######...#',
              '#.#.###...#',
              '###########'],
    }
