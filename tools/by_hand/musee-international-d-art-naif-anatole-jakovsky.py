"""Musee international d'Art naif Anatole Jakovsky, chateau Sainte-Helene, 23 avenue de Fabron, Nice: a villa in a park, once the home of
the perfumer Francois Coty, opened as a museum in 1982.

A long two-storey house behind a parapet that hides a low tiled roof. The entrance front, to the north, has a columned porch with a
terrace on top and a bowed bay beside it; on the south an arcade runs between two end blocks and carries a terrace.

Sources: photographs of both long sides (Cote d'Azur tourism, the city of Nice), the outline in OpenStreetMap, IGN's aerial photograph and
LiDAR HD. Measured, to about half a metre and above the lawn at the porch: the plan, parapet 10.6 m, roof ridge 12.4 m, porch, arcade
and east terrace 5.1 m. The ground falls about 2 m at the west and east ends. Estimated: the places of the columns and arcade piers and the
curve of the bay. Left out: the balusters, the garden terrace and the figures on the lawn.

Frame: h.site(57.5, 43.68611111, 7.23277778): `along` runs east-north-east, `out` south-south-east, in metres; the entrance front is at
out = -14.
"""
import math


def draw(h):
    s = h.site(57.5, 43.68611111, 7.23277778)
    P, b, r = h.part, s.box, s.ring
    bow = [(10.9 + 2.7 * math.cos(t), -14.0 + 1.6 * math.sin(t)) for t in [math.pi + math.pi * k / 10 for k in range(11)]]
    p = [
        # the house, its end blocks and the roof behind the parapet
        P(b(-7.6, 25.3, -12.7, -0.2), 0, 10.6),
        P(b(25.3, 27.6, -12.4, -6.3), 0, 10.6),
        P(b(-7.6, -2.5, -13.5, -12.7), 0, 10.6),
        P(b(-7.6, -0.4, -0.2, 2.4), 0, 10.6),
        P(b(13.2, 19.7, -0.2, 2.8), 0, 10.6),
        P(b(-6.6, 25.4, -11.8, -1.0), 10.0, 12.4, 2.3, 'hipped'),
        # entrance front: the middle stands forward, with the bowed bay
        P(b(8.2, 20.0, -14.0, -12.7), 0, 11.0),
        P(r(bow), 0, 11.0),
        # porch
        P(b(13.7, 20.0, -20.6, -14.0), 4.2, 5.1),
        P(b(13.7, 14.7, -20.6, -19.8), 0, 4.2), P(b(19.0, 20.0, -20.6, -19.8), 0, 4.2),
        P(b(13.7, 14.2, -15.2, -14.0), 0, 4.2), P(b(19.5, 20.0, -15.2, -14.0), 0, 4.2),
        P(s.circle(15.5, -20.2, .28, 12), 0, 4.2), P(s.circle(18.2, -20.2, .28, 12), 0, 4.2),
        # arcade on the south, and the low terrace at the east end
        P(b(-0.4, 13.2, -0.2, 2.3), 4.3, 5.1),
        P(b(25.3, 27.9, -6.3, 0.1), 0, 5.1),
    ]
    p += [P(b(a - .35, a + .35, 1.6, 2.3), 0, 4.3) for a in (2.3, 5.0, 7.8, 10.5)]
    o = [(-7.6, -13.5), (-2.5, -13.5), (-2.5, -12.7), (8.2, -12.7), (8.2, -14.0), (13.7, -14.0), (13.7, -20.6), (20.0, -20.6), (20.0, -12.7),
         (27.6, -12.4), (27.9, 0.1), (19.7, 0.1), (19.7, 2.8), (13.2, 2.8), (13.2, 2.3), (-0.4, 2.4), (-7.6, 2.4)]
    return {
        'o': [r(o)],
        'p': p,
        'v': 155,
        # the entrance front: parapet, porch on the left with its terrace, bowed bay with tall windows
        'g': [
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#####.#.#.#',
            '###########',
            '#.#.#######',
            '#.#.#.#.#.#',
            '#.#.#######',
        ],
    }
