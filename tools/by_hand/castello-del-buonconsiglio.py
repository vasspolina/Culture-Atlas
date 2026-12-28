"""Castello del Buonconsiglio, Trento: the bishops' castle along the east wall of the old town. From north to south: the round Tower of Augustus in the
battlemented Castelvecchio; the Magno Palazzo, four wings round the court of the lions, with a round bay on the garden; the Giunta Albertiana; the
Falcon tower; and the covered walk on the city wall down to the Eagle tower (Torre Aquila). In front stand the outer wall with its three round
bastions and, at the north, two long low buildings.

Measured, from the province of Trento's open lidar (surface and ground, half-metre grid, 2014 to 2018): every plan and height. Heights count from
the street along the outer wall, 194 m above sea (it falls from 4 m above that in the south to 1 m below it in the north): Tower of Augustus 49.8 at the top of its battlements,
Castelvecchio 33 to 37, Magno Palazzo 31 at the eaves and 33 at the ridges, court of the lions 14.8, Eagle tower 36, city wall walk 27, outer wall 11 to 12.
The garden inside the wall lies 6 to 8 above the street and the lawn behind the castle 8; they are not drawn, so walls run down to the street's level.
Checked against the province's aerial of 2015, OpenStreetMap's outlines (good to about 1 m) and photographs from the street and the air.
Estimated: number and height (1.4) of the battlements on the west front, the two steps of the roof round the great tower.
Left out: chimneys, garden walls, the houses against the city wall and those north-east of the castle, which are not the museum's.

`along` runs north by west (338 degrees), `out` east by north, away from the town.
"""
import math


