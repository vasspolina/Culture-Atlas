"""PAC, Padiglione d'Arte Contemporanea, Via Palestro 14, Milan: Ignazio Gardella's pavilion beside the Villa Reale.

A hall under five glazed pitched roofs behind the blind wall on Via Palestro, a two-level gallery with a roof folded
inwards and a glass front on the garden, and the low tiled block on the entrance court.

Measured: the plan and heights from the Lombardy region's town map (street wall 7.6 m, garden gallery 8.9 m, entrance
block 6.7 m at the eaves). The roofs' forms are read off the region's aerials of 2015 and 2021 and Gardella's own two
cross-sections, whose 10 m scale bar gives the same eaves for the entrance block (6.8 m); from them come the glazed roofs' ridges
(8.0 m) and valleys (6.2 m), the entrance block's ridge (8.0 m) and the valley in the gallery's roof (about 7.4 m).
Estimated: how far the gallery's roof stands out over the garden, about 1.3 m, from the two aerials.
OpenStreetMap's outline agrees within 0.6 m. Left out: the garden wall that runs on west along the street, the lattice
on the gallery front and the sculptures. The Villa Reale next door is gam-milano.py; the two stand 13 m apart.

Frame: `along` runs east-south-east (114 degrees) with the garden front; `out` runs to the garden, away from the street.
"""


def draw(h):
    b = 114
    s = h.site(b, 45.4728, 9.1991)
    wall = lambda a: -5.0 - (a + 24.6) * 19.7 / 40.6      # the inside line of the slanting street wall

    def slope(pts, base, top, rise, way):
        return [[s.ring(pts)], base, top, rise, 'skillion', (b + way) % 360, 0]
    p = [
        h.part(s.ring([(-24.6, wall(-24.6)), (12.4, wall(12.4)), (12.4, 7), (-24.6, 7)]), 0, 6.2),                      # the hall
        h.part(s.ring([(-24.6, wall(-24.6)), (16.0, wall(16.0)), (16.0, wall(16) + .9), (-24.6, wall(-24.6) + .9)]), 0, 7.6),   # street wall
        h.part(s.box(-24.6, -24.1, wall(-24.6) + .5, 7), 0, 7.6),                                                         # west end wall
        h.part(s.box(-24.6, 13.5, 7, 12.4), 0, 7.4),                                                                      # garden gallery
        slope([(-24.6, 7), (13.5, 7), (13.5, 10.3), (-24.6, 10.3)], 7.4, 8.4, 1.0, 90),                                   # its folded roof
        slope([(-24.6, 10.3), (12.4, 10.3), (12.4, 13.7), (-24.6, 13.7)], 7.4, 8.9, 1.5, 270),
        h.part(s.box(12.4, 13.5, 10.3, 12.4), 0, 8.4),                                                                    # its end pier
        h.part(s.ring([(12.4, wall(12.4) + .4), (16.0, -24.7), (18.3, -24.8), (18.3, 5.8), (12.4, 5.8)]), 0, 6.7),        # entrance block
        slope([(15.4, wall(15.4)), (18.8, -24.8), (18.8, 6.3), (15.4, 2.9)], 6.5, 8.0, 1.3, 0),
        slope([(12.4, wall(12.4) + .4), (15.4, wall(15.4)), (15.4, 2.9), (12.4, 5.9)], 6.5, 8.0, 1.3, 180),
        slope([(12.0, 6.3), (15.4, 2.9), (18.8, 6.3)], 6.5, 8.0, 1.3, 90),
    ]
    w = 36.5 / 5
    for i in range(5):                                                                                                    # the five glazed roofs
        a0 = -24.1 + i * w
        a1, m = a0 + w, a0 + w / 2
        p += [slope([(a0, wall(a0) + .9), (m, wall(m) + .9), (m, 7), (a0, 7)], 6.2, 8.0, 1.8, 180),
              slope([(m, wall(m) + .9), (a1, wall(a1) + .9), (a1, 7), (m, 7)], 6.2, 8.0, 1.8, 0)]
    o = [s.ring([(-24.6, -5.0), (16.0, -24.7), (18.3, -24.8), (18.3, 5.8), (13.5, 5.8), (13.5, 12.4), (-24.6, 12.4)])]
    return {'o': o, 'p': p, 'v': 0, 'g': [
        '.#.#.#.#.#.',
        '###########',
        '###########',
        '...........',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#..#..#..#.',
        '#..#..#..#.',
        '###########']}
