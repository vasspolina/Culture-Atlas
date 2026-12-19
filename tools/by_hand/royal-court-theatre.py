"""Royal Court Theatre, Sloane Square, Chelsea (Walter Emden and Bertie Crewe, opened 24 September 1888 as the New
Court Theatre; red brick, moulded brick and stone in a free Italianate style; Grade II listed). Rebuilt behind the
front by Haworth Tompkins, 1998 to 2000: the auditorium kept, the back of house replaced by a weathered-steel-clad
extension, and the foyer bar dug out under the square.

The 1888 front faces west onto Sloane Square, between Court Lodge (north) and the passage beside Sloane Square House
(south): four storeys under a balustraded parapet with piers, a three-bay centre with a pediment lettered with the
theatre's name, segmental gables over the outer bays, and a grey metal roof rising behind the parapet. Behind it the
auditorium (with the Jerwood Theatre Upstairs over it), the stage house in the north-east under a ribbed metal roof,
and along the south side the steel-clad back-of-house block, ending at the east in a lower glazed block with a planted
roof terrace. Read from: Wikimedia Commons photographs of the front (2020 and 2025, frontal and from the south-west,
with a K6 kiosk and people for scale), Haworth Tompkins's south elevation drawing and section model of the 2000
scheme, and Esri World Imagery (zoom 19) for the roofs behind the front.

Published: nothing in metres. The outline is OpenStreetMap's (way 147249460, named Royal Court Theatre): the front is
16.3 m wide and the building runs about 36 m back; it agrees with the aerial view and is kept as it is. Estimated, from
the photographs (the front is about as high as it is wide) and the elevation drawing (people for scale): the parapet
at 15.3 m, its piers to 16.1 m, the pediment to 17.6 m, the metal roof behind to 17.0 m; the auditorium block 16.5 m;
the stage house 19 m (a background line in the elevation, and the ribbed roof leans in the aerial view); the
steel-clad block 18.3 m and the glazed east block 15 m. Depths of the parts are read from the elevation (front block
about 10 m deep, steel cladding from 12.4 m to 26 m back) and the aerial view.

`along` runs north by west (bearing 350) along the Sloane Square front, from its south-west corner; `out` runs east,
into the building, so the front is at out = 0 and the east end at out = 36. The pin stands inside the building, about
13 m behind the front.
"""

PARAPET = 15.3


def draw(h):
    s = h.site(350, 51.4924826, -0.1565933)
    part = h.part
    outline = s.ring([(0.0, 0.0), (16.3, 0.0), (16.3, 9.9), (16.3, 23.9), (16.4, 26.5), (6.5, 26.6), (4.4, 26.6),
                      (4.2, 28.9), (1.3, 28.7), (1.8, 34.2), (-4.3, 36.4), (-4.2, 32.4), (-4.3, 30.0), (-4.6, 26.0),
                      (-4.4, 23.0), (-3.1, 17.6), (-1.8, 14.1), (-0.5, 14.0)])
    p = []
    # The 1888 front block to the parapet, and the grey metal roof rising behind it.
    p.append(part(s.box(0.0, 16.3, 0.0, 10.0), 0, PARAPET))
    p.append(part(s.box(0.8, 15.5, 1.0, 10.0), PARAPET, 17.0, 1.7, 'hipped'))
    # The balustrade's piers: the two ends and either side of the centre.
    for a in (0.0, 4.6, 11.0, 15.4):
        p.append(part(s.box(a, a + 0.9, 0.0, 0.9), PARAPET, 16.1))
    # The pediment over the three-bay centre, its gable to the square.
    p.append(part(s.box(5.4, 10.9, 0.0, 7.0), 15.0, 17.6, 2.6, 'gabled'))
    # The auditorium behind the front, with the Theatre Upstairs over it.
    p.append(part(s.box(0.0, 16.3, 10.0, 17.0), 0, 16.5))
    # The stage house in the north-east, under a low ribbed metal roof.
    p.append(part(s.ring([(4.5, 17.0), (16.3, 17.0), (16.3, 23.9), (16.4, 26.5), (6.5, 26.6), (4.5, 26.6)]),
                  0, 19.0, 1.2, 'gabled'))
    # The 2000 weathered-steel back-of-house block along the south side.
    p.append(part(s.ring([(-0.5, 12.4), (4.5, 12.4), (4.5, 26.6), (-4.6, 26.0), (-4.4, 23.0), (-3.1, 17.6),
                          (-1.8, 14.1), (-0.5, 14.0)]), 0, 18.3))
    # The lower glazed block at the east end, its roof a planted terrace.
    p.append(part(s.ring([(-4.6, 26.0), (4.4, 26.6), (4.2, 28.9), (1.3, 28.7), (1.8, 34.2), (-4.3, 36.4),
                          (-4.2, 32.4), (-4.3, 30.0)]), 0, 15.0))
    return {'o': [outline], 'p': p, 'v': 80,
            'g': ['.....#.....',
                  '....###....',
                  '#..#####..#',
                  '###########',
                  '##.#.#.#.##',
                  '###########',
                  '#.##...##.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.##...##.#']}
