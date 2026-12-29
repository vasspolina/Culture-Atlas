"""Kunsthalle Darmstadt, Steubenplatz 1, Darmstadt: a low glass-fronted hall of 1957 by Theo Pabst on a forecourt, an extension on its
north side of 1987 by Hans-Henning Heinz and Edgar Eilingsfeld, and in front of it the white arcade of the Rheintor, all that is left
of the 1889 building that stood here before the war (kunsthalle-darmstadt.de, bauhauskooperation.de).

Measured: plan and flat roofs, Hesse's open LoD2 building model as served by basemap.de: hall 33.4 by 20.8 m, 6.1 m high; extension 4.8 m,
with the round court between the two; entrance box. The arcade is not in that model: its plan (11 m front, 6 m side) is from dated aerials,
its height, about 8.5 m, from its shadow on 20 March 2025 and from a street photograph.
Seen: the front, the entrance and the arcade (the museum's site, Darmstadt's tourist board, street photographs of 2025), roofs from above.
Estimated: height of the roof light, the sun canopy, the sloping glass edge of the extension, the openings of the arcade.
The tree benches on the forecourt are left out.

`along` runs east with the front on the forecourt (bearing 77.7), `out` runs south towards the Rheinstrasse.
"""
import math


def draw(h):
    s = h.site(77.7, 49.871947, 8.641949)
    r, b, part = s.ring, s.box, h.part
    p = [part(b(-21.0, 12.4, -16.6, 4.2), 0, 5.5),                 # the hall
         part(b(-21.2, 12.6, -16.8, 4.4), 5.5, 6.1),               # its roof slab
         part(b(-20.8, 12.2, 4.4, 5.6), 4.7, 5.0),                 # sun canopy along the glass front
         part(b(8.5, 10.5, 4.2, 6.0), 0, 2.8),                     # entrance box
         part(b(-11.8, 6.5, -8.6, -1.6), 6.1, 7.4, 1.3, 'gabled')]     # roof light
    # the extension, round its small court
    court = [(-4.6 + 7.4 * math.cos(t), -14.4 - 5.7 * math.sin(t)) for t in [math.radians(18 + 144 * i / 14) for i in range(15)]]
    ring = [(6.8, -16.6), (6.8, -27.6), (-15.4, -27.6), (-15.4, -16.6), (-11.6, -16.6)] + court[::-1] + [(2.4, -16.6)]
    inner = [(5.5, -16.6), (5.5, -26.2), (-14.1, -26.2), (-14.1, -16.6), (-11.6, -16.6)] + court[::-1] + [(2.4, -16.6)]
    p += [part(r(ring), 0, 3.8), part(r(inner), 3.8, 4.8)]
    for q, d in (([(-15.4, -27.6), (6.8, -27.6), (5.5, -26.2), (-14.1, -26.2)], 347.7),
                 ([(-15.4, -27.6), (-14.1, -26.2), (-14.1, -16.6), (-15.4, -16.6)], 257.7),
                 ([(6.8, -27.6), (6.8, -16.6), (5.5, -16.6), (5.5, -26.2)], 77.7)):
        g = part(r(q), 3.8, 4.8, 1.0, 'skillion')
        g[5] = d
        p.append(g)
    # the arcade: three round arches to the street, one in the side wall
    O0, O1, S, H = 21.6, 22.5, 4.7, 8.5

    def wall(lo, hi, openings, box):
        """A wall from lo to hi with round-headed openings, the heads in three steps."""
        out = []
        for z0, z1, w in ((0, S, 1.0), (S, 5.3, .87), (5.3, 5.7, .6), (5.7, H, 0)):
            edges = [lo]
            for a, c in openings if w else []:
                m, half = (a + c) / 2, (c - a) / 2 * w
                edges += [m - half, m + half]
            edges.append(hi)
            out += [part(box(edges[i], edges[i + 1]), z0, z1) for i in range(0, len(edges), 2)]
        return out
    p += wall(4.5, 15.7, [(6.4, 8.7), (9.1, 11.4), (11.8, 14.1)], lambda a, c: b(a, c, O0, O1))
    p.append(part(b(4.5, 5.4, 20.4, O0), 0, H))
    p += wall(16.0, O0, [(17.9, 20.2)], lambda a, c: b(14.8, 15.7, a, c))
    mark = ['...........',
            '.....######',
            '.....######',
            '.....#.#.##',
            '#######.#.#',
            '#.#.##.#.##',
            '#.#.##.#.##',
            '#.#.##.#.##',
            '...........']
    o = r([(-21, 4.2), (-21, -16.6), (-15.4, -16.6), (-15.4, -27.6), (6.8, -27.6), (6.8, -16.6), (12.4, -16.6), (12.4, 4.2),
           (10.5, 4.2), (10.5, 6), (8.5, 6), (8.5, 4.2)])
    # From the Rheinstrasse: the arcade on the right, the glass front behind the forecourt.
    return {'o': [o], 'p': p, 'v': 25, 'g': mark}
