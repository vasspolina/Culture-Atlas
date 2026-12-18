"""Museum Boijmans Van Beuningen, Museumpark 18-20, Rotterdam (Ad van der Steur, 1929 to 1935; east wing Alexander
Bodon, 1969 to 1972; garden pavilion Hubert-Jan Henket, 1991; north and east wing Robbrecht en Daem, 2003).

OpenStreetMap (BAG) outlines the complex well but stands it as one 8 m slab with the tower at 51 m. Here the outlines are
kept (copied below from OpenStreetMap: the Van der Steur building with its two courts, the Bodon wing, the Robbrecht en
Daem wing, the tower) and the massing comes from photographs on Wikimedia Commons: the Museumpark front from the north
("Overzicht voorgevel - Rotterdam - 20377533 - RCE.jpg", "Rotterdam museum boijmans gebouw.jpg"), the garden side from
the south across the pond ("Rotterdam - Museum Boijmans Van Beuningen.jpg", "Museum Boijmans Van Beuningen.jpg",
"Museumpark 02.JPG"), the roofs from the top of the Depot ("Bovenaanzicht van het Museum Boijmans gezien vanaf het
depot.jpg"), the lantern from the Nieuwe Instituut ("WLANL - Adfoto - toren Boijmans vanuit NAI.jpg"), and Esri
satellite imagery. The building is brick ranges under hipped glass-and-copper roofs round an open garden court (west)
and the paved Buitenhof (east); the brick tower stands in the middle of the front, with a copper lantern of glass
rings and a spire; the long gallery block runs south into the garden; Henket's flat glass pavilion faces the pond
between two corner pavilions with pyramid caps; the Bodon wing has rows of roof lights.

Published: the tower 51 m in OpenStreetMap; the Depot (39.5 m) is said by the museum to stand as high as the tower,
read here as the brick shaft, 38.5 m. Estimated from the photographs (scaled from the tower): walls 12.5 m on the west
ranges, 16 m on the front east of the tower, 14 to 15 m on the south ranges, roofs 3 to 3.5 m, the lantern to 50 m and
the spire to 55.5 m, the Henket pavilion 7.5 m, the Bodon wing 10 m, the Robbrecht en Daem wing 9 m (neither seen
well in any photograph). The Robbrecht en Daem wing is being largely taken down in the renovation by Mecanoo (from 2020).
`along` runs along the Museumpark front, east-north-east from the building's west corner; `out` runs into the
building, south-south-east toward the garden. The front west of the tower is at out = 0, east of it at out = -5.3.
"""

OUTER = [[4.473021, 51.913854], [4.473031, 51.913836], [4.47291, 51.913807], [4.472904, 51.913816], [4.472766, 51.913783], [4.472817, 51.913702], [4.472926, 51.913728], [4.47302, 51.913577], [4.472863, 51.913527], [4.472693, 51.913499], [4.472599, 51.913651], [4.472709, 51.913677], [4.472659, 51.913758], [4.472523, 51.913725], [4.47253, 51.913715], [4.472407, 51.913686], [4.472122, 51.914147], [4.472632, 51.914267], [4.472611, 51.914302], [4.472615, 51.914311], [4.472607, 51.914326], [4.472591, 51.914322], [4.472586, 51.91433], [4.472594, 51.914338], [4.472582, 51.914356], [4.472569, 51.914357], [4.472564, 51.914365], [4.472685, 51.914394], [4.47269, 51.914386], [4.472682, 51.914378], [4.472693, 51.91436], [4.472707, 51.914358], [4.472712, 51.914351], [4.4727, 51.914348], [4.472702, 51.914345], [4.473215, 51.914464], [4.47326, 51.914392], [4.473329, 51.914408], [4.473388, 51.914314], [4.473412, 51.914319], [4.473545, 51.914102], [4.473522, 51.914096], [4.473529, 51.914086], [4.473458, 51.91407], [4.473519, 51.913971], [4.473398, 51.913942], [4.473636, 51.913559], [4.473578, 51.913545], [4.473582, 51.913501], [4.473487, 51.913478], [4.47344, 51.913513], [4.473384, 51.9135], [4.473146, 51.913883], [4.473021, 51.913854]]
COURT_W = [[4.47287, 51.913874], [4.47271, 51.914129], [4.472678, 51.914139], [4.472341, 51.91406], [4.472328, 51.91404], [4.472487, 51.913784], [4.47287, 51.913874]]
COURT_E = [[4.472966, 51.914318], [4.472771, 51.914272], [4.472788, 51.914243], [4.472835, 51.914249], [4.472854, 51.914243], [4.472866, 51.914232], [4.472868, 51.914219], [4.472859, 51.914207], [4.472818, 51.914194], [4.472965, 51.913957], [4.473367, 51.914052], [4.473171, 51.914366], [4.472966, 51.914318]]
TOWER = [[4.472632, 51.914267], [4.472709, 51.914285], [4.472726, 51.914299], [4.472702, 51.914345], [4.472681, 51.914349], [4.472618, 51.914337], [4.472607, 51.914326], [4.472615, 51.914311], [4.472611, 51.914302], [4.472632, 51.914267]]
BODON = [[4.473219, 51.914457], [4.473287, 51.914472], [4.473289, 51.914468], [4.473303, 51.914471], [4.473308, 51.914463], [4.473749, 51.914567], [4.473744, 51.914575], [4.473755, 51.914578], [4.474063, 51.914081], [4.47405, 51.914078], [4.474047, 51.914084], [4.473608, 51.913981], [4.473613, 51.913972], [4.4736, 51.913969], [4.47354, 51.914066], [4.47347, 51.91405], [4.473458, 51.91407], [4.473529, 51.914086], [4.473522, 51.914096], [4.473545, 51.914102], [4.473412, 51.914319], [4.473388, 51.914314], [4.473329, 51.914408], [4.47326, 51.914392], [4.473219, 51.914457]]
RD = [[4.473234, 51.914547], [4.474183, 51.914771], [4.474221, 51.914708], [4.474207, 51.914705], [4.47421, 51.914701], [4.474234, 51.914706], [4.474261, 51.914665], [4.474097, 51.914625], [4.47408, 51.914653], [4.473891, 51.914609], [4.473883, 51.914622], [4.473782, 51.914598], [4.47381, 51.914553], [4.473854, 51.914564], [4.474177, 51.914041], [4.474099, 51.914022], [4.473755, 51.914578], [4.473744, 51.914575], [4.473749, 51.914567], [4.473308, 51.914463], [4.473303, 51.914471], [4.473289, 51.914468], [4.473287, 51.914472], [4.473243, 51.914462], [4.473194, 51.91454], [4.473234, 51.914547]]


