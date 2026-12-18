"""Gemaeldegalerie, Kulturforum, Sigismundstrasse 4a, Berlin (Hilmer & Sattler and Albrecht, 1992 to 1998; it takes in
the Villa Parey of 1894 on Sigismundstrasse).

OpenStreetMap outlines the building well (relation "Gemaeldegalerie am Kulturforum", with the small court behind the
villa as a hole), and that outline is kept as `o`. Its building parts carry guessed heights and leave the villa at 8 m,
so the massing is drawn again here from an aerial photograph (Esri World Imagery, laid on the outline) and four street
photographs of the Sigismundstrasse front (Wikimedia Commons: "09050289 Berlin Tiergarten, Sigismundstrasse 4A 001.jpg",
"South end, Berlin Portrait Gallery.jpg", "TiergartenSigismundstrasse-2.jpg" and "-3.jpg"). The plan, as German
Wikipedia describes it and the aerial view shows: a long central hall with two rows of columns and 32 glass cupolas,
the galleries in two layers round it in a horseshoe open to the east, square top-lit pavilions on either side of the
hall's east half, and on the east end the villa, a small court and a narrow east wing. The north front is drawn a
little outward, as the outline has it. Plan sizes are measured from the outline and the photograph. No heights are
published; all are estimated from the photographs, scaled from the villa's door (taken as 3.5 m): the sandstone walls
about 13 m, the villa's cornice about 13 m and its mansard to about 17.5 m, the glass roofs over the galleries rising
3 to 5 m behind the parapets, the inner galleries and pavilions higher than the outer ring. `along` runs east along
the Sigismundstrasse front from the south-west corner (Stauffenbergstrasse); `out` runs south, so the building lies
between out = 0 (the street front) and out = -80 (the north front).
"""

OUTLINE = [[[13.364505, 52.508933], [13.364169, 52.508993], [13.363884, 52.508348], [13.365306, 52.508107],
            [13.365309, 52.508113], [13.36534, 52.508104], [13.365335, 52.508094], [13.365376, 52.508087],
            [13.36538, 52.508096], [13.365398, 52.508093], [13.365446, 52.508085], [13.365446, 52.508076],
            [13.365484, 52.508069], [13.365492, 52.508077], [13.36553, 52.508071], [13.365552, 52.508119],
            [13.36563, 52.508106], [13.365608, 52.508059], [13.365803, 52.508024], [13.365974, 52.508408],
            [13.365631, 52.508458], [13.3656, 52.508465], [13.365578, 52.508475], [13.365545, 52.508505],
            [13.365538, 52.508522], [13.365546, 52.508556], [13.365576, 52.508584], [13.365615, 52.508599],
            [13.365638, 52.508678], [13.365685, 52.508785], [13.365676, 52.508786], [13.365677, 52.50879],
            [13.364505, 52.508933]],
           [[13.365528, 52.508353], [13.365752, 52.508315], [13.365697, 52.508188], [13.365588, 52.508207],
            [13.365596, 52.508228], [13.365543, 52.508236], [13.365547, 52.508244], [13.365506, 52.508251],
            [13.365503, 52.508243], [13.365466, 52.508249], [13.365502, 52.508329], [13.365514, 52.508326],
            [13.365528, 52.508353]]]


def draw(h):
    s = h.site(105.5, 52.508348, 13.363884)
    part = h.part
    p = []

    def north(a):
        # The north front: straight to along = 23, then drawn outward to out = -80 at the east end.
        return -74.0 if a <= 23 else -74.0 - (a - 23) * 6.0 / 81

    def wing(a0, a1, o0, o1, eave, top, shape='hipped'):
        p.append(part(s.box(a0, a1, o0, o1), 0, top, top - eave, shape))

    # The outer ring of cabinets: west, south and north wings, walls to 13 m under glass roofs to 16 m.
    wing(0, 11, -74, 0, 13, 16)
    wing(0, 68, -11, 0, 13, 16)
    p.append(part(s.ring([(0, -64), (68, -64), (68, north(68)), (23, -74), (0, -74)]), 0, 16, 3, 'hipped'))
    # The north wing's east half, under the slanting front.
    p.append(part(s.ring([(68, -66), (104, -66), (104, north(104)), (68, north(68))]), 0, 16, 3, 'hipped'))
    # The south wing's east half, past a low link.
    p.append(part(s.box(68, 73, -11, 0), 0, 13))
    wing(73, 101, -11, 0, 13, 16)
    # The inner ring of the large galleries, higher: west, north and south, walls to 15 m, glass to 19 m.
    wing(11, 27, -64, -11, 15, 19)
    wing(11, 61, -64, -50, 15, 19)
    wing(11, 63, -28, -11, 15, 19)
    # The square pavilions on either side of the hall's east half: one under a pyramid, one hipped, each side.
    wing(61, 76, -66, -50, 15, 20, 'pyramidal')
    wing(77, 101, -66, -50, 15, 19.5)
    wing(63, 77, -28, -11, 15, 20, 'pyramidal')
    wing(78, 101, -28, -11, 15, 19.5)
    # Low links between the pavilions and the outer ring.
    p.append(part(s.box(76, 77, -66, -50), 0, 15))
    p.append(part(s.box(77, 78, -28, -11), 0, 15))
    # The central hall, flat-roofed with its glass cupolas, from the west galleries to the foyer's rotunda.
    p.append(part(s.box(27, 104, -50, -28), 0, 16))
    for a in range(31, 104, 7):
        for o in (-45.5, -39, -32.5):
            p.append(part(s.box(a - 1.3, a + 1.3, o - 1.3, o + 1.3), 16, 17.2, 1.2, 'dome'))
    # The hall's east end where it meets the rotunda (the rotunda itself belongs to the foyer).
    p.append(part(s.box(101, 107, -44, -27), 0, 13))
    # Villa Parey: three storeys to the cornice at 13 m under a slate mansard to 17.5 m, the gable at its west end.
    p.append(part(s.box(101, 116, -12, 0), 0, 17.5, 4.5, 'mansard'))
    p.append(part(s.box(101, 106, -6, 0.6), 13, 18.5, 3.5, 'gabled'))
    p.append(part(s.box(101, 116, -18, -12), 0, 13))
    p.append(part(s.box(101, 106, -27, -18), 0, 11))
    # East of the villa: the block over the gateway to the court, the room north of the court and the east wing.
    p.append(part(s.box(116, 123, -16, -5.7), 0, 12.5))
    p.append(part(s.box(116, 121, -5.7, 0), 5, 12.5))
    wing(107, 123, -44, -30, 12.5, 15.5)
    wing(123, 135, -44, 0, 12.5, 15.5)

    # Its mark: the Sigismundstrasse front, the long sandstone block with its glass roofs and the villa's gable.
    mark = ['........#..',
            '.......###.',
            '.#...#.####',
            '###########',
            '#######.#.#',
            '#######.#.#',
            '###########']
    # Looking north-north-east at the Sigismundstrasse front and the Villa Parey.
    return {'o': OUTLINE, 'p': p, 'v': 15, 'g': mark}
