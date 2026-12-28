"""CGAC, Centro Galego de Arte Contemporanea, Rua Valle Inclan 2, Santiago de Compostela, by Alvaro Siza (1988-1993):
two long granite bodies that meet at a sharp angle at the south end. The one along the street ends in a great box of
stone held clear of the entrance platform, with a long wedge cut out under it for the ramp; the other, beside the
convent, holds the galleries under three glass roof lights. Between them a triangular light well rises through a roof
terrace whose walls stand as high as everything else.

Sources: the plans of four floors, three sections and photographs in Revista Arquitectura 298 (COAM, 1994);
photographs by Fernando Guerra (ArchDaily 875977) and of Santiago's tourist office; the Spanish Catastro's building
parts (parcel 7881923), which lie on the IGN's aerial photograph (PNOA) to about a metre; the IGN's 5 m surface model.
Measured: the plan; the common top of the walls, 13.5 m over the ground taken here (270 m above the sea; the model
gives 283.5); from the sections, 11.5 m from platform to wall top, the gallery roof 1.1 m below it, the roof lights
just above it. Published: terrace walls 3.2 m high. Estimated: the underside of the box (its south wall 0.9 m above
the platform, the long street opening 6.3 m up) and the entrance porch. The street really climbs about 2 m from south
to north and the convent side is higher still; the ground here is level.

Frame: h.site(345) at the pin: `along` runs north-north-west with the gallery wing, `out` runs towards the convent,
in metres.
"""
import math

TOP, DECK = 13.5, 10.3


def draw(h):
    s = h.site(345)
    P = h.part
    r = s.ring

    def wall(pts, lo, hi, t=0.5):
        """A thin wall along a line, its thickness to the right of the way it runs."""
        q = []
        for (a0, o0), (a1, o1) in zip(pts, pts[1:]):
            L = math.hypot(a1 - a0, o1 - o0)
            n = (-(o1 - o0) / L * t, (a1 - a0) / L * t)
            q.append(P(r([(a0, o0), (a1, o1), (a1 + n[0], o1 + n[1]), (a0 + n[0], o0 + n[1])]), lo, hi))
        return q

    porch = P(r([(18.0, 0.2), (21.3, -1.2), (21.3, 4.6), (18.4, 3.7)]), 2, 6, 1.6, 'skillion')
    porch[5] = 165
    p = [
        P(r([(4.7, -7.4), (12.6, 10.6), (21.3, 10.6), (21.3, -11.1)]), 0, 2),                   # the platform
        P(r([(4.7, -7.4), (21.3, -11.1), (51.5, -22.7), (50.6, -25.0)]), 0, 2),                 # the ramp's foot
        # the box over the entrance and the strip over the ramp
        P(r([(4.9, -7.4), (21.3, -13.7), (21.3, -1.3), (11.2, 2.6)]), 5.8, DECK),
        P(r([(21.3, -13.7), (50.6, -25.0), (51.5, -22.7), (21.3, -11.1)]), 6.3, DECK),
        P(s.circle(10.5, 1.4, 0.35, 10), 2, 2.9),
        porch,
        # the body under the terrace
        P(r([(21.3, -11.1), (51.5, -22.7), (50.6, -25.0), (60.6, -28.8), (64.4, -19.1), (64.3, -17.5), (82.7, -24.7),
             (82.7, -18.5), (85.7, -18.5), (85.7, -5.1), (90.4, -5.1), (90.4, -1.9), (27.2, -1.9), (27.2, 10.6), (21.3, 10.6)]), 0, DECK),
        # what rises to the common height: light well, library, lecture hall, north stair
        P(r([(57.1, -5.4), (31.9, -5.4), (53.8, -13.8)]), DECK, TOP),
        P(r([(61.2, -5.1), (61.1, -10.0), (59.5, -10.0), (59.5, -17.2), (61.5, -17.2), (61.6, -14.8), (85.7, -14.8), (85.7, -5.1)]), DECK, 13.3),
        P(r([(64.2, -28.9), (82.7, -28.9), (82.7, -24.7), (64.3, -17.5)]), 0, 13.2),
        P(s.box(90.4, 100.1, -5.1, 0.9), 0, TOP),
        # the gallery wing, its roof and lights
        P(s.box(27.2, 90.4, -1.9, 10.6), 0, 12.4),
        P(s.box(29.8, 45.0, 1.5, 7.5), 12.4, 14.1, 1.0, 'gabled'),
        P(s.box(50.9, 57.1, 1.5, 7.5), 12.4, 14.1, 1.0, 'gabled'),
        P(s.box(62.7, 78.0, 1.5, 7.5), 12.4, 14.1, 1.0, 'gabled'),
        # the low rooms on the garden side
        P(r([(59.3, 10.6), (90.4, 10.6), (90.4, 0.9), (100.1, 0.9), (100.2, 19.3), (59.3, 14.8)]), 0, 5.3),
    ]
    # street wall; south end; its return to the platform; the gallery wing's walls; the terrace's north walls
    p += wall([(4.9, -7.4), (50.6, -25.0)], 6.3, TOP)
    p += wall([(50.6, -25.0), (60.6, -28.8), (64.4, -19.1)], DECK, TOP)
    p += wall([(11.2, 2.6), (4.9, -7.4)], 2.9, TOP)
    p += wall([(21.3, -1.3), (11.2, 2.6)], 5.8, TOP)
    p += wall([(21.3, 10.6), (21.3, -1.3)], DECK, TOP)
    p += wall([(90.4, 10.6), (21.3, 10.6)], DECK, TOP)
    p += wall([(90.4, 0.9), (90.4, 10.6)], 12.4, TOP)
    p += wall([(27.2, -1.9), (90.4, -1.9)], DECK, TOP)
    p += wall([(82.7, -24.7), (82.7, -18.5), (85.7, -18.5), (85.7, -14.8)], DECK, TOP)
    return {
        'o': [r([(4.7, -7.4), (50.6, -25.0), (60.6, -28.8), (64.3, -19.5), (64.2, -28.9), (82.7, -28.9), (82.7, -18.5),
                 (85.7, -18.5), (85.7, -5.1), (100.1, -5.1), (100.2, 19.3), (59.3, 14.8), (59.3, 10.6), (12.6, 10.6)])],
        'p': p,
        'v': 5,   # from the foot of the street: the street wall with its long opening, and the box over the entrance
        'g': [
            '......#....',
            '....#####..',
            '..###...###',
            '###.....#.#',
            '#.......#.#',
            '#....##.#.#',
            '#..####.#.#',
            '####..###.#',
            '##......#.#',
            '###########',
        ],
    }
