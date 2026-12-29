"""John Michael Kohler Arts Center, 608 New York Avenue, Sheboygan, Wisconsin.

Flat-roofed galleries wrap the Kohler family's old house. The way in is through a low brick and glass hall on the avenue, with a
glazed gable running down its middle; behind it stands a taller glazed roof set across the galleries. The house, with its
low-pitched roofs, flat raised centre and eight-sided corner tower, is at the south-east; a small gabled garden pavilion is at the west.

Measured, from the open laser survey of 2018 (USGS 3DEP, WI_Oshkosh_3Rivers_B2_2018), above the paving at the entrance
(193.3 m above sea; the avenue lies about 1.3 m lower): west gallery 7.8 m with its walls at 9.2, east gallery 8.35, middle and north
6.7, entrance hall 6.3 with its gable at 9.1, cross skylight 9.2 to 12.2, house eaves 7.6 and ridges 9.2, raised centre 9.6, tower 10.7,
garden pavilion 7.5. The plan is the survey's, moved 1.2 m north to sit on OpenStreetMap ways 456699463 and 873143908, whose
north side is drawn about 2 m short; the Esri aerial agrees with the survey's plan.
Seen in photographs: the entrance side, the house from the garden, the garden pavilion.
Simplified: the house's roofs; its glazed side bays are plain blocks. Trees hide the house's south porch from the survey, so
it is left out, as are the glass canopies on brackets, roof machinery, the yard at the back and the garden ruins.

`along` runs east along New York Avenue (bearing 89.2), `out` south towards it.
"""
import math

B = 89.2


def draw(h):
    s = h.site(B, 43.752233, -87.709722)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def tilt(pts, base, low, high, da, do):
        """A roof plane falling from high to low towards (da, do)."""
        q = h.part(s.ring(pts), base, high, round(high - low, 2), 'skillion')
        q[5] = round((B + math.degrees(math.atan2(do, da))) % 360)
        p.append(q)

    def gable_a(a0, a1, o0, o1, eave, ridge, base):
        """Ridge along `along`."""
        m = (o0 + o1) / 2
        tilt([(a0, o0), (a1, o0), (a1, m), (a0, m)], base, eave, ridge, 0, -1)
        tilt([(a0, m), (a1, m), (a1, o1), (a0, o1)], base, eave, ridge, 0, 1)

    def gable_o(a0, a1, o0, o1, eave, ridge, base):
        """Ridge along `out`."""
        m = (a0 + a1) / 2
        tilt([(a0, o0), (m, o0), (m, o1), (a0, o1)], base, eave, ridge, -1, 0)
        tilt([(m, o0), (a1, o0), (a1, o1), (m, o1)], base, eave, ridge, 1, 0)

    # west gallery and its raised walls
    box(-100.2, -43.2, -53.3, -24.7, 7.8)
    box(-100.2, -43.2, -53.3, -52.3, 9.2, 7.8)
    box(-100.2, -70, -25.7, -24.7, 9.2, 7.8)
    box(-47, -29.6, -25.7, -24.7, 9.2, 6.7)
    box(-100.2, -99.4, -52.3, -25.7, 9.2, 7.8)
    gable_a(-70, -47, -35, -24.7, 9.2, 12.2, 7.8)
    # middle, north and east
    box(-43.2, -29.6, -53.3, -24.7, 6.7)
    box(-57, -19, -69.2, -53.3, 6.7)
    box(-57, -48, -73.3, -69.2, 6.7)
    box(-29.6, -5, -53.3, -24.7, 8.35)
    box(-29.6, -5, -53.3, -52.3, 9.1, 8.35)
    box(-44.7, -34, -24.7, -20.4, 6.7)
    # entrance hall with its glazed gable
    box(-73.7, -44.7, -24.7, -1.8, 6.3)
    gable_o(-63.6, -54.4, -24.7, -1.8, 6.6, 9.1, 6.3)
    # garden pavilion and its passage
    p.append(h.part(s.ring([(-89, -24.7), (-85.4, -24.7), (-86, -20), (-87.2, -13.2), (-90.6, -13.2), (-90, -17)]), 0, 3.5))
    gable_o(-91.4, -85.8, -13.2, -2.6, 6.2, 7.5, 0)
    gable_a(-92.4, -84.6, -9.3, -5.2, 6.2, 7, 0)
    # the Kohler house
    box(-29.4, -20.7, -24.7, -9.8, 7.1)
    gable_o(-24.9, -14.7, -19.2, 3.7, 7.6, 9.2, 0)
    gable_a(-29.6, -19.8, -9.8, -2.4, 7.5, 9.2, 0)
    box(-22, -16.2, -12.2, -1, 9.6)
    p.append(h.part(s.ring([(-15.7 + 3 * math.cos(math.radians(t)), -6.3 + 3 * math.sin(math.radians(t))) for t in range(22, 380, 45)]), 0, 10.7, 1, 'pyramidal'))
    box(-14.7, -13.1, -16, -9.3, 3.9)
    box(-14.7, -13.1, -.3, 3.7, 3.9)
    o = [(-100.2, -53.3), (-57, -53.3), (-57, -73.3), (-48, -73.3), (-48, -69.2), (-19, -69.2), (-19, -53.3), (-5, -53.3), (-5, -24.7), (-20.7, -24.7),
         (-20.7, -19.2), (-14.7, -19.2), (-13.1, -16), (-12.7, -6.3), (-13.1, 3.7), (-24.9, 3.7), (-24.9, -2.4), (-29.6, -2.4), (-29.4, -24.7),
         (-34, -24.7), (-34, -20.4), (-44.7, -20.4), (-44.7, -1.8), (-73.7, -1.8), (-73.7, -24.7), (-85.4, -24.7), (-86, -20), (-87.2, -13.2),
         (-85.8, -13.2), (-84.6, -9.3), (-84.6, -5.2), (-85.8, -2.6), (-91.4, -2.6), (-92.4, -5.2), (-92.4, -9.3), (-91.4, -13.2), (-90.6, -13.2),
         (-90, -17), (-89, -24.7), (-100.2, -24.7)]
    return {'o': [s.ring(o)], 'p': p, 'v': 340, 'g': [
        '.....#.....',
        '....###....',
        '...##.##...',
        '..##...##..',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########']}
