"""Villa Necchi Campiglio, Via Mozart 14, Milan: the house Piero Portaluppi designed for the Necchi Campiglio family, now
the FAI's house museum.

Measured: the plan and the eaves from the Lombardy region's town map (its building volumes: 11.6 m for the two main
floors on their tall basement, 15.3 m for the attic floor set back from the garden front, 7.5 m for the glazed veranda);
OpenStreetMap's outline agrees within 0.3 m. The roofs' ridges, hips and overhangs are read off the region's aerials of
2015 and 2021, which lean opposite ways. Photographs show the pool front with its round canopy and the north end.
Estimated: the roofs' pitch (about 17 degrees; the ridges are hardly seen from the garden), the canopy's height (about
6.9 m) and size, the steps, and the veranda's width, scaled from photographs. The region's map gives the 7.5 m strip the
whole width of the north end; photographs show the veranda at its western corner only, and that is drawn.
Left out: the pool, the gatehouse, the glass-roofed cafe and the pergola over the veranda.

Frame: `along` runs south-south-east (168 degrees) with the pool front; `out` runs west-south-west, to the pool.
"""
import math


def draw(h):
    s = h.site(168, 45.4683, 9.2018)
    b = 168

    def slope(pts, base, top, rise, way):     # one roof plane; way: along or out degrees from `along` it falls toward
        return [[s.ring(pts)], base, top, rise, 'skillion', (b + way) % 360, 0]

    def half(a, o, ra, ro):                   # half an ellipse standing out from the front
        return s.ring([(a + ra * math.cos(math.pi * i / 12), o + ro * math.sin(math.pi * i / 12)) for i in range(13)])
    N, S, W, E = 180, 0, 90, 270
    e, z = 11.3, 11.6
    p = [
        h.part(s.ring([(-15.6, -9.5), (3.7, -9.5), (3.7, 3.3), (18.4, 3.3), (18.4, 9.2), (-2.4, 9.2), (-2.4, 7.5), (-15.6, 7.5)]), 0, z),
        # the north half's roof, hipped at its end
        slope([(-16.6, -10.4), (3.7, -10.4), (3.7, -1), (-7.2, -1)], e, z + 3, 3, E),
        slope([(-16.6, 8.4), (-7.2, -1), (3.7, -1), (3.7, 8.4)], e, z + 3, 3, W),
        slope([(-16.6, -10.4), (-7.2, -1), (-16.6, 8.4)], e, z + 3, 3, N),
        # the roof between the pool front and the attic
        slope([(-3.4, 10.2), (3.5, 3.3), (12.4, 3.3), (19.3, 10.2)], e, z + 2.2, 2.2, W),
        slope([(19.3, 10.2), (12.4, 3.3), (19.3, 3.3)], e, z + 2.2, 2.2, S),
        slope([(-3.4, 10.2), (-3.4, 3.3), (3.5, 3.3)], e, z + 2.2, 2.2, N),
        # the attic floor, flush on the east, and its roofs
        h.part(s.ring([(3.7, -9.5), (21.5, -9.5), (21.5, -0.3), (18.4, -0.3), (18.4, 3.3), (3.7, 3.3)]), 0, 15.3),
        [[s.box(2.8, 19.3, -10.4, 4.2)], 15.0, 17.5, 2.2, 'hipped', (b + 90) % 360, 0],
        [[s.box(13.5, 22.3, -10.4, 0.6)], 15.0, 16.9, 1.6, 'gabled', (b + 90) % 360, 0],
        # the veranda at the north-west corner
        h.part(s.box(-17.3, -9.5, 1.1, 7.9), 0, 7.5),
        # the canopy over the door, and the steps
        h.part(half(1.2, 9.2, 3.4, 2.6), 6.6, 7.1),
        h.part(half(1.2, 9.2, 3.2, 2.6), 0, 0.5),
        h.part(half(1.2, 9.2, 2.7, 2.0), 0, 1.0),
        h.part(half(1.2, 9.2, 2.2, 1.4), 0, 1.5),
    ]
    o = [s.ring([(-15.6, -9.5), (21.5, -9.5), (21.5, -0.3), (18.4, -0.3), (18.4, 9.2), (-2.4, 9.2), (-2.4, 7.9), (-17.3, 7.9),
                 (-17.3, 1.1), (-15.6, 1.1)])]
    return {'o': o, 'p': p, 'v': 98, 'g': [
        '....######.',
        '..#########',
        '###########',
        '###..#.#.#.',
        '#.#..#.#.#.',
        '###########',
        '######.#.#.',
        '#.#..#.#.#.',
        '#.#..######']}
