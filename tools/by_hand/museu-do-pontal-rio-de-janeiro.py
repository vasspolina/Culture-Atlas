"""Museu do Pontal, Avenida Célia Ribeiro da Silva Mendes 3300, Barra da Tijuca, Rio de Janeiro (Arquitetos Associados;
opened in 2021).

Boxes of one width set side by side: a long entrance block to the east and two rows of galleries that run west from it
on either side of a garden, joined by low glazed passages with planted roofs. From the architects' roof plan, ground
plan and sections and the photographs by Manuel Sá published on ArchDaily (the entrance front, the south-east corner and
two drone views), and a satellite picture.

Measured on the roof plan and section AA' by their own scale bars: every box in plan, the concrete walls that run past
them, the roofs at about 7.3 m and the walls at 7.5 m, the upper floor at 3.4 m. The plan is placed on OpenStreetMap's
outline, which it fits within half a metre. Estimated: how far the entrance's ground floor is set back, the passages'
height (3.2 m), the sign wall's (4.6 m) and the stair.
"""


def draw(h):
    s = h.site(0, -22.99403, -43.398347)
    part = h.part

    def px(x0, x1, y0, y1):
        """A box given in the roof plan's picture points (13.7 to the metre), placed on the mapped south-west corner."""
        def pt(x, y):
            return [round(s.lon + (4.9 + (x - 905) / 13.7) / s.k, 6), round(s.lat + (-5.9 + (701 - y) / 13.7) / 111320, 6)]
        r = [pt(x0, y1), pt(x1, y1), pt(x1, y0), pt(x0, y0)]
        return r + [r[0]]

    p = []
    # The entrance block: the upper floor runs over an open ground floor on the east side, with a planted ledge.
    p.append(part(px(905, 1205, 87, 701), 0, 3.4))
    p.append(part(px(1205, 1277, 115, 700), 3.0, 3.4))
    for x0, x1 in ((905, 1028), (1028, 1152), (1152, 1234)):
        p.append(part(px(x0, x1, 87, 701), 3.4, 7.3, 0.4, 'gabled'))
    p.append(part(px(1030, 1150, 514, 537), 6.9, 7.9))
    # The stair up to the entrance, rising west from the square.
    for i in range(5):
        p.append(part(px(1277 + 12 * (4 - i), 1277 + 12 * (5 - i), 455, 538), 0, round(0.6 * (i + 1), 2)))
    # The north row: four boxes and the small court with its passage.
    p.append(part(px(289, 411, 126, 331), 0, 7.3, 0.4, 'gabled'))
    p.append(part(px(413, 535, 87, 332), 0, 7.3, 0.4, 'gabled'))
    p.append(part(px(537, 658, 88, 168), 0, 7.0))
    p.append(part(px(537, 658, 290, 331), 0, 3.2))
    p.append(part(px(660, 781, 87, 332), 0, 7.3, 0.4, 'gabled'))
    p.append(part(px(783, 905, 126, 331), 0, 7.3, 0.4, 'gabled'))
    # The south row: four boxes and the low passages between them.
    for x0, x1 in ((42, 164), (290, 411), (413, 535), (660, 781)):
        p.append(part(px(x0, x1, 580, 701), 0, 7.2))
    for x0, x1 in ((164, 290), (535, 660), (781, 905)):
        p.append(part(px(x0, x1, 580, 661), 0, 3.2))
    # The concrete walls that run past the boxes, on the road side and on the north side.
    for x0, x1 in ((22, 185), (270, 557), (638, 802), (883, 1297)):
        p.append(part(px(x0, x1, 700, 705), 0, 7.5))
    for x0, x1 in ((390, 557), (638, 802), (883, 1297)):
        p.append(part(px(x0, x1, 83, 88), 0, 7.5))
    p.append(part(px(1297, 1399, 83, 88), 0, 4.6))      # the wall with the museum's name
    # Its mark: the entrance front, a long upper floor between two walls over the open ground floor and the stair.
    mark = ['#.........#',
            '###########',
            '###########',
            '###########',
            '###########',
            '#..##.....#',
            '#.####.#..#',
            '#######.#.#']
    a = [(42, 580), (905, 580), (905, 331), (289, 331), (289, 126), (411, 126), (411, 87), (1234, 87), (1234, 701), (42, 701)]
    o = [[round(s.lon + (4.9 + (x - 905) / 13.7) / s.k, 6), round(s.lat + (-5.9 + (701 - y) / 13.7) / 111320, 6)] for x, y in a]
    return {'o': [o + [o[0]]], 'p': p, 'v': 298, 'g': mark}
