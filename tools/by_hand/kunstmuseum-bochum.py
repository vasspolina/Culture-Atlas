"""Kunstmuseum Bochum, Kortumstrasse 147, Bochum: the dark, windowless gallery block of the museum with its rows of roof lights, a lower
block and a long porch on posts in front of it towards the street (Joergen Bo and Vilhelm Wohlert, opened 1983), and, joined to it by a
bent wing, the sandstone Villa Marckhoff-Rosenstein of 1900 the museum began in (kunstmuseumbochum.de, structurae.net).

Measured: plans from North Rhine-Westphalia's open building model (LoD2), roof heights from the state's 0.5 m surface model (gallery
block 11.9 m, lower block 7.6 m, porch 3.4 m, villa eaves 14.7 m and ridge 20 m), rows of roof lights from the state aerial.
Seen: the entrance and porch, the street side, the villa's garden front and end, oblique aerials from the south-east and north-east.
Estimated: height and shape of each roof light, the glass storeys set back behind the porch, the rise of the villa's small gables.
Level 0 is 91.3 m above sea, the forecourt; the ground drops about 1.5 m to the north and rises 1 m to the villa, here it is level.
Sculptures, steps and planting on the forecourt are left out.

`along` runs north (bearing 358), `out` runs east to the street. The villa has its own axes, `d` towards the street and `n` north.
"""


def draw(h):
    s = h.site(358, 51.4872, 7.22105)
    b, r, part = s.box, s.ring, h.part

    def gable(ring, base, top, rise, d):
        q = part(ring, base, top, rise, 'gabled')
        q[5] = d
        return q

    hall = [(-4, -19.1), (-3.6, -.3), (10.2, -.5), (10.1, -5.5), (48.9, -6.2), (49, -1.5), (73, -1.9), (73, 8.2), (63.6, 8.4),
            (63.6, 13.2), (43.9, 13.6), (43.7, 4.1), (20.2, 4.5), (20.3, 9.5), (-9.1, 10), (-9.5, -11.5), (-28.6, -18.9), (-25.7, -27)]
    p = [part(r(hall), 0, 11.9)]
    # roof lights, each a small ridge across the roof
    rows = [(-6.9 + 2.7 * i, 5.4, 8.4) for i in range(9)] + [(17.4, .6, 8.4)]
    rows += [(20.5 + 2.7 * i, -5.0, 3.2) for i in range(10)]
    rows += [(46.6, 4, 12.2), (49.3, -.7, 1.9), (49.3, 9.6, 12.2), (52, -.7, 1.9), (52, 9.6, 12.2)]
    rows += [(54.9 + 2.75 * i, -.8, 12.2 if i < 3 else 7.4) for i in range(6)]
    p += [gable(b(a, a + 2.45, o0, o1), 11.9, 13.0, 1.1, 358) for a, o0, o1 in rows]
    # the lower block: a window band under a deep parapet, open at its south end
    p += [part(b(19.5, 44, 4.4, 18), 0, 6.1), part(b(15, 44.6, 4.4, 19), 6.1, 7.6), part(b(15, 15.6, 9.6, 10.4), 3.4, 6.1),
          part(b(15, 15.6, 18.2, 19), 3.4, 6.1)]
    # the glass box by the entrance, and the porch
    p += [part(b(.9, 14.6, 9.6, 14.2), 0, 2.2), part(b(.4, 15, 9.6, 14.6), 2.2, 3.4),
          part(b(21, 48.6, 13.6, 20.5), 0, 2.2), part(b(10.4, 49, 14.6, 23.3), 2.2, 3.4)]
    p += [part(b(a - .3, a + .3, 22.5, 23.1), 0, 2.2) for a in (10.9, 15.6, 20.3, 25, 29.7, 34.4, 39.1, 43.8, 48.5)]
    p.append(part(b(10.6, 11.2, 17.6, 18.2), 0, 2.2))

    # the villa
    def v(d0, d1, n0, n1):
        return r([(-.334 * d + .943 * n, .943 * d + .334 * n) for d, n in ((d0, n0), (d1, n0), (d1, n1), (d0, n1))])
    p.append(part(v(-28.5, 2.2, -50.7, -32.5), 0, 20.0, 5.3, 'hipped'))
    p += [gable(v(-4.2, 2.4, -51.3, -46), 0, 16.4, 1.7, 107.5), gable(v(-28.7, -22.7, -51.3, -46), 0, 16.4, 1.7, 107.5),
          gable(v(1.5, 4.8, -44.8, -39.5), 0, 16.0, 1.3, 17.5), gable(v(-31, -28, -44.8, -39.4), 0, 16.0, 1.3, 17.5)]
    mark = ['...........',
            '...........',
            '.#.........',
            '###........',
            '###.#.#.#.#',
            '###########',
            '#.#########',
            '###.....###',
            '#.#########',
            '###.#.#.#.#',
            '###########']
    o = [r(hall), b(.4, 49, 9.6, 23.3), v(-28.5, 2.2, -51.2, -32.5)]
    # From the crossing to the south-east: villa on the left, the porch and the gallery block behind it.
    return {'o': o, 'p': p, 'v': 300, 'g': mark}
