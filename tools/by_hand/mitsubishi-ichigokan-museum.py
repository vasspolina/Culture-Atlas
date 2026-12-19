"""Mitsubishi Ichigokan Museum, 2-6-2 Marunouchi, Tokyo (Mitsubishi Ichigokan by Josiah Conder, 1892 to 1894,
demolished 1968; rebuilt in brick to Conder's design 2007 to 2009, about 1.6 m from the old site; museum since 2010).

Only the three-storey red-brick building is drawn. The Marunouchi Park Building, the 170 m tower that stands right
behind it to the north and west, is a separate building and is left out.

Sources: the OpenStreetMap outline, way 306116935 "三菱一号館" (assets/buildings/<id>.json and the OSM API), an L of a
south wing on Babasaki-dori (49 m by 15.4 m) and an east wing on Marunouchi Naka-dori (59.6 m by 13.4 m); the
satellite view (Esri World Imagery) matches it within a few metres. Photographs (Wikimedia Commons: "Mitsubishi
Ichigokan Museum.JPG" and "Mitsubishi Ichigokan Museum (2023).jpg", both from the south-east crossing) and Conder's
elevation of the Babasaki-dori front ("Mitsubishi Ichigokan by Josiah Conder.jpg"): three storeys of brick with stone
bands under a steep slate roof, broken by tall pavilions with steep pyramidal roofs and finials; on the south front a
taller one in the middle and one near each end; on the east front more of the same; a hipped roof over the corner.

Published: three storeys above ground and one below; eaves 50 shaku, about 15 m (ja.wikipedia, of the 1894 building,
which the 2009 one copies); site 2,055 m2. Estimated by scaling Conder's elevation to the 49 m front: the roof rising
5 m above the eaves to 20 m; the end pavilions to 21 m and the middle one to 23.3 m (finials left out), 4.8 and 6.3 m wide
at the eaves, standing 0.4 m proud of the wall; the chimneys to 21.5 m. The pavilions on the east front are placed from the
photographs only, and are less certain.

`along` runs east-south-east (bearing 105) along the Babasaki-dori front from the building's south-west corner;
`out` runs south-south-west, so the south front is out = 0, the building lies at negative out, the east front on
Naka-dori is along = 48.6, and the courtyard (Brick Square) is inside the L, at along < 35, out < -15.4.
"""

OUTLINE = [[139.76282, 35.678304], [139.763343, 35.678194], [139.763507, 35.678709], [139.763364, 35.678739],
           [139.763243, 35.678357], [139.762862, 35.678437], [139.76282, 35.678304]]

EAVES = 15.0
RIDGE = 20.0


def draw(h):
    s = h.site(105, 35.678304, 139.76282)   # the south-west corner, on Babasaki-dori
    part = h.part
    p = []
    # The two wings under steep hipped slate roofs, crossing at the south-east corner so the corner is hipped.
    p.append(part(s.ring([(0, 0), (48.85, -0.41), (48.7, -15.5), (-0.16, -15.28)]), 0, RIDGE, RIDGE - EAVES, 'hipped'))
    p.append(part(s.ring([(35.2, -0.3), (48.85, -0.41), (48.34, -59.63), (34.98, -59.51)]), 0, RIDGE, RIDGE - EAVES,
                  'hipped'))
    # The pavilions of the Babasaki-dori front: one near each end, the taller one in the middle.
    for a, w, top in ((6.7, 4.8, 21.0), (24.5, 6.3, 23.3), (42.0, 4.8, 21.0)):
        p.append(part(s.box(a - w / 2, a + w / 2, -5.6, 0.4), 0, top, top - EAVES, 'pyramidal'))
    # Small dormers on the south roof between them.
    for a in (14.5, 34.0):
        p.append(part(s.box(a - 1.2, a + 1.2, -2.6, -0.8), EAVES, 18.2, 2.0, 'gabled'))
    # The pavilions of the Naka-dori front (east face at along 48.6).
    for o, w, top in ((-10.0, 4.8, 21.0), (-31.0, 6.0, 22.5), (-51.0, 4.8, 21.0)):
        p.append(part(s.ring([(43.0, o - w / 2), (49.0, o - w / 2), (49.0, o + w / 2), (43.0, o + w / 2)]), 0, top,
                      top - EAVES, 'pyramidal'))
    for o in (-20.5, -41.0):
        p.append(part(s.ring([(46.0, o - 1.2), (48.0, o - 1.2), (48.0, o + 1.2), (46.0, o + 1.2)]), EAVES, 18.2, 2.0,
                      'gabled'))
    # Chimney stacks.
    for a, o in ((3.0, -2.5), (19.0, -10.0), (30.0, -10.0), (45.5, -24.0), (45.5, -45.0)):
        p.append(part(s.box(a - 0.8, a + 0.8, o - 0.5, o + 0.5), EAVES, 21.5))
    return {
        'o': [OUTLINE],
        'p': p,
        'v': 340,   # from the Babasaki-dori and Naka-dori crossing, looking north-west at the south front and corner
        'g': [
            '.....#.....',
            '.#...#...#.',
            '.#..###..#.',
            '.##.###.##.',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
        ],
    }
