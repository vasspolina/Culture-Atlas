"""MAC Lima, Museo de Arte Contemporáneo, Av. Almirante Miguel Grau 1511, Barranco, Lima.

Frederick Cooper Llosa, opened January 2013 on the site of the old Barranco zoo and its lake, in a park on land
given by the Municipality of Barranco. A low, flat-roofed, industrial-style group: one main hall of about 1,000 m²
and two small galleries (the museum publishes galleries of 100, 200 and 1,000 m²), with a café and service buildings,
set round shallow pools in the park.

Sources: OpenStreetMap (the museum grounds, way 261982317, tagged with the name, address and Wikidata Q20021894; nine
`building=public` outlines inside it, ways 383851790 to 383851802, one of them the café Beso Francés); English
Wikipedia's coordinates (-12.13693, -77.02326), which fall in the grounds; one Wikimedia Commons photograph
(Museo_de_Arte_Contemporáneo_en_Lima.jpg) from the park lawn: flat-topped boxes clad in dark blue panels, a glazed
ground floor under a band of translucent glazing, a parapet with a railed roof plant area.

Outlines are OpenStreetMap's, unchanged. The 1,000 m² hall is way 383851790 (about 20 x 51 m, area matches); the
~100 m² way 383851791 and ~215 m² way 383851793 are read as the 100 and 200 m² galleries. No height is published:
10 m for the hall (two glazing bands on the photograph), 5 m for the small galleries, 4 to 6 m for the café and the
service buildings, are estimates. `along` runs with the long side of the hall, north-north-east (bearing 29°);
`out` is square to it. The pin in the record (-12.148, -77.022) lies about 1.2 km south of the museum.
"""

LAT, LON = -12.13693, -77.02326

HALL = [[-77.0232475, -12.1366899], [-77.0230815, -12.1367788], [-77.023206, -12.1370008],
        [-77.0233068, -12.1371807], [-77.0234728, -12.1370918], [-77.0232475, -12.1366899]]
GALLERY_100 = [[-77.0230584, -12.1368688], [-77.0229725, -12.13693], [-77.0230199, -12.1369935],
               [-77.0231058, -12.1369323], [-77.0230771, -12.1368938], [-77.0230584, -12.1368688]]
GALLERY_200 = [[-77.0231393, -12.1369993], [-77.0230607, -12.1370609], [-77.023174, -12.1371992],
               [-77.0232526, -12.1371376], [-77.0231393, -12.1369993]]
EAST_A = [[-77.0230058, -12.1370154], [-77.0229242, -12.1369998], [-77.0229158, -12.1370416],
          [-77.0229061, -12.1370899], [-77.0229876, -12.1371056], [-77.0230058, -12.1370154]]
EAST_B = [[-77.0229428, -12.1371217], [-77.0228743, -12.1371821], [-77.022934, -12.1372468],
          [-77.0230025, -12.1371864], [-77.0229428, -12.1371217]]
CAFE = [[-77.0233873, -12.1366454], [-77.023352, -12.1366314], [-77.0233182, -12.1366179],
        [-77.0232924, -12.1366799], [-77.0233615, -12.1367074], [-77.0233873, -12.1366454]]
WEST_LONG = [[-77.0234643, -12.1367881], [-77.0233887, -12.1368125], [-77.0234328, -12.1369432],
             [-77.0235065, -12.1371616], [-77.0235821, -12.1371372], [-77.0234643, -12.1367881]]
WEST_SMALL = [[-77.0235975, -12.1367787], [-77.0235412, -12.1367797], [-77.0235423, -12.1368387],
              [-77.0235987, -12.1368376], [-77.0235975, -12.1367787]]
WEST_THIN = [[-77.0236115, -12.1368635], [-77.0235995, -12.136865], [-77.0235573, -12.1368701],
             [-77.0235822, -12.1370659], [-77.0236364, -12.1370593], [-77.0236115, -12.1368635]]


def draw(h):
    s = h.site(29, LAT, LON)
    # the hall in the frame: its corners, to place the roof plant area inside it
    a = [s.of(p) for p in HALL[:-1]]
    a0, a1 = min(p[0] for p in a), max(p[0] for p in a)
    o0, o1 = min(p[1] for p in a), max(p[1] for p in a)
    mid_o = (o0 + o1) / 2
    parts = [
        h.part(HALL, 0, 10),
        h.part(s.box(a0 + 0.45 * (a1 - a0), a0 + 0.62 * (a1 - a0), mid_o - 4, mid_o + 4), 10, 11.6),
        h.part(GALLERY_100, 0, 5),
        h.part(GALLERY_200, 0, 5),
        h.part(EAST_A, 0, 4),
        h.part(EAST_B, 0, 4),
        h.part(CAFE, 0, 4),
        h.part(WEST_LONG, 0, 6),
        h.part(WEST_SMALL, 0, 3.5),
        h.part(WEST_THIN, 0, 4),
    ]
    rings = [HALL, GALLERY_100, GALLERY_200, EAST_A, EAST_B, CAFE, WEST_LONG, WEST_SMALL, WEST_THIN]
    return {
        'o': rings,
        'p': parts,
        'v': 209,
        'g': [
            '...........',
            '.....#.....',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.......##',
            '.#.......##',
            '.#.......##',
            '.##########',
            '...........',
            '...........',
        ],
    }
