"""Ali Akbar Sanati Museum, on the north-west corner of Toopkhaneh (Imam Khomeini) Square, Tehran: the two-storey brick
house where Ferdowsi Street starts, about a hundred years old (Kojaro), with a rounded corner that holds the door.

The plan is OpenStreetMap's, corrected on Esri's satellite picture, which shows the L of two wings, the curve of the
corner and the hipped sheet roof behind a parapet; the small yard in the north-west angle is left open. The heights are
estimated from people on Kojaro's two street photographs: cornice about 8.5 m, parapet about 9 m, upper floor from
about 4.4 m. The roof is too low to be seen from the street, so its rise (1.6 m) is a guess. The giant columns are
placed by eye; the yard sides were not seen. `along` runs east (85 degrees), `out` south towards the square.
"""
import math


def draw(h):
    s = h.site(85, 35.686194, 51.420278)
    part = h.part
    w, e, n, so, yard_a, yard_o, r = -13.6, 7.7, -16.4, 4.2, -5.9, -8.8, 6.0

    def plan(d):
        """The L-shaped outline drawn in by d metres (out when negative), with the corner on the square rounded."""
        ca, co, rr = e - r, so - r, r - d
        arc = [(ca + rr * math.cos(math.radians(t)), co + rr * math.sin(math.radians(t))) for t in range(0, 91, 10)]
        return s.ring([(yard_a + d, n + d), (e - d, n + d)] + arc + [(w + d, so - d), (w + d, yard_o + d), (yard_a + d, yard_o + d)])

    p = [part(plan(0), 0, 8.0),
         part(plan(-0.15), 0, 0.9),                  # stone foot
         part(plan(-0.45), 8.0, 8.5),                # cornice
         part(plan(-0.1), 8.5, 9.0)]                 # parapet
    for i in range(4):                               # the hipped roof, in steps
        p.append(part(plan(1.0 + 1.55 * i), 9.0 + 0.4 * i, 9.4 + 0.4 * i))
    # Giant columns between the bays, on the square and on Ferdowsi Street.
    for a in (-13.3, -10.0, -6.6, -3.2, 0.9):
        p.append(part(s.box(a - 0.3, a + 0.3, so, so + 0.4), 0.9, 8.0))
    for o in (-16.0, -12.8, -9.6, -6.4, -2.6):
        p.append(part(s.box(e, e + 0.4, o - 0.3, o + 0.3), 0.9, 8.0))
    # The balcony over the door on the curve, with its railing.
    ca, co = e - r, so - r
    p.append(part(s.arc(ca, co, r - 0.2, r + 1.2, 27, 63, 8), 4.2, 4.5))
    p.append(part(s.arc(ca, co, r + 1.1, r + 1.2, 27, 63, 8), 4.5, 5.4))
    # The attic blocks at both ends of the curve.
    for t0, t1 in ((-4, 5), (85, 94)):
        p.append(part(s.arc(ca, co, r - 0.6, r + 0.55, t0, t1, 3), 8.5, 9.35))
    mark = ['...#####...',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###.....###',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###.#.#.###']
    return {'o': [plan(0)], 'p': p, 'v': 310, 'g': mark}
