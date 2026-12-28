"""Huntington Museum of Art, West Virginia: low flat-roofed brick blocks round a court, a stone entrance with two pillars, and a stepped glass conservatory.

Measured: the plan is OpenStreetMap's; every height, and the lines between roofs, come from the open laser survey of 2018
(WV_FEMAR3_Southcentral_B3_2018). The survey sits 3 m off the map here with the same sizes, and the map is followed. Heights are above the
forecourt on the east: entrance block 6.7 to 6.9 m, brick front 5.9 m, south and west blocks 7.2 to 7.3 m, court range 4.6 m,
conservatory walls 7.4 m and glass roofs 8.2 m. The aerial of today shows the same blocks. Scaled from a square-on photograph against
those figures: the opening of the entrance, 5.1 m, its pillars and its platform. Estimated: the depth of the opening and of the platform.
The separate studio buildings and greenhouses on the west are left out.

`along` runs north by west with the entrance front, `out` east by north to the forecourt; the zero is 38.393, -82.4344, the record's
pin of December 2026, which falls in the court.
"""
import math

B = 343.8


def draw(h):
    s = h.site(B, 38.393, -82.4344)
    p = []
    box = lambda a0, a1, o0, o1: [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]
    add = lambda pts, base, top: p.append(h.part(s.ring(pts), base, top))

    def tilt(pts, base, low, high, da, do):
        """A roof plane falling from high to low towards (da, do)."""
        q = h.part(s.ring(pts), base, high, round(high - low, 2), 'skillion')
        q[5] = round((B + math.degrees(math.atan2(do, da))) % 360)
        p.append(q)

    # the range round the court and its long rooflight
    add([(-57, -26.4), (-30.6, -26.8), (-30.4, -19), (-26.8, -19), (-20.1, -19), (-20.1, -9.8), (-39, -9.5), (-38.8, 9.2), (-20, 9), (-20, 16.6),
         (-52.1, 17.1), (-52.6, -15.9), (-57, -15.9)], 0, 4.6)
    add(box(-52.4, -34, -21.8, -18.7), 4.6, 7.4)
    # west block, north range, south wing
    add([(-26.8, -26.7), (-11.6, -26.9), (-11.8, -37.5), (-16.3, -37.4), (-16.3, -42.9), (2.1, -43.2), (2.4, -23.5), (.3, -23.5), (.3, -9.9),
         (-20.1, -9.8), (-20.1, -19), (-26.8, -19)], 0, 7.3)
    add([(.3, -23.5), (8.3, -23.6), (8.7, 4.8), (-3.5, 4.8), (-3.8, -9.9), (.3, -9.9)], 0, 5.8)
    add([(-39.1, 12), (-24.4, 12), (-24.2, 41.4), (-28.2, 41.4), (-28.2, 39.7), (-38.8, 39.8)], 0, 7.2)
    # entrance front
    add(box(-20, -3.4, 9, 17), 0, 5.9)
    add(box(2.6, 8.5, 14, 17), 0, 5.9)
    add(box(-3.4, 18.9, 4.8, 14), 0, 6.7)
    add(box(-3.4, 2.6, 14, 16.8), 0, 6.9)
    add(box(-3.4, 2.6, 16.8, 18.2), 5.1, 6.9)
    for a0, a1 in ((-3.4, -2.4), (-1.6, -1.1), (.4, .9), (1.6, 2.6)):
        add(box(a0, a1, 16.8, 18.2), .9, 5.1)
    add(box(-5.3, 4.5, 16.8, 20.4), 0, .9)
    add(box(-3.9, 3.1, 20.4, 21.4), 0, .45)
    # conservatory: three glass-roofed steps, with sloping glass in the corners between them
    add([(8.5, 14), (18.9, 14), (19, 21.2), (12.9, 21.2), (8.5, 17)], 0, 4)
    for a, o0, o1 in ((12.9, 21.2, 27.4), (19.1, 27.4, 33.4), (24.6, 33.4, 39.1)):
        m = (o0 + o1) / 2
        tilt(box(a, 31, o0, m), 0, 7.4, 8.2, 0, -1)
        tilt(box(a, 31, m, o1), 0, 7.4, 8.2, 0, 1)
    tilt([(12.9, 27.4), (19.1, 27.4), (19.1, 33.4)], 0, 4, 5.8, -1, 1)
    tilt([(19.1, 33.4), (24.6, 33.4), (24.6, 39.1)], 0, 4, 5.8, -1, 1)
    o = s.ring([(-57, -26.4), (-11.6, -26.9), (-11.8, -37.5), (-16.3, -37.4), (-16.3, -42.9), (2.1, -43.2), (2.4, -23.5), (8.3, -23.6), (8.7, 4.8), (18.9, 4.8),
                (19, 21.2), (31, 21.2), (31, 39.1), (24.6, 39.1), (12.9, 27.4), (12.9, 21.2), (8.5, 17), (4.5, 17), (4.5, 20.4), (-5.3, 20.4), (-5.3, 17), (-20, 17),
                (-24.4, 17), (-24.2, 41.4), (-28.2, 41.4), (-28.2, 39.7), (-38.8, 39.8), (-39.1, 16.9), (-52.1, 17.1), (-52.6, -15.9), (-57, -15.9)])
    court = s.ring([(-39, -9.5), (-3.8, -9.9), (-3.4, 9), (-38.8, 9.2)])
    return {'o': [o, court], 'p': p, 'v': 280, 'g': [
        '..#######..',
        '..#######..',
        '###########',
        '###########',
        '###.#.#.###',
        '###.#.#.###',
        '###.#.#.###',
        '###.#.#.###',
        '###########']}
