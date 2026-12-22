"""Museo Popol Vuh, Universidad Francisco Marroquín campus, 6a calle final, zona 10, Guatemala City.

The museum moved to the UFM campus in 1997 (museum history page), into the university's cultural complex that also
holds the Auditorio Juan Bautista Gutiérrez and, in its own building on the south-west side, the Museo Ixchel del Traje
Indígena. OpenStreetMap maps the complex without Ixchel as one building (way 1267186073, 'building=university'); the
museum node and the auditorium node both fall inside it, and the Commons photographs geotagged as taken in the museum
(Museo Popol Vuh 2 to 7, Museo Popul Vuh 057 to 184, all interiors) sit at its middle, by the glazed links. No source
names the floor or wing the galleries take, so the whole building is drawn. Ixchel is NOT drawn here: its own way
(379997913) shares this building's south-west edge from (0, 0) to (-30, 0), so a drawing of it meets this one there.

Sources: the OSM outline (kept as it is, 20 corners, all square to this frame) and Esri World Imagery at zoom 19,
which shows: a brick-roofed block round a square glass skylight next to Ixchel; narrow glazed strips either side of
it; a lower grey-roofed front block on the south-west; behind it, past a band of clerestory glazing, the large ribbed
grey roof of the auditorium hall; a lower strip on its east end. No architect, date or height is published that I
found; every height is an estimate from the imagery (shadows are short) and the two-storey look of the brick wing.

Frame: h.site(127, ...) at the corner shared with Ixchel. `along` runs east-south-east with the long south-west front;
`out` is square to it, positive toward the south-west (Ixchel's side), so the building lies at negative out.
"""


def draw(h):
    s = h.site(127, 14.607869, -90.5056569)
    P = h.part

    outline = s.ring([(-30.2, -0.3), (-30.1, -4.2), (-35.0, -4.2), (-34.8, -22.9), (-28.9, -22.9), (-28.9, -29.3),
                      (-6.7, -29.0), (-6.5, -47.1), (8.0, -47.0), (8.1, -58.3), (52.1, -57.9), (52.1, -55.2),
                      (57.9, -55.2), (57.7, -33.0), (52.8, -33.0), (52.5, -10.4), (5.1, -10.8), (5.1, -3.0),
                      (0.0, -3.1), (0.0, 0.0)])

    p = [
        # west glazed strip beside the brick block
        P(s.box(-35.0, -28.9, -22.9, -4.2), 0, 7.5),
        # brick block round the skylit atrium (the ring of brick roof, then the glass roof)
        P(s.ring([(-30.2, -0.3), (0.0, 0.0), (0.0, -3.1), (-6.6, -3.1), (-6.6, -29.0), (-28.9, -29.3),
                  (-28.9, -4.2), (-30.1, -4.2)]), 0, 9.5),
        P(s.box(-24.5, -8.5, -25.5, -8.0), 0, 9.0),
        P(s.box(-24.5, -8.5, -25.5, -8.0), 9.0, 11.0, 2.0, 'pyramidal'),
        # brick strip running back to the north-east, and the glazed link beside it
        P(s.box(-6.6, -0.5, -47.1, -3.1), 0, 9.5),
        P(s.box(-0.5, 5.1, -47.0, -3.1), 0, 7.5),
        P(s.box(5.1, 8.1, -47.0, -10.8), 0, 7.5),
        # lower front block on the south-west
        P(s.box(5.1, 52.5, -26.0, -10.6), 0, 8.0),
        # clerestory band between front block and hall
        P(s.box(8.1, 52.6, -31.0, -26.0), 0, 10.5),
        # auditorium hall under the large ribbed roof
        P(s.box(8.1, 52.6, -58.1, -31.0), 0, 13.0),
        P(s.box(8.1, 52.6, -58.1, -31.0), 13.0, 14.5, 1.5, 'hipped'),
        # lower strip on the east end of the hall
        P(s.ring([(52.6, -33.0), (57.7, -33.0), (57.9, -55.2), (52.1, -55.2), (52.1, -57.9), (52.6, -57.9)]), 0, 9.0),
    ]

    g = [
        '...........',
        '...........',
        '.....######',
        '.....######',
        '.#...######',
        '####.######',
        '###########',
        '###########',
        '###########',
        '...........',
        '...........',
    ]
    return {'o': [outline], 'p': p, 'v': 37, 'g': g}
