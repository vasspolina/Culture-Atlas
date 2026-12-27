"""L.A. Mayer Museum for Islamic Art, 2 HaPalmach Street, Jerusalem: a stone block whose bowed upper floor hangs over an
arcade of five arches, between two lower wings with fronts that curve the other way, above a walled terrace on the street.

Plan: measured on an aerial photograph (Esri World Imagery), set on OpenStreetMap's outline, which is right in place and
size but draws the curved fronts straight. Seen in photographs from HaPalmach Street, from the front and from the east.
Heights are estimated: read off the frontal photograph against the measured width of the middle block, and counted from the
forecourt at the foot of the terrace. The rear hall is known from the aerial only, so its height is a guess. The street rises
to the north-east, which is not drawn.
`along` runs north-east with the street front (bearing 54.5), `out` runs south-east to HaPalmach Street; the origin is
the record's pin, which lies about 35 m behind the front, beside the building.
"""


def draw(h):
    s = h.site(54.5, 31.768727777, 35.212836111)
    b, part, ring = s.box, h.part, s.ring

    def bow(a):                     # the middle front, bulging to the street
        return 42.8 - 1.9 * ((a - 8) / 10) ** 2

    def hollow(a, mid, half):       # the wings' fronts, curving inwards
        return 41.2 + 1.6 * ((a - mid) / half) ** 2

    def band(f, a0, a1, d0, d1, n=12):      # a strip following a curve, from d0 to d1 in front of it
        t = [a0 + (a1 - a0) * i / n for i in range(n + 1)]
        return ring([(a, f(a) + d1) for a in t] + [(a, f(a) + d0) for a in reversed(t)])

    def block(f, a0, a1, back, d=0, n=12):
        t = [a0 + (a1 - a0) * i / n for i in range(n + 1)]
        return ring([(a, f(a) + d) for a in t] + [(a1, back), (a0, back)])

    left, right = (lambda a: hollow(a, -9.2, 7.3)), (lambda a: hollow(a, 26.2, 8.3))
    p = [
        # The middle: the wall behind the arches, the overhanging upper floor and its parapet.
        part(block(bow, -2, 18, 33, -2.2), 0, 7.7),
        part(block(bow, -2, 18, 33), 7.7, 11.5),
        part(band(bow, -2, 18, -0.6, 0), 11.5, 12.6),
        # Over the arches, one band of wall.
        part(band(bow, -2, 18, -2.2, -0.7), 6.5, 7.7),
        # Rooflights behind the parapet.
        part(b(2.6, 5.2, 34.2, 37.2), 11.5, 12.2),
        part(b(6.8, 9.6, 34.2, 37.2), 11.5, 12.2),
        # The hall at the back, its rear wall hollowed.
        part(ring([(-1.5, 33), (-1.5, 23.6), (2, 24.3), (7.5, 24.6), (13, 24.3), (16.5, 23.6), (16.5, 33)]), 0, 11),
        # The stair blocks either side of it.
        part(b(-4.6, -1.5, 30.5, 34.5), 0, 10),
        part(b(16.5, 19.6, 30, 34.2), 0, 10.6),
        # The wings.
        part(block(left, -16.5, -2, 34.3), 0, 9),
        part(band(left, -16.5, -2, -0.6, 0), 9, 10),
        part(b(-16.5, -15.9, 34.3, 42.2), 9, 10),
        part(block(right, 18, 34.5, 34), 0, 9.2),
        part(band(right, 18, 34.5, -0.6, 0), 9.2, 10.2),
        part(b(33.9, 34.5, 34, 42.2), 9.2, 10.2),
        # The terrace before the arches and the walls that hold it on the street.
        part(ring([(-2, 40)] + [(a, bow(a) - 0.7) for a in (-2, 3, 8, 13, 18)] + [(18, 45.6), (-2, 45.6)]), 0, 3),
        part(b(-9, 2.6, 45.6, 48.4), 0, 3.2),
        part(b(12.4, 21, 45.6, 48.4), 0, 3.4),
    ]
    # The piers between the five arches.
    for a0, a1 in ((-2, 0.9), (3.1, 4.0), (6.4, 7.0), (9.4, 10.0), (12.4, 13.0), (15.2, 18)):
        p.append(part(band(bow, a0, a1, -2.2, -0.7, 3), 3, 6.5))
    o = ring([(-16.5, 34.3), (-4.6, 34.3), (-4.6, 30.5), (-1.5, 30.5), (-1.5, 23.6), (16.5, 23.6), (16.5, 30), (19.6, 30), (19.6, 34),
              (34.5, 34), (34.5, 42.8), (21, 42.8), (21, 48.4), (-9, 48.4), (-9, 42.8), (-16.5, 42.8)])
    # The bowed upper floor with its slit windows over the arches, a wing on either side.
    mark = ['..#######..',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '###########',
            '###########',
            '##.##.##.##',
            '##.##.##.##',
            '##.##.##.##',
            '###########']
    return {'o': [o], 'p': p, 'v': 324, 'g': mark}
