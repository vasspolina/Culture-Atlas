"""Museo Nacional de Arqueologia Subacuatica (ARQVA), Cartagena, by Guillermo Vazquez Consuegra, opened 26 November 2008
(turismoregiondemurcia.es): two long low buildings on the quay, with the exhibition rooms below the paving between them.

The straight one, along the street, is a concrete bar 145 m long, open under its west end, with two sawtooth roof lights that rise
from nothing at the west to their full height near the east end. The other is a folded bar in concrete, metal louvres and glass whose
walls lean out towards the harbour.

Sources: photographs, plans, sections and the model published by metalocus.es; the Catastro's outline; IGN's aerial photograph and
lidar heights. Measured, to about half a metre: the plan, straight bar 7.5 m, roof lights up to 10.9 m, folded bar 8.2 to 9.2 m.
Estimated: the lean of the folded bar (read off the section), the opening under the west end, the walls of the open yard at the
east end. Left out: everything below the paving (halls, ramp), the large letters, plant on the roof.

Frame: h.site(87.4) at 37.597778, -0.980833: `along` runs east with the street, `out` south to the harbour, in metres.
"""


def draw(h):
    s = h.site(87.4, 37.597778, -0.980833)
    P, b, r = h.part, s.box, s.ring
    p = [
        # straight bar
        P(r([(-59, -11.2), (66.8, -11.2), (66.8, -1), (-59, -1)]), 0, 7.5),
        P(r([(-78.5, -11.2), (-59, -11.2), (-59, -1), (-77.2, -1)]), 3.4, 7.5),
        P(r([(-75, -10.6), (-59, -10.6), (-59, -2.4), (-74, -2.4)]), 0, 3.4),
        P(b(66.8, 69.8, -11.2, -10.6), 0, 6.8), P(b(69.2, 69.8, -10.6, -1.6), 0, 6.8), P(b(66.8, 69.8, -1.6, -1), 0, 6.8)]
    # roof lights: upright to the north, falling to the south
    n, a0, a1 = 7, -62, 52
    for i in range(n):
        x0, x1 = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n
        z = .35 + 3.05 * (i + .5) / (n - .5)
        for o0, o1 in ((-5.6, -3.3), (-3.3, -1)):
            q = P(b(x0, x1, o0, o1), 7.5, round(7.5 + z, 1), round(7.5 + z, 1) - 7.5, 'skillion')
            q[5] = 177.4
            p.append(q)
    # folded bar, leaning out
    north = [(-38.5, 14.4), (-13.3, 18.9), (3.3, 18.4), (8.7, 17.4), (30.9, 6.4), (59.3, 8.9), (68, 5.4)]
    south = [(64.6, 12.6), (58, 15.8), (33.3, 13.9), (13.2, 26.2), (-12.7, 25.2), (-39.4, 19.4)]
    full = north + south
    for z0, z1, d in ((0, 3, 1.1), (3, 6, .55), (6, 8.8, 0)):
        p.append(P(r(north + [(a, o - d) for a, o in south]), z0, z1))
    return {'o': [r([(-78.5, -11.2), (69.8, -11.2), (69.8, -1), (-77.2, -1)]), r(full)], 'p': p, 'v': 325, 'g': [
        '...........',
        '.......####',
        '..#########',
        '###########',
        '##.########',
        '...........',
        '.......####',
        '......#####',
        '#########..',
        '########...',
        '...........']}
