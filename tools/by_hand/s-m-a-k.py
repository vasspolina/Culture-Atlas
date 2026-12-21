"""S.M.A.K. (Stedelijk Museum voor Actuele Kunst), Jan Hoetplein 1, Citadelpark, Ghent. The building is the former
casino, the restaurant pavilion at the east end of the Floraliënhal, built for the 1913 World's Fair and rebuilt in
1949. It was turned into a museum by the city architect Koen Van Nieuwenhuyse and opened as S.M.A.K. in 1999. The
front is brick in three storeys, with a taller middle block under the letters S.M.A.K. that has stone piers framing
a two-storey glass wall. Glass rooms sit on the roofs of both wings. Jan Fabre's bronze "De man die de wolken meet"
(1998) stands on the north corner of the middle block. The front faces east onto the Jan Hoetplein, across from the
Museum voor Schone Kunsten.

Sources: OpenStreetMap way 227926229 (S.M.A.K., Q1540707) for the plan. It maps no heights. Photographs on Wikimedia
Commons (Smakedificio.jpg, Gent Jan Hoetplein 1 SMAK - 201666 - onroerenderfgoed.jpg) show the front, and Esri World
Imagery the roofs. The Ons Erfdeel article of 1999 and the Vlaams Bouwmeester brief for the extension give the
history.

Published: the plan, taken from the mapped outline (about 50 by 22 m, with the middle block 2.3 m in front of the
wings). Estimated by scaling the frontal photograph against the 50 m front: the wings to 12.5 m, the middle block
to 18.3 m, the wings' glass rooms to 14.6 m, and the middle block's depth (10 m, where the high dark roof shows on
the aerial view). The skylit galleries behind, to the west, are mapped as part of the Floraliënhal and are left out.
The extension by David Kohn Architects and noAarchitecten (won in 2021) is not drawn, because it is not built yet.

`along` runs south (bearing 172) down the front on the Jan Hoetplein, from the front's north corner; `out` runs west
into the building, towards the Floraliënhal. The pin stands on the building, behind the middle block.
"""

WING, MID, GLASS = 12.5, 18.3, 14.6


def draw(h):
    s = h.site(172, 51.0384846, 3.7228763)
    part = h.part
    p = []
    # The two brick wings of three storeys.
    p.append(part(s.box(0, 12.0, -0.1, 22.4), 0, WING))
    p.append(part(s.ring([(37.8, -0.2), (50.1, -0.2), (49.8, 3.1), (50.0, 21.9), (37.8, 22.2)]), 0, WING))
    # The middle block, 2.3 m in front of the wings, with the tall glass wall and the letters.
    p.append(part(s.box(12.0, 38.0, -2.4, 10.0), 0, MID))
    # The lower roof behind it, with its strip of skylight.
    p.append(part(s.box(12.0, 38.0, 10.0, 22.3), 0, WING))
    p.append(part(s.box(14.0, 36.0, 10.5, 13.5), WING, 13.6))
    # The glass rooms on the wings' roofs, a little back from the front.
    p.append(part(s.box(0.6, 11.4, 1.5, 21.0), WING, GLASS))
    p.append(part(s.box(38.6, 49.4, 1.5, 21.0), WING, GLASS))
    # Jan Fabre's figure on the north corner of the middle block.
    p.append(part(s.circle(13.0, -1.6, 0.5, 8), MID, MID + 2.8))
    outline = s.ring([(0.2, 22.5), (0, 0), (12.0, -0.1), (12.0, -2.3), (38.0, -2.5), (37.8, -0.2), (50.1, -0.2),
                      (49.8, 3.1), (50.0, 21.9)])
    mark = [
        '...........',
        '...#####...',
        '...#####...',
        '.#########.',
        '.###...###.',
        '.#.#.#.#.#.',
        '.###.#.###.',
        '.#.#.#.#.#.',
        '.###.#.###.',
        '.#.#.#.#.#.',
        '###########',
    ]
    return {'o': [outline], 'p': p, 'v': 262, 'g': mark}
