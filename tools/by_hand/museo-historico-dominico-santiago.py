"""Museo Historico Dominico, Recoleta 683, Santiago: the former friary of the Recoleta Dominica, now the Centro
Patrimonial Recoleta Dominica, long tiled wings round a large garden cloister and two small courts behind it.

The whole friary is drawn, as one mapped building; the museum has rooms in it, by the large cloister, with other
museums and offices of the heritage service round it. The outline and the three courts are OpenStreetMap's; the ridges are from an aerial photograph
(Esri World Imagery). The front to the forecourt, with its veranda on two floors, thin posts and raised floor, is from
two photographs on Flickr. No height is published: the eaves, 9.4 m, are scaled from the doors in one of them; the
ridges and the number of posts are estimated. The other outer sides and the courts were seen only from above and are
drawn plain. The church and its cloister link, the south-east block and the houses on the street are left out.
`along` runs north-north-east with the front (20.3 degrees), `out` runs into the block, away from the street.
"""


def draw(h):
    s = h.site(20.3, -33.42477, -70.645149)
    part, box, ring = h.part, s.box, s.ring
    EAVE, TOP = 9.4, 12.8

    def slope(pts, down):
        """One side of a tiled roof: low along the edge it falls to."""
        return [[ring(pts)], EAVE, TOP, TOP - EAVE - 0.1, 'skillion', down % 360, 0]

    N, E, S, W = 20.3, 110.3, 200.3, 290.3
    outline = ring([(0, 0), (62.4, 0), (62.4, 5.3), (61.4, 41.3), (71.4, 41.3), (71.7, 118.2), (27, 118.1), (28.5, 61.5), (0, 61.2)])
    court1, court2, court3 = box(12.6, 46.7, 12.5, 46.7), box(40.5, 57.4, 59.8, 76.4), box(41.8, 58.5, 88.7, 105.4)
    walls = ring([(0.4, 2.7), (62, 2.7), (62, 41.7), (71, 41.7), (71.3, 117.8), (27.4, 117.7), (28.9, 61.1), (0.4, 60.8)])
    p = [
        [[walls, court1, court2, court3], 0, EAVE, 0, '', None, 0],
        # The veranda along the front: the raised floor, the gallery, the eaves beam, the steps.
        part(box(0, 62.4, 0, 2.7), 0, 1.2),
        part(box(0, 62.4, 0, 2.7), 5.4, 5.8),
        part(box(0, 62.4, 0, 0.3), 8.9, EAVE),
        part(box(11, 15, -2.4, 0), 0, 0.6),
        # The roofs round the large cloister, hipped at the corners.
        slope([(-0.4, -0.5), (62.8, -0.5), (54.6, 6.3), (6.3, 6.3)], W),
        slope([(6.3, 6.3), (54.6, 6.3), (46.2, 13), (13.1, 13)], E),
        slope([(-0.4, -0.5), (6.3, 6.3), (6.3, 54), (-0.4, 61.7)], S),
        slope([(6.3, 6.3), (13.1, 13), (13.1, 46.2), (6.3, 54)], N),
        slope([(62.8, -0.5), (62.8, 50), (54.6, 54), (54.6, 6.3)], N),
        slope([(54.6, 6.3), (54.6, 54), (46.2, 46.2), (46.2, 13)], S),
        slope([(6.3, 54), (54.6, 54), (62.8, 61.7), (-0.4, 61.7)], E),
        slope([(6.3, 54), (13.1, 46.2), (46.2, 46.2), (54.6, 54)], W),
        # The roofs round the two small courts.
        slope([(71.9, 41), (71.9, 118.6), (64.6, 111.8), (64.6, 48)], N),
        slope([(64.6, 48), (64.6, 111.8), (58.2, 105), (58.2, 54)], S),
        slope([(71.9, 118.6), (26.8, 118.6), (34.2, 111.8), (64.6, 111.8)], E),
        slope([(34.2, 111.8), (41.6, 105), (58.2, 105), (64.6, 111.8)], W),
        slope([(27.6, 61), (26.8, 118.6), (34.2, 111.8), (34.2, 57)], S),
        slope([(34.2, 57), (34.2, 111.8), (41.2, 105), (41.2, 57)], N),
        part(box(34.2, 64.6, 76, 89), EAVE - 0.1, TOP, TOP - EAVE, 'gabled'),
    ]
    # The posts of the veranda, one height from the floor to the eaves.
    for i in range(22):
        a = 0.15 + i * 62.1 / 21
        p.append(part(box(a - 0.13, a + 0.13, 0, 0.26), 1.2, 9))
    # The long front: tiled roof, the gallery on posts, the doors below, the steps.
    mark = ['.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '.......###.']
    return {'o': [outline, court1, court2, court3], 'p': p, 'v': 65, 'g': mark}
