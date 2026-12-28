"""Pori Art Museum, on the south bank of the Kokemäenjoki: a long one-storey plastered hall between two two-storey end ranges, each with a
raised corner pavilion at both ends, and behind it a low flat-roofed building joined to the hall by two glazed passages.

Measured: every roof height and edge, from the National Land Survey's open laser scan of 2022, above the pavement at the river front
(4.25 m above sea): hall eaves 6.1 m, roof 7.9, raised ridge light 8.5, end ranges 8.3 at the eaves and 9.5 at the ridge, corner pavilions
9.3 at the parapet and 10.5 at the top, back building 4.6, passages 2.7. The plan is OpenStreetMap's, which agrees with the scan and with the
aerial. The side streets climb about 1.5 m towards the back, where the walls stand that much lower.
Estimated: the split between cornice and parapet on the pavilions, from photographs; the parapet along the river front, which the scan
shows at 7 m in most places, is drawn unbroken although railings fill parts of it. Left out: chimneys, ventilation, awnings.

`along` runs east-south-east with the river front (bearing 103.2), `out` south-south-west, away from the river.
"""
B = 103.2


def draw(h):
    s = h.site(B, 61.4901, 21.7942)
    p = []

    def flat(a0, a1, o0, o1, base, top):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def slope(a0, a1, o0, o1, base, low, high, turn):
        """A roof slope falling towards `turn` degrees from `along` (90 = out)."""
        q = h.part(s.box(a0, a1, o0, o1), base, high, round(high - low, 2), 'skillion')
        q[5] = round((B + turn) % 360, 1)
        p.append(q)

    # the hall: walls, two slopes, the raised ridge light, the river parapet
    flat(-35.9, 28.7, -10.1, 12.5, 0, 6.1)
    slope(-35.9, 28.7, -10.6, 1, 6, 6.1, 8, 270)
    slope(-35.9, 28.7, 1, 12.9, 6, 6.1, 8, 90)
    flat(-21, 14, -1, 2.8, 7.5, 8.5)
    flat(-35.4, 28.7, -10.1, -9.7, 6, 6.95)
    # the end ranges
    for a0, a1 in ((-43.6, -35.9), (28.7, 36)):
        flat(a0, a1, -8, 9, 0, 8.3)
        m = (a0 + a1) / 2
        p.append(h.part(s.box(a0 - .3, m, -8, 9), 8.1, 9.5, 1.2, 'skillion'))
        p[-1][5] = round((B + 180) % 360, 1)
        p.append(h.part(s.box(m, a1 + .3, -8, 9), 8.1, 9.5, 1.2, 'skillion'))
        p[-1][5] = B
        for o0, o1 in ((-12.1, -7), (7.7, 12.8)):
            flat(a0, a1, o0, o1, 0, 8.1)
            flat(a0 - .4, a1 + .4, o0 - .4, o1 + .4, 8.1, 8.4)
            p.append(h.part(s.box(a0 + .1, a1 - .1, o0 + .1, o1 - .1), 8.4, 10.6, 1.3, 'hipped'))
    # the east range is deeper behind
    flat(24, 28.7, .8, 12.5, 0, 8.3)
    slope(24, 28.7, .8, 12.5, 8.3, 8.4, 9.2, 180)
    # the low building behind and the passages to it
    flat(-26.8, 19.1, 23.5, 31.6, 0, 4.6)
    flat(-19.8, -17.4, 12.5, 23.5, 0, 2.7)
    flat(9.7, 12.3, 12.5, 23.5, 0, 2.7)
    o = [(-43.6, -12.1), (-35.9, -12.1), (-35.9, -10.1), (28.7, -10.1), (28.7, -12.1), (36, -12.1), (36, 12.8), (12.3, 12.8), (12.3, 23.5),
         (19.1, 23.5), (19.1, 31.6), (-26.8, 31.6), (-26.8, 23.5), (9.7, 23.5), (9.7, 12.8), (-17.4, 12.8), (-17.4, 23.4), (-19.8, 23.4),
         (-19.8, 12.8), (-43.6, 12.8)]
    return {'o': [s.ring(o)], 'p': p, 'v': 215,
            'g': ['.#.......#.',
                  '###.....###',
                  '#.#######.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#']}