def draw(h):
    B = 338
    s = h.site(B, 46.071062, 11.127104)
    r, b, P = s.ring, s.box, h.part
    p = []

    def lean(quad, eave, top, falls):
        """A single slope; falls: the way down, in degrees from `along` toward `out`."""
        q = P(r(quad), 0, top, top - eave, 'skillion')
        q[5] = (B + falls) % 360
        p.append(q)

    # Magno Palazzo round the court of the lions, and the Giunta Albertiana south of it
    p += [P(b(-27.3, 39.6, -6.4, 7), 0, 33, 2.1, 'hipped'), P(b(-27.3, -15.3, 0, 20), 0, 33, 2.1, 'gabled'), P(b(9.8, 23.2, 0, 26), 0, 32.8, 2.2, 'hipped'),
          P(b(-50.3, -14.8, 12.7, 27.2), 0, 33, 2.1, 'hipped'), P(s.arc(-15.2, -6.4, 0, 5.9, 180, 360, 16), 0, 31),
          P(b(-15.3, 9.8, 7, 22.4), 0, 14.8), P(b(-15.3, 9.8, 22.4, 25.9), 0, 26.9),
          P(b(23.2, 31.4, 19.8, 25.8), 0, 30.9), P(b(23.2, 34, 9.3, 12.6), 0, 25.2), P(b(23.2, 32, 12.6, 19.8), 0, 10.3)]
    # Castelvecchio
    p.append(P(r([(35.7, 1), (48.8, 1), (43.6, 26.2), (30.7, 26.2)]), 0, 36.9, 2.3, 'gabled'))
    lean([(46.2, 13.9), (64.5, 13.9), (66.3, 22.6), (60, 24.7), (50.5, 26.3), (43.6, 26.2)], 33, 37.2, 270)
    lean([(48.8, 1), (61, 1), (61, 5.6), (47.8, 5.6)], 29.8, 31.6, 90)
    p += [P(r([(47.8, 5.6), (51.4, 5.6), (50.6, 13.9), (46.2, 13.9)]), 0, 29.6), P(b(57.6, 61, 5.6, 13.9), 0, 30.4), P(b(50.6, 57.6, 5.6, 13.9), 0, 10.8)]
    lean([(61, 1), (77, 1.3), (79, 6.6), (71, 12), (61, 12.6)], 28, 33, 90)
    p += [P(b(61, 67.2, 12.6, 14.1), 0, 33.2), P(r([(65.6, 19.6), (75, 19.2), (75, 22.2), (66.3, 22.6)]), 0, 33)]
    # battlements of its west front
    p += [P(b(a, a + 1.3, .9, 1.7), 33, 34.4) for a in (62, 64.5, 67, 69.5, 72, 74.5)] + [P(b(a, a + 1.3, .9, 1.7), 31.6, 33) for a in (50, 52.5, 55, 57.5)]
    p += [P(b(a, a + 1.3, .9, 1.7), 34, z) for a, z in ((36.6, 37), (39.2, 38), (41.6, 38.6), (44.1, 38), (46.7, 37))]
    # Tower of Augustus, in the roof that goes round it
    ta, to = 75.2, 14.3
    p += [P(s.arc(ta, to, 5, 10, -55, 95, 16), 0, 28.3), P(s.arc(ta, to, 5, 7.6, -55, 95, 16), 28.3, 33), P(s.circle(ta, to, 5.8, 32), 0, 48.6)]
    p += [P(s.arc(ta, to, 5, 5.8, 30 * i, 30 * i + 18, 3), 48.6, 49.8) for i in range(12)]
    # low wing beside the Giunta, passage, Falcon tower, walk on the city wall, Eagle tower
    lean([(-64.3, 13), (-50.3, 13), (-50.3, 20), (-64.3, 20)], 19.8, 21.8, 270)
    p += [P(b(-64, -50.3, 21.6, 25.7), 0, 27.2), P(b(-67, -64, 19.8, 25.2), 0, 30.4), P(b(-74.2, -67, 19.4, 25.2), 0, 33.4, 1.8, 'pyramidal'),
          P(r([(-125.3, -14), (-91, 8.8), (-93.3, 12.8), (-127, -10)]), 0, 27.1, .9, 'gabled'), P(r([(-91, 8.8), (-74.2, 19.3), (-75.4, 23.9), (-93.3, 12.8)]), 0, 27.1, .9, 'gabled'),
          P(r([(-129.3, -23.6), (-120.8, -19.4), (-125.1, -10.1), (-134, -14.1)]), 0, 36.2, 2.2, 'pyramidal')]
    # outer wall and its bastions
    wall = [(-113, -15.4), (-108.4, -25), (-94, -29.2), (70, -29.4), (113, -29.4), (113, -27.2), (70, -27.2), (-93.6, -27.2), (-106.8, -23.6), (-111.2, -14.6)]
    p += [P(r([wall[0], wall[1], wall[8], wall[9]]), 0, 11.4), P(r([wall[1], wall[2], wall[7], wall[8]]), 0, 11.4), P(r([wall[2], wall[3], wall[6], wall[7]]), 0, 10.9),
          P(r([wall[3], wall[4], wall[5], wall[6]]), 0, 12.2)]
    for a in (-48, 55.4):
        p += [P(s.arc(a, -31, 0, 6, 170, 370, 20), 0, 11.2), P(s.arc(a, -31, 4.6, 6, 170, 370, 20), 11.2, 13.4)]
    end = [(113, -29.4), (124, -29.4), (125, -35), (130, -37.2), (134.6, -34.6), (136.4, -32), (120.4, -18.7), (113.6, -21.5)]
    p += [P(r(end), 0, 9.7), P(r([(124, -29.4), (125, -35), (130, -37.2), (134.6, -34.6), (133.4, -33.6), (130, -35.6), (126.2, -34), (125.4, -29.6)]), 9.7, 11.4)]
    # the two long buildings behind its north end
    low = [(58.7, -19.2), (70.2, -20.8), (70.2, -27.2), (98.8, -27.2), (98.8, -15), (60, -3.6)]
    p.append(P(r(low), 0, 13.6, 2.9, 'hipped'))
    long_ = [(81.6, 1.8), (111.2, -23.4), (119.4, -18.4), (88.6, 7.3)]
    lean(long_, 10.8, 14, 230)
    o = [[(-50.3, 12.7), (-27.3, 12.7), (-27.3, -6.4), (39.6, -6.4), (39.6, 1), (77, 1.3), (79, 6.6), (84.6, 11), (85, 15), (82, 21.5), (75, 24), (66.3, 22.6), (50.5, 26.3), (-50.3, 27.2)],
         [(-64.3, 13), (-50.3, 13), (-50.3, 25.7), (-74.2, 25.2), (-93.3, 12.8), (-127, -10), (-134, -14.1), (-129.3, -23.6), (-120.8, -19.4), (-91, 8.8), (-74.2, 19.4), (-64.3, 19.8)],
         wall, low, long_, end]
    return {'o': [r(q) for q in o] + [s.arc(a, -31, 0, 6, 170, 370, 20) for a in (-48, 55.4)], 'p': p, 'v': 98,
            'g': ['#.#.#......',
                  '#####......',
                  '.###.......',
                  '.###.......',
                  '.###.......',
                  '#.#.#.#....',
                  '###########',
                  '#######.#.#',
                  '#.#.#######',
                  '#######.#.#',
                  '###########']}
