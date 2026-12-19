"""Yushukan, the war museum of Yasukuni Shrine, Kudankita, Chiyoda, Tokyo: the main building rebuilt after the 1923
earthquake (Ito Chuta with Naito Taro and Yanai Heihachi; finished 1932), reinforced concrete under tiled hipped roofs,
and the extension of 2002 (reopened 13 July 2002): the long new wing (shinkan) along its east side and the glass
entrance hall in front of that wing's south end, joined to the old building. Both are drawn, as one complex.

Sources: OpenStreetMap way 144379628 ("遊就館", wikidata Q2855971; one 14.4 m hipped block traced from Bing in 2007,
whose outline is coarse and misses the west pavilions), so the plan is measured instead from Esri World Imagery
(zoom 19) in the frame below: the main building's front with its two corner pavilions under pyramidal roofs, the tall
central block over the three-arched portal, the flat central hall with a row of skylights behind it, the big hipped
block at the back, the west wing's sloping roof, the flat east wing with plant on it; the new wing's long grey hipped
roof; the glazed roof of the entrance hall. Japanese Wikipedia (architects, 1932, 2002 extension, one basement and
three storeys). Wikimedia Commons photographs: "Yasukuni Yusyukan.jpg", "Frontage of the Yūshūkan Museum.jpg",
"遊就館 - panoramio.jpg" and "Yushukan.JPG" (the south front head on: granite ground storey with three arched portals,
the lower roof on brackets across the whole front, the stuccoed upper block with the name board under a wide hipped
roof, the corner pavilions at both ends), "Yasukuni Yusyukan 2.jpg" (from the south-west: the south-east pavilion with
its pyramid and finial, and the glass hall, two storeys of glass under a flat canopy, standing forward of the old
front to the right, with the new wing's upper band behind it), "Yasukuni Yushukan.JPG" (the forecourt with both),
"C. 1930 Yūshūkan.jpg" (the pavilion and central block when new).

Published: nothing in metres. Plan from the imagery (accurate to a metre or two): main front 75.8 m across from the
west pavilion to the east one, 38 m deep (out -22.6 to 15.6), the portal projecting to 22.3 and the rear block to
-32.3; new wing 16 m by 80 m; glass hall 16.7 m by 25 m. Heights are estimates scaled from the head-on photographs
(steps 1 m, 23.6 m roof width of the central block): ground storey to the lower eave 10 m, the lower roof to 11.5 m;
central block 15.5 m to the eave, 18.5 m at the ridge; pavilions 12.5 m to the eave, pyramids to 16.5 m; central
hall 13.5 m, its skylight ridge 14.5 m; rear hipped block 16 m (only seen from above); new wing 13 m to the eave,
16 m at the ridge; glass hall 10.5 m; the low link between the hall and the old front 6 m.

The OpenStreetMap outline lies about 4 m east and 3 m south of the building as the imagery shows it (the buildings
round it are offset the same way); the drawing follows the imagery, which matches the mapped streets.

`along` runs east-north-east (bearing 75) with the main front, from the pin; `out` runs square to it, to the
south-south-east, toward the forecourt the front faces. The front's axis is at along -14.4.
"""

AX = -14.4   # the main front's axis


def draw(h):
    s = h.site(75)
    part = h.part
    b = s.box
    p = [
        # Corner pavilions of the front, pyramidal roofs.
        part(b(-52.3, -37.7, 0.8, 15.6), 0, 16.5, 4, 'pyramidal'),
        part(b(9.0, 23.5, 0.8, 15.6), 0, 16.5, 4, 'pyramidal'),
        # The ground storey across the front under its lower roof, and the portal projecting from it.
        part(b(-37.7, 9.0, 1.0, 15.6), 0, 11.5, 1.5, 'hipped'),
        part(b(-27.9, -0.9, 15.0, 22.3), 0, 11.5, 1.5, 'hipped'),
        # The central block over the portal, under its wide hipped roof.
        part(b(-26.2, -2.6, 1.1, 12.0), 0, 18.5, 3, 'hipped'),
        # The central hall behind, flat, with its row of skylights.
        part(b(-39.6, 10.8, -17.0, 1.0), 0, 13.5),
        part(b(-36.0, 6.0, -9.5, -5.5), 13.5, 14.5, 1, 'gabled'),
        # West wing (sloping roof) and east wing (flat).
        part(b(-50.0, -39.6, -22.6, 0.8), 0, 12.5, 2.5, 'hipped'),
        part(b(10.8, 23.5, -22.6, 0.8), 0, 10.5),
        # Rear wings either side of the hipped block at the back.
        part(b(-50.0, -30.0, -22.6, -17.0), 0, 10.5),
        part(b(2.3, 23.5, -22.6, -17.0), 0, 10.5),
        part(b(-30.0, 2.3, -32.3, -17.0), 0, 16, 4, 'hipped'),
        # 2002: the new wing along the east side, the glass entrance hall, the low link to the old front.
        part(b(23.5, 39.8, -34.3, 45.3), 0, 16, 3, 'hipped'),
        part(b(7.1, 23.5, 20.5, 45.3), 0, 10.5),
        part(b(7.1, 23.5, 15.6, 20.5), 0, 6),
    ]
    o = [s.ring([(-52.3, 15.6), (-27.9, 15.6), (-27.9, 22.3), (-0.9, 22.3), (-0.9, 15.6), (7.1, 15.6), (7.1, 45.3),
                 (39.8, 45.3), (39.8, -34.3), (23.5, -34.3), (23.5, -22.6), (2.3, -22.6), (2.3, -32.3),
                 (-30.0, -32.3), (-30.0, -22.6), (-50.0, -22.6), (-50.0, 0.8), (-52.3, 0.8)])]
    # Its mark: the south front, the central block's wide roof over three portals, a pavilion at either end.
    mark = ['...#####...',
            '..#######..',
            '...#####...',
            '.#.#####.#.',
            '###########',
            '.#########.',
            '.##.#.#.##.',
            '.##.#.#.##.',
            '###########']
    # The front faces south-south-east: the camera looks north-north-west at it.
    return {'o': o, 'p': p, 'v': 345, 'g': mark}
