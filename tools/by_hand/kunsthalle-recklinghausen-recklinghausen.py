"""Kunsthalle Recklinghausen, Große-Perdekamp-Straße 25-27, Recklinghausen (a Second World War high bunker built
beside the main station to shelter rail travellers, converted and opened as the Kunsthalle in 1950; a four-storey
entrance wing with green metal cladding and a glass stair tower stands against its north side).

The bunker is a plain flat-roofed concrete block of board-marked concrete with a thin projecting roof edge. Its street
front faces east-south-east onto Große-Perdekamp-Straße, across from the station: one tall window grid of seven
mullions in the upper half, four square windows and an arched door at ground level. The entrance wing (No. 27) has a
glazed ground floor, three storeys of cladding with long window bands, and a narrow glass stair tower at its north end
against the brick house at Wickingstraße 1.

Sources: OpenStreetMap ways 266089234 (the bunker, tagged "Kunsthalle Recklinghausen", building=bunker, 20.3 by
19.2 m) and 266089224 (the entrance wing, No. 27); both outlines are used as mapped. Photographs seen: Wikimedia
Commons "Kunsthalle Recklinghausen (2021)", "Re Kunsthalle" (the street front with the entrance wing),
"Recklinghausen Kunsthalle Recklinghausen" (the bunker front head-on) and "Kunsthalle RE". No published heights were
found. Estimated: the bunker at 15 m, scaled from the head-on photograph (the 20.3 m front against its height, checked
by the 2.5 m door); the wing at 15.5 m (four storeys, its roof level with the bunker's in the street photograph); the
stair tower at 17 m. The back of the wing (the jog toward Wickingstraße) is not seen in any photograph and is drawn at
the wing's height.

Frame: h.site(16.8) at the pin, which lies at the middle of the bunker: `along` runs north-north-east with the street
front, `out` runs east-south-east toward the street, in metres.
"""


def draw(h):
    s = h.site(16.8)
    P = h.part
    bunker = s.box(-10.5, 9.8, -9.6, 9.6)
    wing = s.ring([(9.8, -9.6), (15.8, -9.4), (15.8, -3.6), (22.3, -3.6), (22.3, 8.6), (9.8, 8.7)])
    parts = [
        P(bunker, 0, 14.6),
        P(s.box(-10.8, 9.8, -9.9, 9.9), 14.6, 15.0),       # thin projecting roof edge
        P(wing, 0, 15.5),
        P(s.box(20.0, 22.3, 3.6, 8.6), 0, 17.0),           # glass stair tower at the north end
    ]
    outline = [s.ring([(-10.5, -9.6), (9.8, -9.6), (15.8, -9.4), (15.8, -3.6), (22.3, -3.6), (22.3, 8.6),
                       (9.8, 9.6), (-10.5, 9.6)])]
    mark = [
        '###########',
        '###########',
        '##.#.#.#.##',
        '##.#.#.#.##',
        '##.#.#.#.##',
        '##.#.#.#.##',
        '##.#.#.#.##',
        '###########',
        '###########',
        '#.##.#.##.#',
        '#.##.#.##.#',
    ]
    return {'o': outline, 'p': parts, 'v': 287, 'g': mark}
