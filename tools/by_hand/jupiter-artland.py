"""Jupiter Artland, Bonnington House, Wilkieston: the Steadings, the park's own halls.

The park is open air, but its farm steading holds the Steadings Gallery (west range), the cafe (south range) and the shop
(timber, at the north end), all run by the park; its own site map names them. Converted by Benjamin Tindall Architects.
Two low gabled ranges meet in an L round a cobbled yard. The estate's house, sheds and Ballroom are not drawn.
Measured: where trees leave the roofs clear, all levels (Scottish Government 50 cm lidar, phase 5, above the yard, 123.5 m
above sea): west range ridge 5.5 m over eaves 2.5, south range 6.1 over 2.8 (its metal west end 5.6). The survey also gives
the ranges' width (6.8 m; OpenStreetMap draws the south range 2 m too narrow). It lies about 1 m east of the map.
Seen: the yard side of both ranges, the garden side of the south range and the shop, in photographs.
Estimated, because trees cover them: the house at the east end (6.9 m, its length), and the shop's length (from the map)
and height. The yard falls 1.2 m to the north; the shop is given its height above its own ground (3.2 m).
Left out: chimneys, the outside stair of the west range, the yard's umbrella, the cafe's terrace, sculpture.

`along` runs east-north-east with the south range and `out` south-south-east, in metres.
"""


def draw(h):
    b = 67.5
    s = h.site(b, 55.90675, -3.42455)
    part = h.part

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', falls=None):    # falls: bearing the roof falls towards
        q = part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[5] = falls
        return q

    E, S = b, b + 90
    p = [
        # The gallery's range and the small gable at the head of its stair.
        box(.7, 7.5, -44.6, -16.0, 0, 5.5, 3.0, 'gabled', E),
        box(4.4, 8.0, -41.8, -39.4, 0, 4.9, 1.1, 'gabled', S),
        # The shop.
        box(1.7, 7.9, -51.8, -44.6, 0, 3.2, .8, 'gabled', E),
        # The south range: metal-roofed end, cafe, the house.
        box(.7, 8.0, -19.2, -12.5, 0, 5.6, 2.9, 'gabled', S),
        box(8.0, 17.6, -19.2, -12.5, 0, 6.1, 3.3, 'gabled', S),
        box(17.6, 26.5, -19.2, -12.5, 0, 6.9, 3.7, 'gabled', S),
    ]
    outline = [(.7, -12.5), (.7, -44.6), (1.7, -44.6), (1.7, -51.8), (7.9, -51.8), (7.9, -44.6), (7.5, -44.6), (7.5, -19.2),
               (26.5, -19.2), (26.5, -12.5)]
    mark = ['...........',
            '...........',
            '..#........',
            '.####......',
            '#####......',
            '###########',
            '###########',
            '#.###.#.#.#',
            '#.###.#.#.#',
            '...........',
            '...........']
    # From the north-east, across the yard.
    return {'o': [s.ring(outline)], 'p': p, 'v': 215, 'g': mark}
