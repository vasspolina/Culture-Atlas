"""Nhaka Gallery, formerly Gallery Delta: 110 Livingstone Avenue (now Oliver Tambo Avenue), at the corner of Ninth
Street, Greenwood Park, Harare. Built from 1894 for Edward Vigne as two narrow thatched rooms. In 1901 Leonard Wigg
joined the rooms under one corrugated-iron roof and added a timber veranda. An east stoep followed in 1933 and was later
enclosed, and a front gable with a bedroom and bathroom was added in about 1940. The painter Robert Paul lived here for
about forty years. Gallery Delta restored the house in 1991-93 with the architect Peter Jackson: the veranda was rebuilt
on new Oregon pine posts and an amphitheatre was made on the east side. It opened as a gallery in December 1991.

The record's pin (-17.802, 31.038) is in the Avondale shopping centre, about 2.6 km west-north-west, and so is the
Zimbabwe Field Guide's GPS for the gallery. The house stands on the north side of Oliver Tambo (formerly Livingstone)
Avenue, in the block west of Ninth Street, at about -17.81955, 31.06085. OpenStreetMap labels that street Livingston
Avenue on the houses along it. The house sits at the back of a garden of palms facing the avenue. It is OpenStreetMap
way 289668815 (building=yes, no name): a long one-storey range with a gabled bay coming forward near its east end and a
wider wing behind it to the east. On the Esri satellite view the rust-red roof matches that outline, with the front
veranda showing as a strip about 2.5 m deep along the south side.

Sources: the Heritage Portal article on the restoration (Restorica 1991, with Peter Jackson's history), the Zimbabwe
Field Guide pages on Gallery Delta and the house (the corner, the 1894-1940 changes, the L-shaped plan, the east
amphitheatre), Wits University on the founders, and the Field Guide's 2016 photograph of the south front. That
photograph shows the long range under a hipped corrugated roof with a chimney, the veranda across it on thin posts, and
a white gabled bay with two barred windows on the right, with a lower lean-to roof beyond it. The Esri World Imagery
view was also used. Nothing is published in metres. The plan comes from the OpenStreetMap outline, checked against the
satellite view; the veranda depth is measured from the satellite view. The heights are estimates for a single-storey
colonial house, scaled from the photograph: walls 3.6 m, veranda eave 2.6 m, main ridge 6.0 m, the gable's ridge 7.0 m
and the chimney 7.3 m. Only the house is drawn. The outbuildings at the back, the garage and the open-air amphitheatre
are not.

Frame: `along` runs east-north-east with the front of the house (bearing 77); `out` runs south-south-east (bearing 167),
toward the avenue. The origin is the south-west corner of the range's front wall (OpenStreetMap node at -17.8196204,
31.0607197). The veranda runs from out 0 to out 2.5.
"""

ORIGIN = (-17.8196204, 31.0607197)
BEARING = 77

# OpenStreetMap way 289668815 in the frame, with the veranda added along the front of the range.
OUTLINE = [(0.0, -6.4), (14.2, -6.4), (14.2, -11.3), (19.9, -11.2), (19.9, -9.8), (24.6, -9.7), (24.6, -16.1),
           (32.1, -16.0), (32.1, -0.3), (21.4, -0.4), (21.4, 2.5), (-0.5, 2.5), (-0.5, 0.0), (0.0, 0.0)]


def draw(h):
    s = h.site(BEARING, *ORIGIN)
    part = h.part
    p = []

    # The 1894/1901 range: narrow rooms in a row under a hipped corrugated roof.
    p.append(part(s.box(0.0, 14.2, -6.4, 0.0), 0, 6.0, 2.4, 'hipped'))
    # Its chimney, just in front of the ridge, about a third of the way along from the west end.
    p.append(part(s.box(5.9, 6.7, -3.6, -3.0), 4.5, 7.3))
    # The front veranda: a lean-to falling toward the avenue, on thin Oregon pine posts.
    p.append([[s.box(-0.5, 16.6, 0.0, 2.5)], 2.3, 3.3, 0.7, 'skillion', (BEARING + 90) % 360, 0])
    for a in (-0.3, 3.0, 6.6, 10.2, 13.8, 16.4):
        p.append(part(s.box(a - 0.1, a + 0.1, 2.2, 2.4), 0, 2.6))

    # The rooms behind the gable, west of the east wing: hipped.
    p.append(part(s.ring([(14.2, 0.0), (21.4, 0.0), (21.4, -11.3), (14.2, -11.3)]), 0, 6.2, 2.6, 'hipped'))
    # The front gable (about 1940): a narrow white bay with its gable end facing the avenue, the tallest roof.
    p.append(part(s.box(16.6, 21.4, -9.0, 2.5), 0, 7.0, 3.4, 'gabled'))

    # The east wing (the 1933 stoep, enclosed, and the rooms behind it): walls, then lean-to roofs falling east, as
    # the photograph shows beyond the gable.
    p.append(part(s.ring([(21.4, -0.4), (32.1, -0.3), (32.1, -16.0), (24.6, -16.1), (24.6, -9.7), (21.4, -9.7)]), 0, 3.4))
    p.append([[s.box(21.4, 32.1, -9.7, -0.3)], 3.0, 5.0, 1.6, 'skillion', BEARING, 0])
    p.append([[s.box(24.6, 32.1, -16.0, -9.7)], 3.0, 5.0, 1.6, 'skillion', BEARING, 0])

    # Its mark: the south front, the long hipped roof with its chimney over the veranda posts, and the gable on the
    # right.
    mark = ['..#.....#..',
            '..#....###.',
            '.#####.###.',
            '#######.###',
            '#######.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#...#',
            '###########']
    # Looking north-north-west across the garden at the front.
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 347, 'g': mark}
