"""Pinacoteca cantonale Giovanni Züst, Rancate: a plain three-storey block with a two-storey arched loggia on a cobbled court, and a
lower wing along the court's side. Both roofs are cut lengthwise by a band of high windows: one long slope rises to it from behind,
a short tiled slope falls from its foot to the court.

Measured: plan and every roof height, from swisstopo's lidar surface (2020) less its terrain model, above the court (351.5 m above sea):
block 10.1 m at the back up to 13.0, 10.9 at the foot of the windows, 10.2 at the front eaves; wing 6.2 to 8.5, then 6.6 to 6.1;
the end of the wing 7.9 falling to 5.4. OpenStreetMap's outline agrees within a metre. Photographs from the court and from the church
tower show the same shapes. Estimated from the court photographs: the loggia's openings; its depth (2.5 m) is a guess.
The extension announced in 2024 is not drawn. The dark-roofed house joined to the back is another building. Left out: chimney, air units.

`along` runs north-north-east (bearing 27), `out` east-south-east, towards the court and the street.
"""
import math

B = 27


def draw(h):
    s = h.site(B, 45.871152, 8.968665)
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

    # the block: solid parts either side of the loggia, and behind it
    a0, a1, l0, l1, f, d = -10.1, 9.2, -2.9, 3.7, -3.2, -5.7
    wall(box(a0, a1, -13.2, d), 10)
    wall(box(a0, l0, d, f), 10)
    wall(box(l1, a1, d, f), 10)
    wall(box(l0, l1, d, f), 10, 6.2)
    wall(box(l0, l1, d, f), 3.2, 2.9)
    wall(box(l0, l1, f - .25, f), 4.1, 3.2)
    m = (l0 + l1) / 2
    for z0, z1 in ((0, 2.9), (3.2, 6.2)):
        wall(box(m - .3, m + .3, f - .4, f), z1, z0)
        for e, g in ((l0, 1), (m - .3, -1), (m + .3, 1), (l1, -1)):     # the shoulders of the arches
            for w, z in ((.3, .9), (.9, .35)):
                x = sorted((e, e + g * w))
                wall(box(*x, f - .4, f), z1, z1 - z)
    # its roof: long slope from the back, window band, short slope to the court
    plane(box(-10.5, 9.6, -13.5, -5.6), 10, 13.1, 0, -1)
    wall(box(-10.1, 9.2, -5.7, -5.5), 12.8, 10)
    plane(box(-10.5, 9.6, -5.5, -2.7), 10.1, 10.9, 0, 1)

    # the wing beside the court
    def w(o):
        return -11.4 - .04 * o              # its back wall, which runs a little askew

    def e(o):
        return -3.2 - .07 * o               # and its court wall
    wall([(w(-3.2), -3.2), (e(-3.2), -3.2), (e(8.6), 8.6), (w(8.6), 8.6)], 6)
    plane([(w(-3.2) - .3, -3.2), (-4.7, -3.2), (-5.3, 8.8), (w(8.8) - .3, 8.8)], 6.1, 8.6, -1, 0)
    plane([(-4.7, -3.2), (e(-3.2) + .5, -3.2), (e(8.8) + .5, 8.8), (-5.3, 8.8)], 6, 6.7, 1, 0)
    # the low piece with a gable, and the end that slopes to the garden
    wall([(w(8.6), 8.6), (e(8.6), 8.6), (e(12.2), 12.2), (w(12.2), 12.2)], 5.4)
    plane([(w(8.8) - .3, 8.8), (-8, 8.8), (-8, 12.2), (w(12.2) - .3, 12.2)], 5.4, 6.9, -1, 0)
    plane([(-8, 8.8), (e(8.8) + .4, 8.8), (e(12.2) + .4, 12.2), (-8, 12.2)], 5.4, 6.9, 1, 0)
    wall([(w(12.2), 12.2), (e(12.2), 12.2), (e(19.4), 19.4), (w(19.4), 19.4)], 5.3)
    plane([(w(12.1) - .3, 12.1), (e(12.1) + .3, 12.1), (e(19.7) + .3, 19.7), (w(19.7) - .3, 19.7)], 5.3, 8, 0, 1)
    o = [(a0, -13.2), (a1, -13.2), (a1, f), (e(-3.2), f), (e(19.4), 19.4), (w(19.4), 19.4), (w(-3.2), f), (a0, f)]
    return {'o': [s.ring(o)], 'p': p, 'v': 270,
            'g': ['...########',
                  '...#.#.#.#.',
                  '...########',
                  '####...####',
                  '#.##...##.#',
                  '######.####',
                  '####.#.####',
                  '####.#.##.#',
                  '###########',
                  '####.#.####',
                  '####.#.##.#']}
