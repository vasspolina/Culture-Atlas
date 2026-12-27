"""Duggan-Cronin Gallery, The Lodge, Egerton Road, Kimberley.

A red-brick house of one storey round a courtyard: a square entrance porch with an arch on each side, a flat-topped
brick front with a curved gable over the porch, striped verandas round the corners, red hipped iron roofs behind and
a bigger hipped hall at the back. From one photograph (front and right-hand side) and a satellite picture.

Measured on the satellite picture, which the drive on OpenStreetMap fits: the plans and the ridges. OpenStreetMap's
outline has the same shape but lies about 6 m to the west, so it is not used. Estimated from the photograph, against
the arch of the porch: the heights in front (porch 4.6 m, brick front 5.2 m, gable 7.2 m, veranda 2.8 to 3.6 m, main
ridge 7 m). The back and the left side are known only from above: their heights are guesses.

`along` runs from left to right across the front, facing it (south-east); `out` comes towards the drive (south-west).
"""


def draw(h):
    s = h.site(137.2, -28.74785, 24.7817)
    part = h.part
    p = []

    def house(a0, a1, o0, o1, eave, top):
        p.append(part(s.box(a0, a1, o0, o1), 0, eave))
        p.append(part(s.box(a0 - 0.3, a1 + 0.3, o0 - 0.3, o1 + 0.3), eave, top, round(top - eave - 0.15, 2), 'hipped'))

    # The front range, the ranges round the courtyard, the left wing, the halls at the back.
    house(-3.7, 18.0, 8.2, 15.2, 4.1, 7.0)
    house(10.6, 18.0, -11.5, 8.2, 3.6, 5.4)
    house(-7.8, 2.0, -5.2, 8.2, 3.8, 5.8)
    p.append(part(s.box(-0.3, 10.6, -11.7, -8.0), 0, 3.6))
    house(-15.2, -7.8, 2.0, 9.4, 3.8, 5.8)
    house(-19.3, -15.2, -7.5, 11.0, 3.2, 4.4)
    house(-9.6, -0.3, -18.5, -5.2, 3.9, 6.4)
    p.append(part(s.box(-3.0, 2.2, -24.7, -11.7), 0, 3.6))
    house(2.4, 19.2, -24.6, -12.0, 4.4, 7.6)
    p.append(part(s.box(-19.3, -10.9, -17.0, -13.2), 0, 3.4, 0.9, 'gabled'))
    p.append(part(s.box(5.0, 9.4, 5.4, 8.2), 0, 4.6, 0.8, 'hipped'))
    # The brick front: walls, string course, parapet round a sunk roof, the ball on its corner.
    p.append(part(s.box(2.0, 14.0, 15.2, 19.3), 0, 4.4))
    p.append(part(s.box(1.8, 14.2, 15.2, 19.5), 4.2, 4.45))
    for b in ((2.0, 14.0, 18.9, 19.3), (2.0, 2.4, 13.6, 18.9), (13.6, 14.0, 13.6, 18.9)):
        p.append(part(s.box(*b), 4.4, 5.2))
    p.append(part(s.box(2.4, 13.6, 13.6, 18.9), 4.4, 4.9, 0.4, 'gabled'))
    p.append(part(s.circle(13.7, 19.0, 0.28, 8), 5.2, 5.85, 0.4, 'dome'))
    # The gable: stepped up to its narrow round top.
    for i in range(5):
        w = 2.7 - 0.45 * i
        p.append(part(s.box(7.7 - w, 7.7 + w, 18.8, 19.3), round(5.2 + 0.28 * i, 2), round(5.48 + 0.28 * i, 2)))
    p.append(part(s.box(7.0, 8.4, 18.8, 19.3), 6.6, 7.0))
    p.append(part(s.box(7.25, 8.15, 18.8, 19.3), 7.0, 7.25))
    # The porch: a front wall, two arched side openings, the roof slab and parapet with balls.
    p.append(part(s.box(5.6, 9.8, 21.6, 22.3), 0, 4.2))
    for a in (5.6, 9.2):
        p.append(part(s.box(a, a + 0.6, 21.2, 21.6), 0, 4.2))
        p.append(part(s.box(a, a + 0.6, 19.3, 19.7), 0, 4.2))
        p.append(part(s.box(a, a + 0.6, 19.7, 21.2), 2.6, 4.2))
        p.append(part(s.circle(a + 0.3, 22.0, 0.24, 8), 4.6, 5.1, 0.3, 'dome'))
    p.append(part(s.box(5.4, 10.0, 19.3, 22.5), 3.9, 4.6))
    for a in (4.0, 9.8):
        p.append(part(s.box(a, a + 1.6, 19.5, 20.0), 0, 0.9))
    # The verandas: posts, and the rounded iron roofs in two steps.
    def veranda(outer, inner):
        mid = [((x + u) / 2, (y + w) / 2) for (x, y), (u, w) in zip(outer, inner)]
        p.append(part(s.ring(outer + inner[::-1]), 2.75, 3.15))
        p.append(part(s.ring(mid + inner[::-1]), 3.15, 3.55))
    right = [(14.2, 17.1), (18.4, 17.1), (20.6, 15.2), (21.4, 12.8), (20.8, 10.6), (20.0, 9.6), (20.0, -10.6)]
    right_in = [(14.2, 15.2), (18.0, 15.2), (18.0, 14.8), (18.0, 12.8), (18.0, 10.6), (18.0, 9.6), (18.0, -10.6)]
    left = [(1.8, 17.1), (-6.0, 17.1), (-6.0, 9.4)]
    left_in = [(1.8, 15.2), (-3.7, 15.2), (-3.7, 9.4)]
    veranda(right, right_in)
    veranda(left, left_in)
    for a, o in ((14.5, 16.9), (17.6, 16.9), (20.1, 15.1), (21.0, 12.8), (19.8, 9.0), (19.8, 4.0), (19.8, -1.0), (19.8, -6.0), (19.8, -10.4),
                 (-5.8, 16.9), (-2.4, 16.9), (-5.8, 13.2), (-5.8, 9.6)):
        p.append(part(s.box(a - 0.1, a + 0.1, o - 0.1, o + 0.1), 0, 2.75))
    # Chimneys.
    for a, o in ((12.0, 13.4), (16.3, 9.4), (16.3, -3.6)):
        p.append(part(s.box(a - 0.6, a + 0.6, o - 0.4, o + 0.4), 3.6, 7.6 if o > 0 else 6.4))
    o = [s.ring([(5.6, 22.3), (9.8, 22.3), (9.8, 19.3), (14, 19.3), (14.2, 17.1)] + right[1:] + [(19.2, -12), (19.2, -24.6), (-3, -24.7), (-3, -18.5), (-9.6, -18.5),
                 (-9.6, -5.2), (-7.8, -5.2), (-7.8, 2), (-15.2, 2), (-15.2, -7.5), (-19.3, -7.5), (-19.3, 11), (-15.2, 11), (-15.2, 9.4), (-6, 9.4), (-6, 17.1), (2, 17.1), (2, 19.3), (5.6, 19.3)])]
    # Its mark: the gabled brick front with its porch, the veranda to the right.
    mark = ['...#.......',
            '..###......',
            '..###..###.',
            '.#########.',
            '###########',
            '#######....',
            '###.#######',
            '##...##.#.#',
            '##...##.#.#',
            '##...######']
    return {'o': o, 'p': p, 'v': 20, 'g': mark}
