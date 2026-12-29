"""Augustinermuseum, Rattenberg: the former Augustinian friary on the bank of the Inn.

The long range on the river with its rounded end, the ranges round the small cloister court, the church with its ridge
turret, and the free-standing tower on the court. Measured, from Austria's open 1 m laser surface model (BEV, ALS DSM 2023),
counted from the paved court at 513.4 m (the river lies 3 m lower): ridges of the river and north ranges 17, church 20.6
with eaves at 13.8, low front building 8.7 to 11.2, tower 35.6 at the lantern. Plan: OpenStreetMap's outlines and the same model.
From photographs (kirchbau.de, alpen-guide.de), so estimates: the stages of the tower, its curved cap and the turret.
The museum and church fill the southern half; the river range is one wall and roof and is drawn whole, though its
northern half is a school. The school's own wings to the north-east are left out, and so are the roof dormers.
`along` runs south-east, away from the river; `out` south-west, up the river.
"""
import math


def draw(h):
    B = 126.3
    s = h.site(B, 47.4406, 11.8935)
    p = []

    def add(pts, *r):
        p.append(h.part(s.ring(pts), *r))

    def plane(pts, base, top, drop, a, o):
        """A sloping roof piece: `top` at its high side, falling by `drop` toward (a, o)."""
        q = h.part(s.ring(pts), base, top, drop, 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)

    # The river range and its rounded end.
    add([(-13, -42), (-.6, -42), (-.6, 34.4), (-12.6, 35.1)], 0, 10.8)
    plane([(-13, -42), (-6.2, -42), (-6.2, 34.7), (-12.6, 35.1)], 10.8, 17, 6.2, -1, 0)
    plane([(-6.2, -42), (-.6, -42), (-.6, 34.4), (-6.2, 34.7)], 10.8, 17, 4.9, 1, 0)
    end = [(-13, -42), (-15.4, -44.3), (-15.8, -48), (-13.5, -51.6), (-9.5, -51.6), (-6.9, -49), (-6.9, -45.6), (-.6, -45.6), (-.6, -42)]
    add(end, 0, 10.8)
    add([(-13, -42), (-15.4, -44.3), (-15.8, -48), (-13.5, -51.6), (-9.5, -51.6), (-6.9, -49), (-6.9, -42)], 10.8, 15.2, 4.4, 'pyramidal')
    plane([(-6.6, -42), (-.6, -42), (-.6, -45.6), (-6.6, -45.6)], 10.8, 14, 3, 0, -1)
    # The north range of the quadrangle, square to it.
    add([(-.6, -12.4), (20.6, -12.4), (19.2, 1.3), (-.6, 1.3)], 0, 11.6)
    plane([(-6, -5.6), (22, -5.6), (22, -12.6), (-.6, -12.6)], 11.6, 17, 5.4, 0, -1)
    plane([(-6, -5.6), (20.5, -5.6), (19.2, 1.4), (-.6, 1.4)], 11.6, 17, 5.4, 0, 1)
    # Round the cloister court: the walk on the river side, the passage along the church, the block by the tower.
    add([(-.6, 1.3), (2.4, 1.3), (2.4, 8), (-.6, 8)], 0, 9.6)
    add([(13.4, 1.3), (19, 1.3), (17, 16), (12.4, 16)], 0, 8)
    add([(-.6, 7.9), (4.8, 7.9), (5.4, 14.8), (-.6, 14.2)], 0, 14.2)
    add([(-.6, 14.2), (8, 15.2), (8, 21.8), (-.6, 20.9)], 0, 12.3, 3.2, 'hipped')
    add([(8, 15.2), (17, 16.2), (16.4, 22), (8, 21.8)], 0, 10.6)
    # The church: its axis leans a little to the ranges; a gable to the south-west, a hipped end over the altar.
    nave = [(17.3, 20.3), (19.4, -8), (20.4, -12.4), (31.7, -11.9), (33.8, -9.2), (29.6, 21.8)]
    add(nave, 0, 13.8)
    plane([(23.4, 21.1), (17.3, 20.3), (19.6, -9), (20.4, -12.4), (26.8, -7.6)], 13.8, 20.6, 6.8, -28.6, -3.4)
    plane([(23.4, 21.1), (29.6, 21.8), (33.8, -9.2), (31.7, -11.9), (26.8, -7.6)], 13.8, 20.6, 6.8, 28.6, 3.4)
    plane([(26.8, -7.6), (31.7, -11.9), (20.4, -12.4)], 13.8, 20.6, 6.8, 0, -1)
    p.append(h.part(s.circle(26.5, -5.2, 2.3, 8), 18, 23.7))
    p.append(h.part(s.circle(26.5, -5.2, 2.7, 12), 23.7, 27.3, 3.6, 'onion'))
    # The low front building before the church, its roof leaning on the gable.
    add([(8, 21.8), (16.4, 20.6), (29.5, 21.9), (28.7, 27.7), (7.9, 25)], 0, 8.7)
    plane([(8, 21.3), (16.4, 20.3), (29.5, 21.9), (28.7, 27.7), (7.9, 25)], 8.7, 11.2, 2.5, -.1, 1)
    # The tower: square shaft with a cornice, eight-sided storey, curved cap and lantern.
    t = lambda r: s.ring([(9 + r * x, 11.9 + r * y) for x, y in ((-1, -1), (1, -.93), (.93, 1), (-1, .93))])
    p.append(h.part(t(3.2), 0, 25.3))
    p.append(h.part(t(3.7), 25.3, 25.9))
    p.append(h.part(s.circle(9, 11.9, 2.9, 8), 25.9, 30.3))
    p.append(h.part(s.circle(9, 11.9, 3.6, 12), 30.3, 31.1))
    p.append(h.part(s.circle(9, 11.9, 3, 12), 31.1, 35, 3.9, 'cone'))
    p.append(h.part(s.circle(9, 11.9, 1.05, 8), 33, 36))
    p.append(h.part(s.circle(9, 11.9, 1.4, 8), 36, 37.6, 1.6, 'onion'))
    court = [(2.4, 1.3), (13.4, 1.3), (12.4, 8.7), (5.8, 8.7), (4.8, 7.9), (2.4, 7.9)]
    o = [s.ring([(-12.6, 35.1), (-13, -42)] + end[1:8] + [(-.6, -12.4), (20.6, -12.4), (31.7, -11.9), (33.8, -9.2), (28.7, 27.7), (7.9, 25), (8, 21.8), (-.6, 20.9), (-.6, 34.4)]),
         s.ring(court)]
    mark = ['.......#...',
            '......###..',
            '.......#...',
            '.#....###..',
            '###...#.#..',
            '.#....###..',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#']
    # Across the river, looking south-east: the long white range with the tower and the turret above it.
    return {'o': o, 'p': p, 'v': 150, 'g': mark}
