"""East Pyongyang Grand Theatre, Pyongyang (1989; rebuilt after the fire of 2005, reopened 2007).

OpenStreetMap maps the theatre in twelve parts whose plan is right (the horseshoe foyer round the auditorium, the stage
house behind it, a block on each flank of the stage, low wings at the front) but gives every one of them 8 m, so it
stood as a slab. The mapped rings are kept here as they are and only the heights are new. No height is published
(Wikipedia gives 2,500 seats and 62,000 square metres of floor); all of them are estimates from the one outside
photograph seen, "East Pyongyang Grand Theater side" on Wikimedia Commons, a view from the front corner: the fluted
drum of the foyer over a glazed band, about three times the height of the trees in front of it (24 m); a glazed block
at each end of the drum a little above it (27 m); the stage house well above both (36 m); low white wings at the foot
of the drum (7 to 11 m). The back of the building was not seen: the two rear blocks and the strip behind the stage are
guesses at 18 and 14 m.

No frame in metres is needed, since every ring is a mapped one, in [lon, lat]. The building's axis runs from the
entrance east-south-east (bearing 102) through the auditorium to the stage; the entrance front faces west-north-west.
"""

# The mapped outline and parts (OpenStreetMap, as held in assets/buildings before this file).
OUTLINE = [[125.770697, 39.031454], [125.769896, 39.031602], [125.769859, 39.031479], [125.769729, 39.031503], [125.769561, 39.030955], [125.769685, 39.030932], [125.769653, 39.030828], [125.770172, 39.030732], [125.770138, 39.030623], [125.770338, 39.030586], [125.770371, 39.030696], [125.770457, 39.03068], [125.770445, 39.030639], [125.770706, 39.030591], [125.770727, 39.030659], [125.770941, 39.030619], [125.770987, 39.030768], [125.770975, 39.030771], [125.771108, 39.031205], [125.771133, 39.0312], [125.771176, 39.03134], [125.770955, 39.03138], [125.770977, 39.031453], [125.770712, 39.031502], [125.770697, 39.031454]]
SOUTH_WING = [[125.770067, 39.030772], [125.76999, 39.030796], [125.769912, 39.030834], [125.769823, 39.030903], [125.769685, 39.030932], [125.769653, 39.030828], [125.770457, 39.03068], [125.770463, 39.030699], [125.770067, 39.030772]]
SOUTH_ANNEX = [[125.770172, 39.030732], [125.770138, 39.030623], [125.770338, 39.030586], [125.770371, 39.030696], [125.770172, 39.030732]]
NORTH_WING = [[125.769859, 39.031479], [125.769913, 39.031467], [125.769897, 39.031416], [125.769982, 39.03146], [125.770076, 39.031489], [125.770175, 39.031501], [125.770276, 39.031498], [125.770688, 39.031424], [125.770697, 39.031454], [125.769896, 39.031602], [125.769859, 39.031479]]
ENTRANCE = [[125.769561, 39.030955], [125.769823, 39.030903], [125.769795, 39.030934], [125.769761, 39.030986], [125.769735, 39.03105], [125.769725, 39.031105], [125.769727, 39.031172], [125.769755, 39.031262], [125.769784, 39.031309], [125.769826, 39.03136], [125.769897, 39.031416], [125.769913, 39.031467], [125.769729, 39.031503], [125.769561, 39.030955]]
BACK_STRIP = [[125.770975, 39.030771], [125.771108, 39.031205], [125.77104, 39.031217], [125.770908, 39.030783], [125.770975, 39.030771]]
AUDITORIUM = [[125.770614, 39.031258], [125.770088, 39.03135], [125.770071, 39.031296], [125.769998, 39.031309], [125.770009, 39.031252], [125.770009, 39.031202], [125.769979, 39.031129], [125.769922, 39.031048], [125.769995, 39.031036], [125.76998, 39.030984], [125.770501, 39.030889], [125.770614, 39.031258]]
# The foyer drum: the outer edge of the mapped horseshoe, closed along the front of the stage house.
DRUM = [[125.770276, 39.031498], [125.770175, 39.031501], [125.770076, 39.031489], [125.769982, 39.03146], [125.769897, 39.031416], [125.76986, 39.03139], [125.769826, 39.03136], [125.769784, 39.031309], [125.769755, 39.031262], [125.769727, 39.031172], [125.769725, 39.031105], [125.769735, 39.03105], [125.769761, 39.030986], [125.769795, 39.030934], [125.769823, 39.030903], [125.769912, 39.030834], [125.76999, 39.030796], [125.770067, 39.030772], [125.770463, 39.030699], [125.770511, 39.030856], [125.770647, 39.03129], [125.770688, 39.031424], [125.770276, 39.031498]]
SOUTH_REAR = [[125.770727, 39.030659], [125.770941, 39.030619], [125.770987, 39.030768], [125.770773, 39.030808], [125.770727, 39.030659]]
NORTH_REAR = [[125.770955, 39.03138], [125.770912, 39.031241], [125.771133, 39.0312], [125.771176, 39.03134], [125.770955, 39.03138]]
SOUTH_TOWER = [[125.770511, 39.030856], [125.770445, 39.030639], [125.770706, 39.030591], [125.770773, 39.030808], [125.770511, 39.030856]]
NORTH_TOWER = [[125.770977, 39.031453], [125.770712, 39.031502], [125.770647, 39.03129], [125.770912, 39.031241], [125.770977, 39.031453]]
STAGE = [[125.770625, 39.031294], [125.770492, 39.03086], [125.770908, 39.030783], [125.77104, 39.031217], [125.770625, 39.031294]]


def draw(h):
    part = h.part
    p = [
        # The low white wings at the foot of the drum, and the entrance block across the front.
        part(SOUTH_WING, 0, 7.0),
        part(NORTH_WING, 0, 7.0),
        part(SOUTH_ANNEX, 0, 5.0),
        part(ENTRANCE, 0, 11.0),
        # The fluted drum of the foyer, and the auditorium roof just clear of it.
        part(DRUM, 0, 24.0),
        part(AUDITORIUM, 24.0, 26.0),
        # The glazed block at each end of the drum, on the flanks of the stage.
        part(SOUTH_TOWER, 0, 27.0),
        part(NORTH_TOWER, 0, 27.0),
        # The stage house, the highest part.
        part(STAGE, 0, 36.0),
        # Behind: not seen in the photograph.
        part(SOUTH_REAR, 0, 18.0),
        part(NORTH_REAR, 0, 18.0),
        part(BACK_STRIP, 0, 14.0),
    ]
    # Its mark: the fluted drum between the two glazed blocks, the stage house above, the low wings at its foot.
    mark = ['...#####...',
            '...#####...',
            '##.#####.##',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    # Seen from the entrance side, looking east-south-east along the axis to the stage house.
    return {'o': [OUTLINE], 'p': p, 'v': 102, 'g': mark}
