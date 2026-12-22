"""Museum Dhondt-Dhaenens, Museumlaan 14, Deurle (Sint-Martens-Latem).

Erik Van Biervliet designed it; the foundation stone was laid on 19 September 1967 and the museum opened on
30 November 1968 (museumdd.be, history). It is a one-storey modernist pavilion in white-painted brick with flat roofs:
a long rectangle of about 50 by 25 m with a glazed patio in its north-west half, entered on the north-east front through
a recessed, lower glass hall between two wings. The south-east wing has tall slit windows between brick piers; the
north-west block shows a row of shallow piers. A lower annex (offices and depot, with a wooden volume) stands out on the
south-west side at the north-west end. SVR-Architects renewed the roofs, floors and front in 2024 (svr-architects.eu:
1,350 m2 in all, 900 m2 of galleries).

Sources: the OpenStreetMap multipolygon 14007972 (outer way 700727883, patio 1049432274), traced from the Flemish GRB
survey, used for the footprint and every wall line; Esri World Imagery (the patio, the three roof levels, the lower
middle strip with plant on it, the annex); photographs of the north-east front from museumdd.be (1968, in snow) and
svr-architects.eu (2024: the whole front, the entrance, the patio from inside). Published: architect, dates, floor areas,
the footprint. Estimated from the photographs (no heights are published): north-west block 7 m, south-east wing 6.2 m,
entrance hall and middle strip 4.5 m, annex 4 m.

Frame: origin at the mapped north corner; `along` runs south-east (bearing 136.7) with the north-east entrance front,
`out` runs south-west into the depth of the building (the front is out 0, the back out 25.5).
"""


def draw(h):
    s = h.site(136.7, 51.0104095, 3.5982146)
    P = h.part
    o = s.ring([(0, 0), (5, 0), (10.3, -0.3), (20.4, -0.5), (25.6, 0.2), (25.6, 2.2), (37.7, 2.1), (37.7, 0.2),
                (50.5, 0.1), (50.8, 25.5), (37.6, 24.4), (25.9, 24.5), (25.9, 25.5), (17.8, 25.6), (17.8, 35.7),
                (5.0, 35.8), (4.9, 27.9), (6.0, 27.9), (6.0, 24.8), (0.3, 25.2)])
    parts = [
        # the north-west block round the glazed patio (along 9.4-16.4, out 9.1-15.9)
        P(s.box(0, 25.6, 0, 9.1), 0, 7.0),
        P(s.box(0, 25.6, 15.9, 25.3), 0, 7.0),
        P(s.box(0, 9.4, 9.1, 15.9), 0, 7.0),
        P(s.box(16.4, 25.6, 9.1, 15.9), 0, 7.0),
        # the entrance hall: recessed glass front under a lower roof, running through the whole depth
        P(s.box(25.6, 37.7, 2.1, 24.5), 0, 4.5),
        # the white frame of the entrance doors, standing out from the glass
        P(s.box(29.0, 34.3, 0.3, 2.1), 0, 3.4),
        # the south-east wing with the slit windows; its end pier at the entrance stands a little higher
        P(s.box(37.7, 50.6, 0.1, 25.5), 0, 6.2),
        P(s.box(37.7, 39.0, 0.1, 3.0), 0, 6.6),
        # the annex on the south-west side
        P(s.box(5.0, 17.8, 25.3, 35.7), 0, 4.0),
        # plant on the roof of the middle strip, roof lights on the south-east wing
        P(s.box(28, 31, 8, 11), 4.5, 6.0),
        P(s.box(32, 35, 14, 17), 4.5, 5.8),
        P(s.box(27.5, 30, 18, 21), 4.5, 5.6),
        P(s.box(42, 46, 14, 18), 6.2, 6.8),
    ]
    # shallow brick piers along the north-west block's front
    for a in (5.0, 10.3, 15.3, 20.4):
        parts.append(P(s.box(a - 0.35, a + 0.35, -0.5, 0), 0, 7.0))
    g = ['...........',
         '...........',
         '...........',
         '.......####',
         '#####..####',
         '#.#.#..####',
         '#.#.#..####',
         '#.#.####.##',
         '#.#.#.#..##',
         '#.#.#.#..##',
         '###########']
    return {'o': [o], 'p': parts, 'v': 225, 'g': g}
