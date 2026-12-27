"""Giardino dei Tarocchi, Capalbio: Niki de Saint Phalle's garden of giant tarot figures, on a wooded slope.

Only the figures large enough to walk into or under are drawn: the Magician's mirrored head over the blue face of the
High Priestess, with her stair running down into the pool; the Empress, a sphinx with a crown and two great breasts; the
Emperor's castle, a court ringed by a covered walk with a red rocket and a ribbed tower; the mirrored Tower of Babel,
broken at the top; Justice in her striped skirt; the Sun, a bird on a blue arch; and the basin of the Star. The smaller
figures, the workshop and the entrance wall are left out.

Measured: the places and plan sizes, from Esri World Imagery (OpenStreetMap maps four of the figures, within about 2 m).
Which figure stands where in the court was worked out from the bearings in a 360-degree photograph taken there (Flickr).
Seen in photographs (Flickr): every figure drawn, most from one side only.
Estimated: the heights. Regional tourism pages give the figures as 12 to 15 m. In the court the angles in the
360-degree photograph give about 14 m for the Tower and 15 m for the castle's spire; the Empress and the Magician come
out nearer 11 m, although one travel page gives the Empress almost 15. The slope of the ground is not drawn.

`along` runs east; `out` runs south, downhill.
"""


def draw(h):
    s = h.site(90, 42.425904, 11.46639)
    part = h.part

    def ball(a, o, r, base, top, n=20):
        return part(s.circle(a, o, r, n), base, top, round(top - base, 2), 'dome')

    p = [
        # The pool, with its rim, and the High Priestess's stair coming down into it.
        part(s.circle(31.0, 6.0, 6.3, 32), 0, 0.5),
        part(s.arc(31.0, 6.0, 6.0, 6.7, 0, 359.9, 36), 0, 1.0),
        part(s.ring([(26.2, 4.4), (32.8, 4.4), (32.2, 2.8), (26.8, 2.8)]), 0, 0.9),
        part(s.ring([(26.8, 2.8), (32.2, 2.8), (31.8, 1.2), (27.2, 1.2)]), 0, 1.9),
        part(s.ring([(27.2, 1.2), (31.8, 1.2), (31.4, -0.4), (27.5, -0.4)]), 0, 2.9),
        part(s.ring([(27.5, -0.4), (31.4, -0.4), (31.2, -2.0), (27.7, -2.0)]), 0, 3.8),
        # Her face, the mirrored head of the Magician on it, and his raised hand.
        part(s.ring([(26.9, -2.0), (32.0, -2.0), (32.6, -4.4), (31.4, -7.6), (27.6, -7.6), (26.3, -4.4)]), 0, 6.4),
        part(s.ring([(27.2, -2.4), (31.7, -2.4), (32.0, -4.4), (31.0, -7.0), (27.8, -7.0), (26.8, -4.4)]), 6.4, 7.4),
        part(s.circle(29.4, -4.6, 2.1, 20), 7.4, 10.3, 1.0, 'dome'),
        part(s.box(28.7, 30.1, -4.9, -4.3), 9.6, 11.4),
        # Her hair, trailing to the east.
        part(s.ring([(32.0, -3.4), (35.0, -4.4), (35.4, -5.8), (32.0, -6.4)]), 0, 5.2),
        # The Empress: body, breasts to the east, head, crown, and the hair down her back.
        part(s.ring([(1.0, -1.2), (6.0, -1.6), (13.5, -1.2), (15.0, 1.0), (15.0, 6.6), (13.5, 8.8), (6.0, 9.0), (1.0, 8.2), (-0.8, 5.6), (-0.8, 1.6)]), 0, 4.2),
        part(s.ring([(2.4, -0.4), (12.8, -0.4), (13.8, 1.4), (13.8, 6.2), (12.8, 8.0), (2.4, 7.8), (0.6, 5.2), (0.6, 2.0)]), 4.2, 6.4),
        ball(14.2, 0.6, 2.5, 2.8, 6.6),
        ball(14.2, 7.0, 2.5, 2.8, 6.6),
        part(s.circle(10.2, 3.8, 1.9, 18), 6.4, 9.9, 1.6, 'dome'),
        part(s.circle(10.4, 3.8, 0.9, 8), 9.6, 10.8),
        part(s.ring([(5.8, 1.6), (9.0, 1.8), (9.0, 5.8), (5.8, 6.0)]), 6.4, 8.6),
        part(s.ring([(2.4, 1.4), (5.8, 1.6), (5.8, 6.0), (2.4, 6.2)]), 6.4, 7.4),
        # The Emperor's court: the covered walk round its south and east, the terrace on the west, the fountain.
        part(s.arc(10.5, -14.0, 5.7, 8.2, -48, 160, 30), 2.7, 3.4),
        *[part(s.circle(10.5 + 6.0 * c, -14.0 + 6.0 * q, 0.35, 8), 0, 2.7)
          for c, q in ((0.77, -0.64), (0.98, -0.17), (0.94, 0.34), (0.64, 0.77), (0.17, 0.98), (-0.34, 0.94), (-0.77, 0.64))],
        part(s.arc(10.5, -14.0, 7.8, 8.2, -48, 160, 30), 0, 2.7),
        part(s.ring([(3.4, -18.2), (6.4, -18.2), (5.4, -14.0), (4.6, -11.4), (3.0, -12.4), (2.6, -15.4)]), 0, 3.2),
        part(s.circle(11.4, -12.0, 1.3, 18), 0, 0.6),
        # The red rocket on the walk.
        part(s.circle(16.6, -12.0, 1.3, 12), 3.4, 4.6),
        part(s.circle(16.6, -12.0, 1.7, 14), 4.6, 6.6),
        part(s.circle(16.6, -12.0, 1.5, 14), 6.6, 9.6, 3.0, 'cone'),
        # The castle at the north, and its ribbed tower with three balls on top.
        part(s.ring([(9.6, -23.4), (13.2, -23.4), (13.8, -20.6), (12.6, -19.2), (10.0, -19.2), (9.0, -20.8)]), 0, 7.4),
        part(s.circle(11.4, -21.4, 1.7, 14), 7.4, 8.8),
        part(s.circle(14.4, -21.6, 1.5, 14), 0, 7.0),
        part(s.circle(14.4, -21.6, 1.15, 14), 7.0, 11.4),
        ball(14.4, -21.6, 1.25, 11.4, 12.9, 14),
        ball(14.4, -21.6, 0.95, 12.9, 14.1, 14),
        ball(14.4, -21.6, 0.65, 14.1, 15.0, 12),
        # The Tower of Babel: a white shaft with its top knocked sideways.
        part(s.ring([(1.4, -22.8), (4.8, -22.8), (4.8, -19.2), (1.4, -19.2)]), 0, 8.4),
        part(s.ring([(1.7, -22.5), (4.6, -22.5), (4.6, -19.5), (1.7, -19.5)]), 8.4, 11.0),
        part(s.ring([(3.0, -22.7), (5.0, -22.7), (5.0, -19.4), (3.0, -19.4)]), 11.0, 11.9),
        part(s.ring([(4.2, -21.6), (5.2, -21.6), (5.2, -20.2), (4.2, -20.2)]), 11.9, 13.4),
        # Justice: the bell of her skirt, two breasts, the head and the scales.
        part(s.circle(33.0, -20.0, 3.3, 22), 0, 2.4),
        part(s.circle(33.0, -20.0, 2.8, 22), 2.4, 4.4),
        part(s.circle(33.0, -20.0, 2.3, 22), 4.4, 5.6),
        ball(31.8, -19.0, 1.5, 4.6, 7.0, 14),
        ball(34.2, -19.0, 1.5, 4.6, 7.0, 14),
        ball(33.0, -20.0, 0.7, 6.2, 8.2, 12),
        part(s.box(31.0, 35.0, -20.1, -19.9), 9.4, 9.6),
        part(s.box(31.0, 31.2, -20.1, -19.9), 6.6, 9.4),
        part(s.box(34.8, 35.0, -20.1, -19.9), 6.6, 9.4),
        # The Sun: a blue arch and the bird spread over it.
        part(s.box(35.6, 36.8, -8.6, -7.4), 0, 3.2),
        part(s.box(38.6, 39.8, -8.6, -7.4), 0, 3.2),
        part(s.box(35.6, 39.8, -8.6, -7.4), 3.2, 4.4),
        ball(37.7, -8.0, 1.0, 4.4, 6.9, 12),
        part(s.ring([(34.6, -8.2), (37.0, -8.3), (37.0, -7.7), (34.6, -7.8)]), 5.4, 6.4),
        part(s.ring([(38.4, -8.3), (40.8, -8.2), (40.8, -7.8), (38.4, -7.7)]), 5.4, 6.4),
        # The basin of the Star, up the slope, with its standing figure.
        part(s.circle(39.4, -44.4, 2.9, 20), 0, 0.8),
        part(s.circle(39.4, -44.4, 0.5, 10), 0.8, 3.6),
    ]
    empress = s.ring([(1.0, -1.2), (6.0, -1.6), (13.5, -1.2), (16.7, 0.6), (16.7, 7.0), (13.5, 8.8), (6.0, 9.0), (1.0, 8.2), (-0.8, 5.6), (-0.8, 1.6)])
    pool = s.ring([(24.3, 6.0), (26.0, 1.6), (27.6, -2.0), (26.3, -4.4), (27.6, -7.6), (31.4, -7.6), (35.4, -5.8), (32.2, -2.0), (33.0, -0.4),
                   (36.6, 2.4), (37.7, 6.0), (35.7, 10.7), (31.0, 12.7), (26.3, 10.7)])
    court = s.ring([(1.4, -22.8), (4.8, -22.8), (9.6, -23.4), (15.9, -22.4), (16.0, -20.1), (18.4, -15.8), (18.3, -11.5), (16.3, -8.2), (12.5, -6.0),
                    (8.4, -6.0), (4.7, -8.2), (2.6, -12.0), (1.4, -19.2)])
    # Its mark: the Magician's head with its raised hand, over the face with the open mouth and the stair into the pool.
    mark = ['....#.#....',
            '....###....',
            '...#.#.#...',
            '...##.##...',
            '....###....',
            '...#.#.#.#.',
            '...######.#',
            '...#...###.',
            '...#####...',
            '..#######..',
            '###########']
    # From below the pool, looking up the slope to the Magician.
    return {'o': [pool, empress, court, s.circle(33.0, -20.0, 3.3, 22), s.box(35.6, 39.8, -8.6, -7.4), s.circle(39.4, -44.4, 2.9, 20)], 'p': p, 'v': 345, 'g': mark}
