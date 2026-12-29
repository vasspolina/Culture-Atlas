"""Ystads konstmuseum on S:t Knuts torg, Ystad (opened 1936): a tall plain block of patterned red brick under a low hipped copper roof with a long
rooflight, a lower wing under red tiles to its west and a copper-roofed wing with rooflights behind it along the street.

The rooflight lies in the slope and is not drawn. The town's tourist office has a desk inside, by the sign over the door ("Konstmuseum / Turistbyra"); shop, cafe and studios on that floor are the
museum's own.

Plan: OpenStreetMap (ways 246011057 and 246011061), which joins the two at the wrong line by under a metre: the block's west corner follows the aerial.
Heights: no open survey reaches Ystad. They come from the plan and four photographs, one of them by drone, by finding each camera from the
block's 27 m front: eaves of the block 12.8 m (the photographs give 12.2 to 13.7), ridge 15.2, west wing 7.6 at the eaves and 9.9 at the ridge.
Estimated: the street wing, seen only at the edge of one photograph (eaves 8.6 m, ridge 10.6), and the projection behind the block. A small copper
roof at the street wing's north-west corner, visible only from above, is left out.

`along` runs east with the front on the square (bearing 78.6), `out` to the south, from the point given, behind the middle of the west wing.
"""


def draw(h):
    b = 78.6
    s = h.site(b, 55.428333, 13.824166)
    P, box = h.part, s.box

    def gable(ring, top, roof, ridge):
        q = P(ring, 0, top, roof, 'gabled')
        q[5] = round((ridge + 90) % 180, 1)      # the way its slopes face
        return q

    p = [
        P(box(7.3, 34.2, -5.9, 5.1), 0, 12.8),                                  # the block
        P(box(6.9, 34.6, -6.3, 5.5), 12.8, 15.2, 2.4, 'hipped'),                # its copper roof
        P(box(15.3, 20.9, -8.9, -5.9), 0, 12.6),                                # the projection behind
        gable(box(-18.5, 7.3, -4.5, 4.1), 9.9, 2.3, b),                         # west wing
        gable(box(20.9, 33.1, -33.6, -5.9), 10.6, 2.0, b + 90),                 # street wing
        P(box(17.4, 24.8, 5.1, 6.5), 0, .9),                                    # steps to the door
        P(box(17.0, 25.2, 6.5, 7.1), 0, .6),
        P(box(16.6, 25.6, 7.1, 7.7), 0, .3),
    ]
    o = s.ring([(-18.5, -4.5), (7.3, -4.5), (7.3, -5.9), (15.3, -5.9), (15.3, -8.9), (20.9, -8.9), (20.9, -33.6), (33.1, -33.6), (33.1, -5.9), (34.2, -5.9),
                (34.2, 5.1), (25.6, 5.1), (25.6, 7.7), (16.6, 7.7), (16.6, 5.1), (7.3, 5.1), (7.3, 4.1), (-18.5, 4.1)])
    g = ['.....####..',
         '....######.',
         '...########',
         '...########',
         '...#.#.#.##',
         '####.#.#.##',
         '###########',
         '#.##.#.#.##',
         '#.##.#.#.##',
         '######.####']
    return {'o': [o], 'p': p, 'v': 0, 'g': g}
