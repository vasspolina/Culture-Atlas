"""Ayala Museum, Makati Avenue at De la Rosa Street, Makati (Leandro V. Locsin Partners, design led by Leandro Y. Locsin
Jr.; opened 2004, on the site of the 1974 museum).

Published: six storeys; granite, steel and glass (Wikipedia). OpenStreetMap does not map the museum on its own: its
outline is folded into the north tip of the Greenbelt 4 mall (one 15 m block), so the footprint here is traced from
Esri World Imagery (zoom 19), taking the lit north and east walls as the foot of the building, then moved about 4.5 m
south-southwest so that it sits against OpenStreetMap's De la Rosa Street and the mall's mapped edge as the map draws
them. The plan is a four-sided block whose north wall runs with De la Rosa (about 40 m) and whose east wall faces
Makati Avenue (about 34 m), meeting at an acute corner, with the west side cut back where the mall begins.
The massing is from the photograph taken across Makati Avenue (Wikimedia Commons, "Ayala Museum 2022.jpg"): a stone box
whose northern band, along De la Rosa, stands a little higher than the rest; a plant box on the roof behind the corner;
the southern part of the Makati Avenue front glazed for its lower three floors under the stone; a thin canopy over the
entrance. Heights are estimates scaled from people in that photograph: the northern band about 21.5 m, the rest 20 m,
the roof box about 24 m, the canopy at about 4 m. The tall glass block that shows to the left in the photograph is
another building and is left out.
Coordinates are metres east (e) and north (n) of the record's pin; `along`/`out` of the frame are north/east.
"""


def draw(h):
    s = h.site(0)
    de, dn = -2.0, -4.0                       # from the aerial's frame to the street map's

    def ring(pts):
        return s.ring([(n + dn, e + de) for e, n in pts])

    part = h.part
    # The axes of the block: u runs along the De la Rosa wall to the east, d runs from it into the block.
    u, d = (0.871, -0.491), (-0.491, -0.871)

    def box(c, a0, a1, b0, b1):
        return ring([(c[0] + a * u[0] + b * d[0], c[1] + a * u[1] + b * d[1]) for a, b in ((a0, b0), (a1, b0), (a1, b1), (a0, b1))])

    A, B, C = (19.5, 4.6), (-15.0, 24.0), (-27.0, 0.5)          # the Makati Avenue corner, the De la Rosa end, the west corner
    D, E, F, G = (-6.0, -12.0), (4.0, -21.0), (8.0, -29.5), (18.3, -29.3)   # the cut-back south side to Makati Avenue
    foot = [A, B, C, D, E, F, G]
    p = []
    # The whole block to 20 m.
    p.append(part(ring(foot), 0, 20.0))
    # The northern band along De la Rosa, about 9 m deep, standing higher.
    A2, B2 = (19.1, -5.7), (-19.4, 15.3)
    p.append(part(ring([A, B, B2, A2]), 0, 21.5))
    # The plant box on the roof behind the corner.
    p.append(part(box((5.0, -3.0), -6.0, 6.0, -4.0, 4.0), 20.0, 24.0))
    # The canopy over the entrance on Makati Avenue, from the corner south past the doors.
    p.append(part(ring([(19.5, 4.6), (22.5, 4.4), (21.8, -14.0), (18.8, -14.0)]), 3.8, 4.3))
    # Its mark: the higher corner band and roof box over the long stone box glazed below.
    mark = ['......###..',
            '.....######',
            '###########',
            '###########',
            '#.#.#.#.###',
            '#.#.#.#.###',
            '#.#.#.#.###',
            '###########',
            '#.#.#.##..#']
    # Seen across Makati Avenue, as in the photograph: the camera looks west at the front.
    return {'o': [ring(foot)], 'p': p, 'v': 262, 'g': mark}
