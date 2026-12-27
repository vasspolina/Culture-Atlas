"""Home for Cooperation, in the buffer zone at the Ledra Palace crossing, Nicosia (1950s; restored, Europa Nostra 2014).

From photographs of the west front and of the rounded north end (Wikimedia Commons; European Heritage Awards) and Esri's
aerial view. A long wedge of two storeys, square at the south and round at the narrow north end. A white band runs round
it over the ground floor and another, wider, at the roof; the ground floor stands behind a row of columns, and upstairs
a long open balcony is cut into the west front, stopping at the stone-faced round end. On the roof: a railing, the
stair's head and, at the north tip, the small open lookout with a pointed roof.

The outline is OpenStreetMap's, 29 by 15.6 m, and agrees with the aerial view. Heights are reckoned from the photograph
of the west front against its mapped length: bands at 4.1 to 4.9 m and 7.7 to 8.8 m. Estimated: the depth of the
balcony, 1.6 m, and the lookout. The lower outbuilding south-east of it is left out. `along` runs north up the west
front, 18.6 degrees east of north, from its south end; `out` runs east.
"""
import math


def draw(h):
    lat, lon = h.pin
    s = h.site(18.6, lat - 12.2 / 111320, lon - 11.2 / 91000)
    part = h.part

    def wedge(d, a0=0.0, west=None):
        """The outline drawn in by d: west front, round north end, east side."""
        w = d if west is None else west
        c, o0, o1 = 24.6, w, 8.9 - d
        mid, r = (o0 + o1) / 2, (o1 - o0) / 2
        nose = [(c + (4.8 - d) * math.sin(math.pi * i / 14), mid - r * math.cos(math.pi * i / 14)) for i in range(15)]
        return [(a0 + d, o0)] + nose + [(8.4 + d, 15.6 - d), (8.4 + d, 9.2 - d), (a0 + d, 9.2 - d)]

    p = []
    p.append(part(s.ring(wedge(-0.6)), 0, 0.4))                             # the paved step
    p.append(part(s.ring(wedge(0.35, 0.4, 2.0)), 0.4, 4.1))                 # ground floor, behind the columns
    p.append(part(s.ring(wedge(0)), 4.1, 4.9))                              # lower band, the balcony's floor
    p.append(part(s.ring(wedge(0.2, 1.0, 1.7)), 4.9, 7.7))                  # upper floor behind the balcony
    # The stone-faced round end, flush with the band.
    end = [q for q in wedge(0.15) if q[0] >= 24.5]
    p.append(part(s.ring([(20.0, 0.15)] + end + [(20.0, 9.0)]), 4.9, 7.7))
    p.append(part(s.ring([(21.0, 0.6)] + [q for q in wedge(0.6) if q[0] >= 24.5] + [(21.0, 8.4)]), 0.4, 4.1))
    p.append(part(s.ring(wedge(-0.15)), 7.7, 8.8))                          # roof band
    # Columns along the west front and round the end.
    for a in (0.4, 4.2, 8.0, 11.8, 15.6, 19.4, 23.2):
        p.append(part(s.box(a - 0.2, a + 0.2, 0.15, 0.55), 0.4, 4.1))
    for t in (25, 60, 95, 130, 160):
        x = math.radians(t)
        p.append(part(s.circle(24.6 + 4.55 * math.sin(x), 4.45 - 4.2 * math.cos(x), 0.22, 10), 0.4, 4.1))
    # The railings of the balcony and of the roof.
    p.append(part(s.box(0.1, 20.0, 0.08, 0.15), 5.75, 5.85))
    p.append(part(s.box(0.1, 0.17, 0.08, 1.7), 5.75, 5.85))
    rail = wedge(0.1)
    west = rail[:16]
    for z in (9.2, 9.65):
        p.append(part(s.ring(west + [(a - 0.03 if a < 24.6 else a - 0.08, o + (0.08 if o < 4.4 else -0.08)) for a, o in reversed(west)]), z, z + 0.08))
    # The stair's head, and the lookout at the tip.
    p.append(part(s.box(10.2, 14.3, 2.0, 6.4), 8.8, 11.3))
    for a in (25.2, 26.9):
        for o in (3.6, 5.3):
            p.append(part(s.box(a - 0.14, a + 0.14, o - 0.14, o + 0.14), 8.8, 11.0))
    p.append(part(s.box(24.8, 27.3, 3.2, 5.7), 11.0, 12.0, 0.8, 'pyramidal'))
    mark = ['.#.........',
            '###........',
            '#.#........',
            '###########',
            '###########',
            '####.#.#.#.',
            '####.#.#.#.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [s.ring(wedge(0))], 'p': p, 'v': 135, 'g': mark}
