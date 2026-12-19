"""James A. Michener Art Museum, 138 South Pine Street, Doylestown (the Bucks County Jail, Addison Hutton, 1884-85;
museum 1988, O'Donnell & Naccarato; galleries 1993 and 1996, Lynn Taylor Associates; Martin Wing 2007, RMJM Hillier;
Edgar N. Putman Event Pavilion 2012, KieranTimberlake).

Sources: OpenStreetMap's footprint of the museum (way 275092258, "Michener Art Museum"), which is right in plan and is
kept as the outline; Esri World Imagery at zoom 19, resampled into this frame, for the jail walls, the red jail roofs,
the white flat roofs of the Martin Wing and the pavilion; the photographs on Wikimedia Commons "Michener Museum
Dtown.JPG" (the Pine Street front: the warden's house, two storeys of fieldstone under hipped roofs, a three-storey
middle tower over the arched sally port, two chimneys, the jail wall running off at each side) and "Michener-museum.jpg"
(the entrance court, a red hip-roofed lobby between stone and stucco wings); KieranTimberlake's photographs of the
pavilion (a flat-roofed glass box against the north wall, the wall as tall as the glass).
Published: the pavilion's glass panels are 23 ft (7 m) tall and the pavilion covers 2,700 to 3,400 sq ft (the box here
is 18 x 13 m); the Martin Wing holds a 5,000 sq ft gallery. Estimated: every other height. The warden's house from its
photograph (eaves about 8 m, tower eaves about 12 m, scaled on its 19.6 m front); the wall 7 m (it stands level with the
pavilion's top, and in the Pine Street photograph it reaches the warden's house's upper windows); the jail block, wings
and lobby from the photographs and the roof shapes in the imagery.
`along` runs east-north-east, square to Pine Street, away from the street into the old jail yard; `out` runs
south-south-east along the street, toward the library. The warden's house fronts Pine Street at along = -58; the north
wall stands at out = -35, the east wall at along = 63, the garden's south wall at out = 10.5.
"""

OUTLINE = [
    [-75.1266828, 40.3083408], [-75.1265672, 40.3081883], [-75.1264211, 40.3082527], [-75.1265299, 40.3083962],
    [-75.1265015, 40.3084087], [-75.1264846, 40.3083864], [-75.1264383, 40.3084068], [-75.1263515, 40.308445],
    [-75.1262846, 40.3083565], [-75.1261515, 40.3084151], [-75.1261689, 40.3084274], [-75.1260153, 40.3084953],
    [-75.125991, 40.3084633], [-75.1255928, 40.3086394], [-75.12567, 40.3087459], [-75.1257062, 40.3087326],
    [-75.1257854, 40.3088451], [-75.1258377, 40.3088226], [-75.1259168, 40.3089249], [-75.1261327, 40.3088339],
    [-75.1260894, 40.3087717], [-75.1262388, 40.3087057], [-75.1262025, 40.3086579], [-75.1262429, 40.3086401],
    [-75.1262113, 40.3085984], [-75.1263829, 40.3085227], [-75.1265131, 40.3086943], [-75.1267645, 40.3085835],
    [-75.1266061, 40.3083747], [-75.1266828, 40.3083408],
]


def draw(h):
    s = h.site(60, 40.30855, -75.12605)
    part = h.part
    box = s.box
    p = []
    # The warden's house on Pine Street: two storeys under a low hipped roof, the middle tower a storey higher, its own
    # hipped cap, standing a little proud of the front; a chimney each side of the tower.
    p.append(part(box(-58.2, -43.8, -6.7, 12.9), 0, 11.0, 3.0, 'hipped'))
    p.append(part(box(-58.7, -45.0, 1.2, 6.8), 0, 13.8, 1.8, 'hipped'))
    p.append(part(box(-52.5, -51.0, -2.4, -0.9), 7.0, 12.6))
    p.append(part(box(-52.5, -51.0, 6.9, 8.4), 7.0, 12.6))
    # The jail wall, fieldstone, about 7 m: along Pine Street north of the house, the long north wall, the east wall,
    # and the garden's south wall from the Martin Wing to the east wall.
    W = 7.0
    p.append(part(box(-54.0, -52.8, -35.6, -6.7), 0, W))
    p.append(part(box(-54.0, 63.5, -35.6, -34.4), 0, W))
    p.append(part(box(62.3, 63.5, -34.4, 10.5), 0, W))
    p.append(part(box(38.8, 63.5, 9.9, 11.1), 0, W))
    # Behind the house, against the north wall: the galleries of the 1990s, flat, dark roofs.
    p.append(part(box(-50.7, -26.0, -33.6, -11.5), 0, 6.5))
    p.append(part(box(-50.6, -43.8, -11.5, -5.5), 0, 5.0))
    p.append(part(box(-44.0, -28.0, -11.5, -2.7), 0, 5.0))
    # A small red hip-roofed wing at the corner of the court.
    p.append(part(box(-43.0, -34.5, -16.5, -6.0), 0, 8.0, 3.0, 'hipped'))
    # The entrance lobby at the head of the court: one tall storey under a red hipped roof.
    p.append(part(box(-28.0, -15.0, -5.0, 8.7), 0, 9.0, 3.5, 'hipped'))
    p.append(part(box(-28.0, -5.2, -11.5, -5.0), 0, 5.5))
    p.append(part(box(-15.0, -0.5, -16.9, 6.8), 0, 5.5))
    # The old jail block in the middle: stucco and stone under red gabled roofs, a long range east-west and a cross
    # range at its west end running north toward the wall.
    p.append(part(box(-5.2, 30.8, -17.3, -3.0), 0, 10.5, 4.0, 'gabled'))
    p.append(part(box(-5.2, 6.0, -23.0, -10.0), 0, 10.5, 4.0, "gabled"))
    p.append(part(box(27.0, 30.8, -27.0, -17.3), 0, 6.5))
    p.append(part(box(30.8, 35.9, -17.2, -3.0), 0, 5.0))
    # The Martin Wing (2007): a white flat-roofed gallery block along the south side.
    p.append(part(box(-0.5, 38.7, -3.0, 10.8), 0, 7.5))
    # The Putman Event Pavilion (2012): a glass box with a solid flat roof, against the north wall in the sculpture
    # garden, 23 ft glass.
    p.append(part(box(9.7, 28.0, -31.0, -18.0), 0, 7.4))
    p.append(part(box(9.4, 28.4, -31.3, -17.7), 7.4, 7.9))
    mark = [
        '.....#.....',
        '....###....',
        '.#..###..#.',
        '.#.#####.#.',
        '###########',
        '##.##.##.##',
        '###########',
        '###########',
        '####...####',
        '###.....###',
        '###.....###',
    ]
    return {'o': [OUTLINE], 'p': p, 'v': 60, 'g': mark}
