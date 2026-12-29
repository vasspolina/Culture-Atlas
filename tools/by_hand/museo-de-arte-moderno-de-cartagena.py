"""Museo de Arte Moderno de Cartagena, Plaza de San Pedro Claver: the old customs house and the warehouse beside it.

Two buildings under one white roof (donde.co and the Michelin guide give the two: a 17th-century customs house and
warehouses added later). Measured: both plans, from OpenStreetMap (12.6 and 14 m of front, 29 m deep), and the rooflights
and roof slopes from Esri World Imagery. From photographs of the plaza front (Flickr): two storeys behind a low coping
with finials, plain wall on the east half, broad pilasters on the west half and its corner.
Estimated: heights, from people at the doors. The tiled house with balconies to the east is a separate building.
`along` runs east, `out` runs south from the pin; the front on the plaza is on the north.
"""


def draw(h):
    s = h.site(90)
    part = h.part
    R = lambda *q: s.ring([(x, -y) for x, y in q])
    # Edges of the two halves at the front (y about 14.6) and the back (y about -15); f = 0 front, 1 back.
    def X(e, f):
        a, b = {'w': (-21.2, -19.3), 'm': (-8.1, -4.5), 'e': (4.4, 8.2)}[e]
        return a + (b - a) * f
    def strip(e0, d0, e1, d1, f0, f1):
        y = lambda f: 14.5 - 29.5 * f
        return R((X(e0, f0) + d0, y(f0)), (X(e1, f0) + d1, y(f0)), (X(e1, f1) + d1, y(f1)), (X(e0, f1) + d0, y(f1)))
    p = [part(strip('w', 0, 'm', 0, 0, 1), 0, 8.4),
         part(strip('m', 0, 'e', 0, 0, 1), 0, 8.4),
         part(strip('w', .6, 'm', -.1, .02, .98), 8.4, 9.3, 0.9, 'gabled'),
         part(strip('m', .1, 'e', -.5, .02, .98), 8.4, 9.3, 0.9, 'gabled')]
    # Coping round the front and the west side.
    p.append(part(strip('w', -.2, 'e', 0, -.006, .02), 8.4, 9.1))
    p.append(part(strip('w', -.2, 'w', .5, 0, 1), 8.4, 9.1))
    # Finials over the front.
    for e, d in (('m', 3.2), ('m', 6.4), ('m', 9.6)):
        p.append(part(strip(e, d - .3, e, d + .3, -.006, .02), 9.1, 9.9, 0.4, 'pyramidal'))
    # Pilasters on the west half, front and corner.
    for d in (0, 4.2, 8.4, 12.2):
        p.append(part(strip('w', d - .15, 'w', d + .75, -.015, .01), 0, 9.3))
    for f in (.2, .4, .6, .8):
        p.append(part(strip('w', -.35, 'w', .1, f, f + .03), 0, 8.4))
    # Tiled hoods over the upper windows, and the three rooflights.
    for d in (3.0, 7.4):
        p.append(part(strip('m', d, 'm', d + 2.4, -.025, 0), 6.9, 7.2))
    for d, f in ((4.0, .27), (8.6, .47), (4.6, .74)):
        p.append(part(strip('m', d, 'm', d + 1.8, f, f + .13), 8.6, 9.6))
    o = R((-21.2, 14.1), (-8.1, 14.6), (4.4, 14.9), (8.2, -14.6), (-4.5, -14.9), (-19.3, -15.4))
    mark = ['..#..#..#..',
            '###########',
            '#......#..#',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '#......#..#',
            '#.##...#..#',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '#####.#####']
    return {'o': [o], 'p': p, 'v': 160, 'g': mark}