def draw(h):
    s = h.site(68.3, 51.914147, 4.472122)
    part = h.part
    p = []

    def flat(ring, top, base=0):
        p.append(part(ring, base, top))
    # Van der Steur: the ranges round the west (garden) court, under hipped glass roofs.
    p.append(part(s.box(0, 37.5, 0, 15), 0, 16.0, 3.5, 'hipped'))        # front, west of the tower
    p.append(part(s.box(0, 8.6, 13, 47), 0, 16.0, 3.5, 'hipped'))        # west range
    p.append(part(s.box(36.8, 46.5, 0, 47), 0, 16.0, 3.5, 'hipped'))     # between the two courts
    p.append(part(s.box(8.6, 36.8, 47, 55), 0, 11.5, 2.0, 'hipped'))     # low south range behind the pavilion
    p.append(part(s.box(0, 9.5, 45, 55.2), 0, 15.0, 2.5, 'pyramidal'))   # corner pavilions on the garden
    p.append(part(s.box(34.5, 46, 45, 55.2), 0, 15.0, 2.5, 'pyramidal'))
    # The ranges round the Buitenhof: the tall front east of the tower, the south range, a flat east strip.
    p.append(part(s.box(45.1, 82.8, -5.3, 3.7), 0, 19.0, 3.0, 'hipped'))
    p.append(part(s.box(45.5, 82.0, 41.3, 53.5), 0, 17.0, 3.0, 'hipped'))
    flat(s.ring([(75.9, 3.7), (82.7, 3.6), (87.8, 3.6), (87.6, 14.9), (89.4, 14.9), (89.0, 40.8), (87.3, 40.8),
                 (87.2, 42.1), (82.1, 41.9), (75.5, 41.5)]), 10.0)
    # The long gallery block into the garden, its south end bay under a pyramid.
    p.append(part(s.box(53.8, 72.6, 41.3, 99.2), 0, 18.5, 3.5, 'hipped'))
    p.append(part(s.box(58.5, 67.5, 95, 103.9), 0, 17.5, 2.5, 'pyramidal'))
    # Henket's glass pavilion on the pond (1991), with its link to the old building.
    flat(s.box(18.1, 26.0, 54, 63.6), 6.0)
    flat(s.ring([(9.7, 63.4), (34.1, 63.6), (34.2, 81.0), (31.7, 82.2), (25.8, 82.9), (21.8, 83.0), (17.8, 82.8),
                 (13.8, 82.3), (9.8, 81.5)]), 7.5)
    # The tower: the porch at its foot, the brick shaft and its lower east step, the copper crown and the lantern.
    flat(s.box(37.2, 46.0, -11.2, -6.0), 5.0)
    flat(TOWER, 38.5)
    flat(s.box(44.6, 46.4, -6.3, -0.5), 35.0)
    ta, to = 41.3, -3.2
    flat(s.box(36.9, 45.7, -7.6, 1.2), 39.3, 38.5)
    flat(s.circle(ta, to, 2.7, 24), 40.3, 39.3)
    flat(s.circle(ta, to, 2.0, 24), 41.5, 40.3)
    flat(s.circle(ta, to, 1.6, 24), 49.0, 41.5)
    for z in (43.0, 44.6, 46.2, 47.8):
        flat(s.circle(ta, to, 1.85, 24), z + 0.3, z)
    p.append(part(s.circle(ta, to, 1.35, 24), 49.0, 50.5, 1.0, 'dome'))
    p.append(part(s.circle(ta, to, 0.2, 8), 50.5, 55.5, 5.0, 'cone'))
    # Bodon's wing (1972): a flat block with rows of roof lights running along the front.
    flat(BODON, 10.0)
    for o in range(0, 52, 5):
        p.append(part(s.box(90, 119.5, o, o + 2.4), 10.0, 11.3, 1.3, 'gabled'))
    # Robbrecht en Daem (2003): the low wing along the street and down the east side.
    flat(RD, 9.0)
    # Its mark: the tower with its lantern over the long roofs of the front.
    mark = ['.....#.....',
            '....###....',
            '.....#.....',
            '....###....',
            '...#####...',
            '....###....',
            '....###....',
            '.#########.',
            '###########',
            '###########',
            '###########']
    # Seen from the Museumpark, looking south-south-east at the front and the tower.
    return {'o': [OUTER, COURT_W, COURT_E, BODON, RD], 'p': p, 'v': 158, 'g': mark}
