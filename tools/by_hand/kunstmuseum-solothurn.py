"""Kunstmuseum Solothurn (opened 1902): a long two-storey house across the head of its park, with a taller entrance block crowned by a balustrade in the
middle, a hip-roofed pavilion at each end, glazed roofs over the galleries between them, and a stair hall with a small rear bay towards Werkhofstrasse.

Measured: plan and every roof height, from swisstopo's lidar surface (2023) less its terrain model, above the path at the front (448.4 m above sea):
eaves 15.4 m along the galleries and 16.2 on the pavilions, gallery ridge 19.3, pavilion ridges 18.5; entrance cornice 17.1, balustrade 19.5; stair hall
16.4 to 19.1. The aerial leans and OpenStreetMap's outline is about a metre off, so neither is used.
Estimated from photographs of the front: the entrance block's stone ground storey (9.2 m), the depth of the cornices, the steps at the door.
Left out: half columns, statues, roof lights' frames, chimneys, the pool and terrace in the park.

`along` runs east-north-east with the front (bearing 65.3), `out` south-south-east, towards the park.
"""
import math

B = 65.3


def draw(h):
    s = h.site(B, 47.210339, 7.537453)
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

    def slopes(b, t, low, high):
        """Four slopes from the box `b` up to the box `t` inside it (a line for a hipped ridge)."""
        b, t = box(*b), box(*t)
        for i, d in enumerate(((0, -1), (1, 0), (0, 1), (-1, 0))):
            j = (i + 1) % 4
            r = [b[i], b[j], t[j]] + ([t[i]] if t[i] != t[j] else [])
            plane(r, low, high, *d)

    # the end pavilions
    for a0, a1 in ((-26.8, -18.7), (22.6, 30.7)):
        m = (a0 + a1) / 2
        wall(box(a0 + .6, a1 - .6, -8.1, 10.1), 15.8)
        wall(box(a0, a1, -8.7, 10.7), 16.2, 15.8)
        slopes((a0, a1, -8.7, 10.7), (m, m, -4.7, 6.7), 16.2, 18.5)
    # the galleries between: flat roof at the back, glazed roof in front
    for a0, a1, r0, r1 in ((-19.3, -4.4, -22, -4.2), (8.6, 23.2, 8.6, 26)):
        wall(box(a0, a1, -7.6, 9.5), 15)
        wall(box(a0, a1, -8.2, 10.2), 15.4, 15)
        wall(box(a0, a1, -8, -.8), 15.6, 15.4)
        plane(box(a0, a1, 7.2, 10.2), 15.4, 16.7, 0, 1)
        plane(box(r0, r1, -.8, 3.7), 15.8, 19.3, 0, -1)
        plane(box(r0, r1, 4.7, 7.2), 16.7, 19.3, 0, 1)
        wall(box(r0, r1, 3.7, 4.7), 19.3, 15.4)
    # the entrance block: ground storey, upper storey, cornice, glazed roof, balustrade
    wall(box(-4.9, 9.1, -1, 12.7), 9.2)
    wall(box(-4.5, 8.7, -1, 12.3), 16.6, 9.2)
    wall(box(-5, 9.2, 5.5, 13.1), 17.1, 16.6)
    plane(box(-4.2, 8.6, -.8, 3.7), 16.6, 19.3, 0, -1)
    wall(box(-4.2, 8.6, 3.7, 6.2), 19.3, 16.6)
    plane(box(-3.6, 8, 6.2, 10.6), 17.5, 19.3, 0, 1)
    wall(box(-3.6, 8, 10.6, 11.7), 17.5, 17.1)
    wall(box(-4.3, 8.7, 11.7, 12.4), 19.5, 17.1)
    wall(box(-4.3, -3.6, 6.2, 11.7), 19.5, 17.1)
    wall(box(8, 8.7, 6.2, 11.7), 19.5, 17.1)
    # the steps at the door
    for i in range(3):
        wall(box(-.6 - i * .4, 4.8 + i * .4, 12.7, 13.6 + i * .7), .9 - i * .3)
    # the stair hall and its bay
    wall(box(-5.7, 9, -9.3, -1), 16)
    wall(box(-6.3, 9.6, -9.9, -1), 16.4, 16)
    slopes((-6.3, 9.6, -9.9, -.9), (-1.2, 4.6, -5.2, -5.2), 16.4, 19.1)
    wall(box(-2.8, 6.2, -12.6, -9), 15.2)
    wall(box(-3.2, 6.6, -13, -9), 15.6, 15.2)
    c, r = box(-3.2, 6.6, -13, -8), ((1.7, -10.6), (1.7, -7))
    plane([c[0], c[1], r[0]], 15.6, 17.4, 0, -1)
    plane([c[1], c[2], r[1], r[0]], 15.6, 17.4, 1, 0)
    plane([c[3], c[0], r[0], r[1]], 15.6, 17.4, -1, 0)
    o = [(-26.2, -8.1), (-19.3, -8.1), (-19.3, -7.6), (-5.7, -7.6), (-5.7, -9.3), (-2.8, -9.3), (-2.8, -12.6), (6.2, -12.6), (6.2, -9.3), (9, -9.3), (9, -7.6),
         (23.2, -7.6), (23.2, -8.1), (30.1, -8.1), (30.1, 10.1), (23.2, 10.1), (23.2, 9.5), (9.1, 9.5), (9.1, 12.7), (5.6, 12.7), (5.6, 15), (-1.4, 15),
         (-1.4, 12.7), (-4.9, 12.7), (-4.9, 9.5), (-19.3, 9.5), (-19.3, 10.1), (-26.2, 10.1)]
    return {'o': [s.ring(o)], 'p': p, 'v': 320,
            'g': ['....###....',
                  '....###....',
                  '###########',
                  '#.###.###.#',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '#####.#####',
                  '....###....']}
