"""Fangyuan Art Museum (方圓美術館), Jiangjun, Tainan: a doctor's clinic and house of 1944 round an arcaded court.

A two-storey clinic of grey washed plaster faces the road, east, under a parapet, with a porch across its door. Behind it
a square court is ringed by round-arched galleries whose flat tops are a balustraded walk; low tiled rooms lie behind the
galleries on the north and west, and the south gallery is open on both sides. A tiled roof on steel posts covers the court.

1944 and the clinic (遂生醫院, of Huang Ching-wu) are from the encyclopaedia and Tainan's tourism site. The plan is read
from two Esri satellite pictures (March and December 2025) in the frame of OpenStreetMap's outline, which takes in part of
the garden. Photographs seen: the road front, the south end with its stair, the court from above to the east and to the
west, the galleries; the north side only from above. The steel roof is in photographs of 2020 to 2023 and in the
satellite picture of March 2025; in the one of December 2025 the court is dark and it cannot be told.
No height is published. The floors (terrace 3.9 m, eaves 7.3 m, ridge 9.0 m) are scaled from the doors and windows; the
steel roof (7.0 to 9.0 m) and the tiled rooms (ridge 5.9 m) are estimates.
`along` runs just north of east (80.5 degrees) to the road front, `out` south.
"""


def draw(h):
    s = h.site(80.5, 23.19916667, 120.15722222)
    part, box = h.part, s.box
    # The clinic, its low gabled roof behind the front parapet.
    p = [part(box(13.0, 19.2, 3.3, 14.2), 0, 7.3),
         part(box(13.0, 19.2, 3.3, 14.2), 7.3, 9.0, 1.7, 'gabled'),
         part(box(19.2, 19.6, 3.1, 14.4), 7.0, 8.4)]
    # The porch on the road and its steps.
    p += [part(box(19.2, 22.0, 4.6, 12.9), 3.5, 4.0), part(box(19.2, 21.8, 4.8, 12.7), 0, 0.6),
          part(box(21.8, 22.5, 6.6, 10.9), 0, 0.3)]
    p += [part(box(21.2, 21.6, o - 0.2, o + 0.2), 0.6, 3.5) for o in (5.2, 7.6, 9.9, 12.3)]
    # The stair tower at the south end and the flight up to the walk.
    p += [part(box(18.2, 20.8, 14.2, 16.6), 0, 8.4)]
    p += [part(box(16.4, 18.2, 16.6 + 1.2 * k, 17.8 + 1.2 * k), 0, 3.0 - k) for k in range(3)]
    # The tiled rooms on the west and north.
    p += [part(box(-8.4, -4.4, -2.0, 14.8), 0, 4.2), part(box(-4.4, 17.5, -2.0, 1.2), 0, 4.2),
          part(box(-8.8, -4.2, -2.4, 15.2), 4.2, 5.9, 1.7, 'gabled'), part(box(-6.6, 17.9, -2.4, 1.4), 4.2, 5.9, 1.7, 'gabled')]
    # The galleries: a flat walk on piers, with a balustrade to the court.
    p += [part(box(-4.4, 13.0, 1.2, 3.3), 3.1, 3.9), part(box(-4.4, -2.3, 3.3, 14.2), 3.1, 3.9),
          part(box(11.0, 13.0, 3.3, 14.2), 3.1, 3.9), part(box(-8.4, 18.2, 14.2, 16.6), 3.1, 3.9)]
    p += [part(box(-2.5, 11.2, 3.1, 3.3), 3.9, 4.9), part(box(-2.5, 11.2, 14.2, 14.4), 3.9, 4.9),
          part(box(-2.5, -2.3, 3.3, 14.2), 3.9, 4.9), part(box(11.0, 11.2, 3.3, 14.2), 3.9, 4.9),
          part(box(-8.4, 18.2, 16.4, 16.6), 3.9, 4.9)]
    for k in range(6):
        a = -2.55 + k * 13.6 / 5
        p += [part(box(a, a + 0.5, 2.8, 3.3), 0, 3.1), part(box(a, a + 0.5, 14.2, 14.7), 0, 3.1),
              part(box(a, a + 0.5, 16.1, 16.6), 0, 3.1)]
    p += [part(box(a, a + 0.5, 16.1, 16.6), 0, 3.1) for a in (13.7, 16.2)]
    for k in range(1, 5):
        o = 3.05 + k * 10.9 / 5
        p += [part(box(-2.8, -2.3, o, o + 0.5), 0, 3.1), part(box(11.0, 11.5, o, o + 0.5), 0, 3.1)]
    # The steel roof over the court.
    p += [part(box(-2.5, 11.4, 2.9, 14.6), 6.8, 9.0, 2.0, 'gabled')]
    p += [part(box(a, a + 0.3, o, o + 0.3), 3.9, 6.8) for a in (-2.7, 11.1) for o in (2.9, 14.3)]
    mark = ['###########',
            '#.........#',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '#.........#',
            '###########',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '###########']
    outline = [s.ring([(-8.4, -2.0), (17.5, -2.0), (17.5, 3.3), (19.2, 3.3), (19.2, 4.6), (22.0, 4.6), (22.0, 12.9), (19.2, 12.9),
                       (19.2, 14.2), (20.8, 14.2), (20.8, 16.6), (18.2, 16.6), (18.2, 20.2), (16.4, 20.2), (16.4, 16.6), (-8.4, 16.6)])]
    return {'o': outline, 'p': p, 'v': 295, 'g': mark}
