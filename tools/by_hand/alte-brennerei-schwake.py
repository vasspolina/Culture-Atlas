"""Alte Brennerei Schwake, Liebfrauenstrasse 6, Ennigerloh: the former distillery, two brick wings of two storeys under steep tiled
roofs that meet at a forecourt, the loading gable over the forecourt door, made a culture centre in the 1980s.

Measured: plans from North Rhine-Westphalia's open building model (LoD2), eaves, ridges and dormer heights from the state's 0.5 m surface
model (west wing eaves 7.8 m and ridge 12.5 m, north wing 8 m and 12 m, loading gable 11.4 m), dormers placed from the state aerial.
Seen: the south gable, the forecourt fronts of both wings; the street and garden sides only from above. Estimated: the eaves of the
two cross gables. The free-standing chimney, the lift and glass shelter behind the north wing (not clear from above) and the well,
lamps and planting are left out. Level 0 is the forecourt, about 105 m above sea; the street to the west lies up to 0.8 m lower.

`along` runs with the north wing (bearing 98.6), `out` runs south across the forecourt to the road.
"""


def draw(h):
    s = h.site(98.6, 51.8367, 8.02333)
    b, r, part = s.box, s.ring, h.part

    def roof(ring, base, top, rise, shape, d):
        q = part(ring, base, top, rise, shape)
        q[5] = d % 360
        return q

    def w(t0, t1, s0, s1):
        """a box in the west wing: t along its ridge from the north end, s across it towards the forecourt"""
        return r([(-13.75 + .337 * t + .9415 * x, .6 + .9415 * t - .337 * x) for t, x in ((t0, s0), (t1, s0), (t1, s1), (t0, s1))])

    west, north = 168.9, 98.6
    wing = w(0, 28.8, -4.86, 4.86)
    p = [part(wing, 0, 7.8), roof(wing, 7.8, 12.5, 4.7, 'gabled', west + 90)]
    # the north wing, its ridge running on to the ridge of the west wing
    bar = r([(-9.1, -.65), (12.1, -.55), (12.0, 10.0), (-5.1, 9.8)])
    p += [part(bar, 0, 8.0), roof(b(-11.6, 12.1, -.6, 9.95), 8.0, 12.0, 4.0, 'gabled', north + 90)]
    # loading gable
    p += [part(b(1.2, 5.0, 8.0, 10.1), 7.4, 9.7), roof(b(.8, 5.4, 4.7, 11.0), 9.7, 11.4, 1.7, 'gabled', north)]
    # dormers to the garden and to the street
    p += [roof(b(a0, a1, .2, 3.7), 8.0, 11.0, .5, 'skillion', north - 90) for a0, a1 in
          ((-7.1, -5.4), (-2.2, -.4), (.9, 2.7), (4.3, 6.1), (9.1, 10.9))]
    p += [roof(w(t - .9, t + .9, -4.5, -1.3), 7.8, 11.3, 1.2, 'skillion', west + 90) for t in (5.3, 16.4, 19.6, 23.6)]
    p += [part(w(8.8, 12.2, -5.0, -2), 0, 9.9), roof(w(8.6, 12.4, -5.2, -.9), 9.9, 11.5, 1.6, 'gabled', west)]
    mark = ['...........',
            '..#........',
            '.###...#...',
            '#####.###..',
            '###########',
            '#.#.#######',
            '#####.#.#.#',
            '#.#.#######',
            '#####.#.#.#',
            '#.#.###.#.#',
            '###########']
    # From the road to the south-east: the south gable on the left, the forecourt and the loading gable behind it.
    return {'o': [wing, bar], 'p': p, 'v': 345, 'g': mark}
