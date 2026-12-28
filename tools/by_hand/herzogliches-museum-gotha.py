"""Herzogliches Museum Gotha, in the park south of Schloss Friedenstein (Franz von Neumann the Elder, as OpenStreetMap
records it): a long neo-Renaissance block with a small steep-roofed pavilion at each corner. In the middle a rounded
slate roof carries an eight-sided lantern with a glass top. The side to the castle has an open two-storey loggia with
paired columns over a double flight of steps; the park side has a square projection of three windows.

Measured: the state's building model (LoD2, DETHL53P0000kgyl, read through basemap.de): walls, eaves 20.4 m, wing ridge
22.4, top 28.8, loggia roof 19.4. It draws the middle roof as a plain tent and leaves the corner roofs out, so these come
from photographs, scaled by the known width of the front: levels of the loggia's columns, the rounded roof to
24.2 m, the lantern to 26.1 and its roofs, the corner roofs to about 24.9. OpenStreetMap way 25613963 has the same
outline within about a metre. Photographs seen: the castle side square on (three) and from above (three), the park side
square on (four) and from above (two), the east end from the lawn. Estimated: how far the steps come forward.
Left out: the carved gables over the two middles, statues, dormers, chimneys, flagpole, and a small low addition at
the east end that shows only in the aerial.

Frame: h.site(73.5, 50.94354, 10.70572), the record's pin: `along` runs east-north-east, `out` to the park.
"""
import math


def draw(h):
    B = 73.5
    s = h.site(B, 50.94354, 10.70572)
    P = []

    def box(a0, a1, o0, o1, *more, falls=None):
        q = h.part(s.box(a0, a1, o0, o1), *more)
        q[5] = falls
        P.append(q)

    def slopes(a, o, wa, wo, low, inset, high):
        """A steep roof on a rectangle (centre, half sizes) from low to high, flat on top, its edge inset wide."""
        va, vo = wa - inset, wo - inset
        box(a - va, a + va, o - vo, o + vo, low, high)
        for ring, falls in (([(-wa, -wo), (wa, -wo), (va, -vo), (-va, -vo)], B - 90), ([(wa, wo), (-wa, wo), (-va, vo), (va, vo)], B + 90),
                            ([(wa, -wo), (wa, wo), (va, vo), (va, -vo)], B), ([(-wa, wo), (-wa, -wo), (-va, -vo), (-va, vo)], B + 180)):
            q = h.part(s.ring([(a + x, o + y) for x, y in ring]), low, high, high - low, 'skillion')
            q[5] = falls % 360
            P.append(q)

    def eight(r):
        r /= math.cos(math.radians(22.5))
        return s.ring([(.1 + r * math.cos(math.radians(22.5 + 45 * i)), -1.1 + r * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)])

    # The long block and the corner pavilions.
    box(-36.3, 36.6, -11.7, 10.7, 0, 22.4, 2, 'hipped')
    for a, o in ((-34, -8.9), (34.1, -9.9), (-34, 8.6), (34.2, 7.7)):
        box(a - 3.5, a + 3.5, o - 3.4, o + 3.4, 0, 20.4)
        slopes(a, o, 3.4, 3.3, 20.4, 1.6, 24.2)
        box(a - 2, a + 2, o - 1.9, o + 1.9, 24.2, 24.9, .7, 'pyramidal')
    # The middle, its rounded roof and the lantern.
    box(-12.1, 11.8, -12.5, 11.1, 0, 20.4)
    slopes(-.1, -1.1, 11.7, 11.2, 20.4, 1.4, 22.3)
    slopes(-.1, -1.1, 10.3, 9.8, 22.3, 2, 23.5)
    slopes(-.1, -1.1, 8.3, 7.8, 23.5, 1.9, 24.2)
    P.append(h.part(eight(6), 24.2, 26.1))
    P.append(h.part(eight(6.4), 26.1, 28.4, 2.3, 'pyramidal'))
    P.append(h.part(eight(3.2), 27.3, 28.8, 1.2, 'pyramidal'))
    box(-6.5, 7.6, 11.1, 15.4, 0, 20)          # projection to the park
    # Loggia to the castle: base, columns in pairs on two storeys, entablatures.
    box(-6.7, 7, -15.1, -12.5, 0, 5)
    box(-6.7, 7, -15.1, -12.5, 10.2, 12.2)
    box(-6.7, 7, -15.1, -12.5, 17.3, 19.6)
    for a in (-6.25, -5.5, -2.3, -1.55, 1.85, 2.6, 5.8, 6.55):
        for low, high in ((5, 10.2), (12.2, 17.3)):
            P.append(h.part(s.circle(a, -14.7, .33, 8), low, high))
    # Double flight of steps.
    box(-2.2, 2.5, -17, -15.1, 0, 4.8)
    for i in range(6):
        z = round(4.2 - i * .6, 1)
        box(-2.9 - i * .7, -2.2 - i * .7, -17, -15.1, 0, z)
        box(2.5 + i * .7, 3.2 + i * .7, -17, -15.1, 0, z)
    box(-7.6, 7.9, -19, -15.1, 0, .9)
    box(-5.6, 5.9, -20, -19, 0, .45)
    o = s.ring([(-37.5, -12.3), (-30.5, -12.3), (-30.5, -11.7), (-12.1, -11.7), (-12.1, -12.5), (-6.7, -12.5), (-7.6, -15.1), (-7.6, -19), (-5.6, -19),
                (-5.6, -20), (5.9, -20), (5.9, -19), (7.9, -19), (7.9, -15.1), (7, -12.5), (11.8, -12.5), (11.8, -11.7), (30.6, -11.7), (30.6, -13.3),
                (37.6, -13.3), (37.6, -6.5), (36.6, -6.5), (36.6, 4.3), (37.7, 4.3), (37.7, 11.1), (30.7, 11.1), (30.7, 10.7), (11.8, 10.7), (11.8, 11.1),
                (7.6, 11.1), (7.6, 15.4), (-6.5, 15.4), (-6.5, 11.1), (-12.1, 11.1), (-12.1, 10.7), (-30.5, 10.7), (-30.5, 12), (-37.5, 12),
                (-37.5, 5.2), (-36.3, 5.2), (-36.3, -5.5), (-37.5, -5.5)])
    return {
        'o': [o],
        'p': P,
        'v': 145,           # from the castle side, at the loggia, turned enough to show the west end
        'g': ['.....#.....',
              '....###....',
              '#..#####..#',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '###########'],
    }
