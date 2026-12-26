"""Museu de Arte Contemporanea de Niteroi, Mirante da Boa Viagem (Oscar Niemeyer, 1996).

From Commons photographs (from the forecourt with the ramp at the left, "Contemporary Art Museum in Niteroi City 1.jpg";
from the ramp, "MAC Niteroi.jpg"; from under the bowl) and the Esri aerial. Published: 16 m high, about 50 m across the
roof, one round column 9 m thick. The circle is OpenStreetMap's outline (24.9 m radius). Estimated: the heights of the
belly, the window band and the rim, measured on the first photograph against the 16 m; the ramp's heights. The ramp's
course is traced from the aerial. The pool under the bowl is left out, being level with the ground.
`along` runs north and `out` runs east from the middle of the bowl.
"""
import math


def draw(h):
    s = h.site(0, -22.907934, -43.125873)
    part = h.part
    p = []
    # The column and its flare, then the belly, the glazed band (set in a little) and the leaning rim above it.
    for radius, base, top in ((4.5, 0, 4.0), (6.0, 4.0, 4.5), (9.0, 4.5, 5.1), (11.6, 5.1, 6.0), (13.5, 6.0, 7.0), (15.0, 7.0, 8.0),
                              (14.7, 8.0, 9.2), (16.2, 9.2, 10.4), (17.7, 10.4, 11.5),
                              (20.4, 11.5, 12.4), (21.8, 12.4, 13.3), (22.8, 13.3, 14.2), (23.8, 14.2, 15.1), (24.8, 15.1, 16.0)):
        p.append(part(s.circle(0, 0, radius, 48), base, top))

    def run(line, wide):
        """A strip of ramp along a line of (along, out)."""
        left, right = [], []
        for i, (a, o) in enumerate(line):
            b, c = line[max(i - 1, 0)], line[min(i + 1, len(line) - 1)]
            da, do = c[0] - b[0], c[1] - b[1]
            n = math.hypot(da, do)
            left.append((a - do / n * wide / 2, o + da / n * wide / 2))
            right.append((a + do / n * wide / 2, o - da / n * wide / 2))
        return s.ring(left + right[::-1])

    # The ramp: up from the forecourt, a bend toward the bowl, then the loop beside it that climbs to the upper door.
    line = [(49.4, -11.5), (48.9, -5), (48.0, 1), (46.3, 5), (43.2, 6.7), (39.5, 6.0), (35.6, 3.6), (31.5, 1.0), (27.5, -0.4), (23.0, -0.2), (17.5, 1.5)]
    for (i, j), top in zip(((0, 2), (2, 4), (4, 6), (6, 8), (8, 10)), (1.6, 2.7, 3.8, 5.0, 6.1)):
        p.append(part(run(line[i:j + 1], 5.0), 0 if i == 0 else top - 1.7, top))
    turn = lambda d0, d1: [(28.9 + 4.0 * math.cos(math.radians(d)), 9.6 + 4.0 * math.sin(math.radians(d))) for d in range(d0, d1 + 1, 20)]
    p.append(part(run([(17.5, 3.5), (22.0, 4.6)] + turn(-140, -80), 4.6), 5.2, 7.0))
    p.append(part(run(turn(-80, 60), 4.6), 6.1, 7.9))
    p.append(part(run(turn(60, 140) + [(22.0, 13.0), (17.0, 11.0)], 4.6), 7.0, 8.8))
    # The posts under the ramp.
    p.append(part(s.circle(28.9, 9.6, 1.0, 12), 0, 6.1))
    p.append(part(s.circle(41.5, 6.5, 0.6, 12), 0, 2.1))
    mark = ['###########',
            '###########',
            '.#########.',
            '..#.#.#.#..',
            '..#######..',
            '....###....',
            '.....#.....',
            '.....#.....',
            '...#####...']
    # From the forecourt, the ramp at the left and the bay behind, as in the photograph.
    return {'o': [s.circle(0, 0, 24.9, 48)], 'p': p, 'v': 185, 'g': mark}
