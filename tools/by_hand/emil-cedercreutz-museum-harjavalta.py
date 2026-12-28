"""Emil Cedercreutz Museum, Harjavalta: a low white museum of several wings joined in a chain down the slope, each under its own low-pitched
metal roof. From the car park: at the right the wing with bronze reliefs along its wall, at the left a gabled hall, between them the glazed
entrance link; behind, the tall single-pitch wing whose west end carries two arched reliefs.

Measured: every roof edge, eaves, ridge and pitch, from the National Land Survey's open laser scan of 2022, above the entrance yard (40.0 m
above sea), and checked against the survey's aerial: single-pitch wing 4.8 to 5.7 m, relief wing 2.6 to 3.8, entrance hall eaves 5.9 and
ridge 7.7, middle hall 8.6 at its high window step, south hall ridge 7.6. The ground climbs about 2 m towards the south hall; the walls
are drawn down to the yard level.
Estimated: walls half a metre inside the eaves of the gabled halls.
Left out: windows and wall reliefs, brick chimney, small roof vents, flagpoles, garden sculpture, the stone hut, and the separate green-roofed house to the west.

`along` runs east-south-east (bearing 114.8), `out` south-south-west, up the slope.
"""
B = 114.8


def draw(h):
    s = h.site(B, 61.294444, 22.187778)
    p = []

    def shed(a0, a1, o0, o1, lo, hi, north=True):
        p.append(h.part(s.box(a0, a1, o0, o1), 0, hi, round(hi - lo, 2), 'skillion'))
        p[-1][5] = round((B + (270 if north else 90)) % 360, 1)

    def hall(a0, a1, o0, o1, eaves, ridge, e=.5):
        p.append(h.part(s.box(a0 + e, a1 - e, o0 + e, o1 - e), 0, eaves - .25))
        p.append(h.part(s.box(a0, a1, o0, o1), eaves - .25, ridge, round(ridge - eaves, 2), 'gabled'))

    def cross(a0, a1, o0, o1, eaves, ridge):
        p.append(h.part(s.box(a0, a1, o0, o1), 0, ridge, round(ridge - eaves, 2), 'gabled'))
        if a1 - a0 > o1 - o0:
            p[-1][6] = 1

    # north wing with the arched reliefs, and its leg to the entrance
    shed(-20.1, 6.9, -24.2, -12.8, 4.75, 5.72)
    shed(-7, 5.6, -12.8, -8.2, 5.72, 6)
    # relief wing by the car park
    shed(6.9, 29, -18.5, -8.3, 2.55, 3.8)
    # glazed entrance link
    p.append(h.part(s.box(-6, 1.4, -8.2, 2.9), 0, 2.7))
    p.append(h.part(s.box(-6.9, 2.4, -8.2, 2.9), 2.7, 3))
    # entrance hall, its low east end, and their long roof lights
    hall(-11.8, 19.6, 2.4, 16.6, 5.9, 7.7)
    hall(19.1, 28.6, 2.8, 15.8, 2.8, 4.5)
    p.append(h.part(s.box(-11.3, 19.3, 6.1, 7.1), 6.5, 8.4))
    p.append(h.part(s.box(19.6, 28.2, 6.2, 7), 3.3, 5.2))
    # cross wing to the middle hall
    cross(-7, 8.2, 14.5, 25.5, 5.4, 7.1)
    p.append(h.part(s.box(-11.5, -7, 15.5, 22.2), 0, 2.95))
    # middle hall: the two pitches meet in a window step
    shed(-30, 10.7, 20.9, 26.5, 5.95, 7.2)
    shed(-30, 10.7, 26.5, 37, 5.95, 8.6, False)
    # cross wing to the south hall
    cross(-25, -12.6, 35.5, 45, 5.35, 6.65)
    p.append(h.part(s.box(-29.7, -26.5, 36.5, 42.8), 0, 2.7))
    # south hall
    hall(-51.3, -10.6, 42.3, 55.3, 5.85, 7.62)
    p.append(h.part(s.box(-50.8, -11.1, 46, 46.9), 6.4, 8.38))
    o = [(-20.1, -24.2), (6.9, -24.2), (6.9, -18.5), (29, -18.5), (29, -8.3), (1.4, -8.2), (1.4, 2.4), (19.1, 2.4), (19.1, 2.8), (28.6, 2.8),
         (28.6, 15.8), (19.6, 15.8), (19.6, 16.6), (8.2, 16.6), (8.2, 20.9), (10.7, 20.9), (10.7, 37), (-12.6, 37), (-12.6, 42.3),
         (-10.6, 42.3), (-10.6, 55.3), (-51.3, 55.3), (-51.3, 42.3), (-29.7, 42.3), (-30, 20.9), (-11.5, 20.9), (-11.8, 2.4), (-6, 2.4),
         (-6, -8.2), (-7, -8.2), (-7, -12.8), (-20.1, -12.8)]
    return {'o': [s.ring(o)], 'p': p, 'v': 322,
            'g': ['...........',
                  '.....####..',
                  '#######....',
                  '#.#.#.#####',
                  '#.#.#.#.#.#',
                  '###########']}
