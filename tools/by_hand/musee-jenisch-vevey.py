"""Musée Jenisch Vevey, on the Avenue de la Gare: a stone palace with two end pavilions under tall slate mansards and a lower middle
between them, whose attic is set behind the cornice, with three dormers to the street. Double steps climb to the raised door.

Measured: plan and every roof height, from swisstopo's lidar surface (2024) less its terrain model, above the pavement at the front
(383.0 m above sea): cornice 15.3 m, pavilion mansards break at 20.8 and end in ridges at 21.6 and 22.0, middle roof 19.3 to 20.8.
OpenStreetMap's outline is turned about two degrees and stops some 2 m short at the back, so it is not used; the walls are drawn half a metre inside the
measured cornice edge. Photographs of the front, both corners and the back show the same roofs.
Estimated: the steps, from the front photograph (door sill about 2.3 m) and the aerial; the dormers' widths. Left out: chimney, ornament, garden.

`along` runs south-east with the street front (bearing 123.4), `out` south-west, towards the avenue.
"""
import math

B = 123.4


def draw(h):
    s = h.site(B, 46.46144, 6.84537)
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

    # the two pavilions: walls, cornice, mansard, low hip
    for a0, a1, m, top in ((-26.4, -16, -21, 22), (-1.7, 8.8, 3.4, 21.6)):
        wall(box(a0 + .5, a1 - .5, -21.7, 3.2), 14.7)
        wall(box(a0, a1, -22.2, 3.7), 15.3, 14.7)
        i = box(a0 + .8, a1 - .8, -21.4, 2.9)
        wall(i, 16.3, 15.3)
        e = (a0 + 2.2, a1 - 2.2, -19.6, 1.3)
        slopes((a0 + .8, a1 - .8, -21.4, 2.9), e, 16.3, 20.8)
        slopes(e, (m, m, -15.6, -2.8), 20.8, top)
        # the pediment on the front
        q = h.part(s.ring(box(m - 3.6, m + 3.6, 2.9, 3.6)), 15.3, 16.8, 1.5, 'gabled')
        q[5] = B
        p.append(q)
    # the middle
    wall(box(-16.5, -1.2, -19.9, .9), 14.7)
    wall(box(-16, -1.7, -20.4, 1.4), 15.3, 14.7)
    wall(box(-16.8, -.9, -19.9, .8), 16.3, 15.3)
    plane(box(-18, .4, .1, .8), 16.3, 19.3, 0, 1)
    plane(box(-18, .4, -19.9, -18.6), 16.3, 19.2, 0, -1)
    wall(box(-18, .4, -18.6, .1), 19.2, 16.3)
    plane(box(-18.2, .5, -9.2, .1), 19.3, 20.8, 0, 1)
    plane(box(-18.2, .5, -18.6, -9.2), 19.2, 20.8, 0, -1)
    for a in (-13, -8.8, -4.6):
        wall(box(a - 1, a + 1, 0, .8), 19, 16.3)
    # the shallow centre of the back, with its pediment
    wall(box(-12.4, -5.3, -20.6, -19.9), 15.3)
    q = h.part(s.ring(box(-12.4, -5.3, -20.8, -19.9)), 15.3, 16.9, 1.6, 'gabled')
    q[5] = B
    p.append(q)
    # the steps: landing at the door, a flight to a half landing, a flight each side
    wall(box(-11.6, -6, .9, 2.4), 2.3)
    for i, z in enumerate((1.9, 1.5)):
        wall(box(-11.6, -6, 2.4 + i * .8, 3.2 + i * .8), z)
    wall(box(-11.6, -6, 4, 6.4), 1.1)
    for i, z in enumerate((.8, .5, .2)):
        wall(box(-12.4 - i * .8, -11.6 - i * .8, 4.4, 6.4), z)
        wall(box(-6 + i * .8, -5.2 + i * .8, 4.4, 6.4), z)
    o = [(-25.9, -21.7), (-16.5, -21.7), (-16.5, -19.9), (-12.4, -19.9), (-12.4, -20.6), (-5.3, -20.6), (-5.3, -19.9), (-1.2, -19.9),
         (-1.2, -21.7), (8.3, -21.7), (8.3, 3.2), (-1.2, 3.2), (-1.2, .9), (-6, .9), (-6, 4.4), (-3.6, 4.4), (-3.6, 6.4), (-14, 6.4),
         (-14, 4.4), (-11.6, 4.4), (-11.6, .9), (-16.5, .9), (-16.5, 3.2), (-25.9, 3.2)]
    return {'o': [s.ring(o)], 'p': p, 'v': 12,
            'g': ['###.....###',
                  '###.....###',
                  '###########',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '####...####',
                  '###.....###']}
