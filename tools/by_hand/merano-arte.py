"""Merano Arte / Kunst Meran, Via Portici (Laubengasse) 163, Merano: the Hallerhaus, one of the narrow, 40 m deep houses of the arcaded street, with
two arches and a bay window to the street and new roofs, a roof terrace among them, behind. By the museum's own page the whole house is the Kunsthaus, with
its cafe, shop and a studio flat.

Measured, from the province's open 0.5 m lidar surface and building outlines: the plan and every roof level, above the street at the door: front eaves 10.1 m,
the front roof rising to 14, a step to the ridge at 16.5, then down to a long flat roof at 14.3 and a terrace at 10.5 over the back.
Estimated, from street photographs: the two arches, the depth of the arcade and the bay window.
Left out: the low glass addition at the back, and the neighbours: the street is built solid on both sides.

`along` runs east with the street (bearing 103.8), `out` south, away from the street; the front is the end at -17.
"""


def draw(h):
    s = h.site(103.8, 46.671505, 11.1623)
    r, b, part = s.ring, s.box, h.part
    N, S = 13.8, 193.8

    def lean(ring, low, high, falls):
        q = part(r(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = falls
        return q
    F = 10.1
    # the street end: piers, the wall over the arches, the house behind the arcade
    p = [part(b(-4.7, 2.8, -17, -13.2), 4.6, F), part(b(-5.1, 2.8, -13.2, -5.4), 0, F)]
    for a0, a1 in ((-4.7, -4), (-1.4, -.5), (2.1, 2.8)):
        p += [part(b(a0, a1, -17, -16), 0, 3.2), part(b(max(-4.7, round(a0 - .4, 2)), min(2.8, round(a1 + .4, 2)), -17, -16), 3.2, 4.1),
              part(b(max(-4.7, round(a0 - .8, 2)), min(2.8, round(a1 + .8, 2)), -17, -16), 4.1, 4.6)]
    p += [part(r([(-1.8, -17), (-1.4, -17.8), (-.4, -17.8), (0, -17)]), 4.8, 8.6)]
    # roofs, front to back
    p += [lean([(-4.7, -17.5), (2.8, -17.5), (2.8, -5.4), (-5.2, -5.4)], F, 14, N),
          part(r([(-5.2, -5.4), (2.8, -5.4), (3, 1.8), (-5.5, 1.8)]), 0, 14.4),
          lean([(-5.2, -5.4), (2.8, -5.4), (3, 1.8), (-5.5, 1.8)], 14.4, 16.5, S),
          part(r([(-5.5, 1.8), (3, 1.8), (2.9, 14.5), (-5.8, 14.5)]), 0, 14.3), part(r([(-5.8, 14.5), (2.9, 14.5), (3.1, 21.8), (-5.7, 21.8)]), 0, 10.5)]
    return {'o': [r([(-4.7, -17), (2.8, -17), (3, 1.8), (2.9, 14.5), (3.1, 21.8), (-5.7, 21.8), (-5.8, 14.5), (-5.5, 1.8), (-5.1, -13)])], 'p': p, 'v': 194,
            'g': ['...........',
                  '...#####...',
                  '..#######..',
                  '..#.###.#..',
                  '..###.###..',
                  '..###.###..',
                  '..#######..',
                  '..#..#..#..',
                  '..#..#..#..',
                  '..#..#..#..',
                  '...........']}
