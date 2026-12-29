"""Parkhomivka History and Art Museum, in the former Podhorichani house, Parkhomivka, Kharkiv region.

A long two-storey house under a low green roof, with a small tower at each end of its west front. Each tower carries a
gabled roof square to the front; the south one stands 5 m forward. A gabled porch stands before the north tower; a low
room with a timber upper floor behind it adjoins the south one.

Sources: OpenStreetMap (way 288257561), which agrees with Esri's aerial to about 2 m; a drone picture (ajax.systems,
2024) and three pictures from the ground (funtime.kiev.ua, telegraf.com.ua, amazing-ukraine.com).
Heights, no survey: solved from those four together on the outline's corners, above the ground at the front, to about
0.3 m: main eaves 9.5, tower walls 10.9, tower gables 12, porch 3.2 to 4.7, low room 4.6 (21 m along). The main ridge,
12.1, is less sure (0.5 m). Estimated: the timber floor's height and depth. The back was seen only from straight above.

`along` runs south (bearing 188.3) from the record's pin, `out` runs west, to the front.
"""


def draw(h):
    s = h.site(188.3, 50.1245, 35.0076)
    B = lambda a0, a1, o0, o1, b, t, r=0, k='': h.part(s.box(a0, a1, o0, o1), b, t, r, k)
    p = [
        # the house
        B(-11.2, 13.6, -3.9, 11.7, 0, 9.5),
        B(-11.4, 13.8, -4.5, 12.3, 9.5, 12.1, 2.6, 'gabled'),
        # north tower
        B(-15.3, -11.0, 3.2, 13.4, 0, 10.8),
        B(-16.0, -10.3, 2.9, 14.0, 10.8, 12.1, 1.3, 'gabled'),
        # south tower
        B(13.1, 17.8, 4.6, 16.4, 0, 10.8),
        B(12.4, 18.5, 4.3, 17.0, 10.8, 12.1, 1.3, 'gabled'),
        # porch
        B(-15.4, -11.0, 13.4, 16.7, 0, 3.2),
        B(-15.8, -10.6, 11.4, 17.1, 3.2, 4.7, 1.5, 'gabled'),
        # low room beside the south tower, and the timber floor behind it
        B(17.8, 21.0, 9.0, 15.9, 0, 4.6),
        B(17.8, 20.8, 4.6, 9.0, 0, 7.2),
    ]
    o = [(-11.2, -3.9), (13.6, -3.9), (13.6, 4.6), (20.8, 4.6), (21, 15.9), (17.8, 15.9), (17.8, 16.4), (13.1, 16.4),
         (13.1, 11.7), (-11, 11.7), (-11, 16.7), (-15.4, 16.7), (-15.3, 3.2), (-11.2, 3.2)]
    return {'o': [s.ring(o)], 'p': p, 'v': 90, 'g': [
        '.#.......#.',
        '###.....###',
        '###########',
        '#.#######.#',
        '###.#.#.###',
        '###########',
        '###.#.#.###',
        '###########']}
