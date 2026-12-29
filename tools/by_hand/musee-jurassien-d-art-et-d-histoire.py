"""Musee jurassien d'art et d'histoire, Delemont: four pieces in one row on the old town wall. The white town house of the 18th century (rue du 23-Juin
52) under a tall clipped-gable roof, the long former gendarmerie with a small pediment, the town gate Porte de Porrentruy with its pyramid roof, and a
round wall tower behind. The museum opened here in 1922 and took in the gate and the gendarmerie between 1953 and 1973 (its own history page).

Measured: plan and every roof height, from swisstopo's lidar surface (2022) less its terrain model, above the square (431.9 m above sea, between the
0.3 m higher paving at the white house and the 0.3 m lower paving at the gendarmerie): white house eaves 11.3 m, ridge 18.5; gendarmerie 10.3 and
14.1; gate eaves 12, tip 17.3; round tower eaves 13.2, tip 16.4. The street behind the wall lies about 2 m lower, which is not drawn.
OpenStreetMap's outlines are up to three metres off and are not used.
Estimated from photographs of the square and of the outer side: the gate's arch (4.2 m wide, 4.7 high), the width of the tower's shaft and gallery.
Left out: the neighbouring house in the Ruelle du Cheval-Blanc that the museum also took over (not identified), dormers, chimneys, the fountain.

`along` runs north-north-west with the fronts (bearing 336.6), `out` east-north-east, towards the square.
"""
import math

B = 336.6


def draw(h):
    s = h.site(B, 47.36447, 7.34193)
    p = []

    def box(a0, a1, o0, o1):
        return [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]

    def wall(ring, top, base=0):
        p.append(h.part(s.ring(ring), base, top))

    def plane(ring, low, high, a, o):
        """A roof slope from `low` up to `high`, falling towards (a, o)."""
        q = h.part(s.ring(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)

    # the white house
    a0, a1 = 1.2, 12.6
    wall(box(1.3, 12.3, -5.1, 9.9), 10)
    wall(box(1.3, 12.3, 6, 9.9), 11, 10)
    wall(box(a0, a1, 7, 10.4), 11.3, 11)
    plane(box(a0, a1, 7, 10.4), 11.3, 13, 0, 1)
    wall(box(1.3, 12.3, 0, 7), 13, 10)
    plane(box(a0, a1, 4.8, 7), 13, 15.8, 0, 1)
    wall(box(1.3, 12.3, 0, 4.8), 15.8, 13)
    plane(box(a0, a1, -5.6, 0), 10, 15.8, 0, -1)
    r0, r1 = (3.7, 2.6), (10.4, 2.6)
    plane([(a0, 4.8), (a1, 4.8), r1, r0], 15.8, 18.5, 0, 1)
    plane([(a0, 0), (a1, 0), r1, r0], 15.8, 18.5, 0, -1)
    plane([(a0, 0), (a0, 4.8), r0], 15.8, 18.5, -1, 0)
    plane([(a1, 0), (a1, 4.8), r1], 15.8, 18.5, 1, 0)
    # the gendarmerie
    wall(box(-10.4, 1.3, -5.1, 2.8), 10.1)
    plane(box(-10.4, 1.2, -.7, 3.2), 10.1, 14.1, 0, 1)
    plane(box(-10.4, 1.2, -5.5, -.7), 10.1, 14.1, 0, -1)
    q = h.part(s.ring(box(-7.8, -2.2, .6, 3.3)), 10.3, 12.7, 2.4, 'gabled')
    q[5] = B
    p.append(q)
    # the gate: two piers, an arch in two steps, the tower above, its roof
    g0, g1, o0, o1 = -17.5, -10.4, -4.7, 3
    wall(box(g0, -16.6, o0, o1), 4.7)
    wall(box(-12.4, g1, o0, o1), 4.7)
    wall(box(-16.6, -15.9, o0, o1), 4.7, 3.2)
    wall(box(-13.1, -12.4, o0, o1), 4.7, 3.2)
    wall(box(g0, g1, o0, o1), 12, 4.7)
    c, t = box(g0 - .4, g1 + .4, o0 - .4, o1 + .4), (-13.9, -.8)
    for i, d in enumerate(((0, -1), (1, 0), (0, 1), (-1, 0))):
        plane([c[i], c[(i + 1) % 4], t], 12, 17.3, *d)
    # the round tower on the wall
    p.append(h.part(s.circle(5.8, -6.4, 2.4, 20), 0, 11.2))
    p.append(h.part(s.circle(5.8, -6.4, 2.7, 8), 11.2, 13.2))
    p.append(h.part(s.circle(5.8, -6.4, 3, 8), 13.2, 16.4, 3.2, 'cone'))
    o = [(-17.5, -4.7), (-10.4, -4.7), (-10.4, -5.1), (3.6, -5.1), (3.4, -6.4), (4.1, -8.1), (5.8, -8.8), (7.5, -8.1), (8.2, -6.4), (8, -5.1), (12.3, -5.1),
         (12.3, 9.9), (1.3, 9.9), (1.3, 2.8), (-10.4, 2.8), (-10.4, 3), (-17.5, 3)]
    return {'o': [s.ring(o)], 'p': p, 'v': 250,
            'g': ['.......###.',
                  '.#....#####',
                  '###...#####',
                  '###.#.#####',
                  '###########',
                  '#.##.##.#.#',
                  '###########',
                  '#.##.##.#.#',
                  '###########',
                  '#.##.##.#.#',
                  '#.#########']}
