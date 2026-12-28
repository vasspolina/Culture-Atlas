"""National Museum-Reserve of Ukrainian Pottery, Opishnia: the main building on its central estate, Chornovola
(formerly Partyzanska) 102, with the displays, the archive and the museum's own press.

A plain two-storey brick block under one wide low gable, its entrance in the gable end that faces the sculpture yard
(east), and a long one-storey wing behind it in the same line, down to the street.

Sources: OpenStreetMap (way 201093687) for the block's size; it lies about 6 m west of the building in Esri's aerial,
where the houses round it agree to 1-3 m, so the drawing is moved 5 m east and 3 m south. Pictures from the ground:
drymba.com, ukrainer.net, opishne-museum.gov.ua, alamy.com (2024), and one of the wing's yard side (tripadvisor.co.uk).
Heights, no survey: solved from three of them together on the block's corners, above the ground at the entrance, to about
0.4 m: eaves 7, ridge 10.1. The wing is from single pictures: width 12 m (the aerial; the map has 8), eaves 3, ridge 5.
Left out: the platform, mosaics, flues, the sculptures and the reserve's other houses, among them the ornate
brick one with a clipped gable and the potters' memorial homes.

`along` runs north (bearing 13.5) from the record's pin, `out` runs east, to the entrance.
"""


def draw(h):
    s = h.site(13.5, 49.9737, 34.6136)
    B = lambda a0, a1, o0, o1, b, t, r=0, k='': h.part(s.box(a0, a1, o0, o1), b, t, r, k)
    p = [
        B(-2.4, 16.4, -6.8, 15.1, 0, 7.0),
        B(-2.8, 16.8, -7.1, 15.6, 7.0, 10.1, 3.1, 'gabled'),
        B(1.3, 12.7, -49.5, -6.8, 0, 3.0),
        B(0.9, 13.1, -49.8, -6.8, 3.0, 5.0, 2.0, 'gabled'),
    ]
    # the gables run along `out`; the block is only a little longer that way, so its direction is given
    p[1][5] = 13.5
    o = [(-2.4, -6.8), (1.3, -6.8), (1.3, -49.5), (12.7, -49.5), (12.7, -6.8), (16.4, -6.8), (16.4, 15.1), (-2.4, 15.1)]
    return {'o': [s.ring(o)], 'p': p, 'v': 305, 'g': [
        '.....#.....',
        '...#####...',
        '.####.####.',
        '###########',
        '#.##.#.##.#',
        '###########',
        '#.##.#.##.#',
        '####...####']}
