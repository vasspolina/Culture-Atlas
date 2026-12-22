"""Kunsthaus Zuerich, Heimplatz (Karl Moser of Curjel & Moser, 1910; extended by Moser 1925; exhibition wing by
Hans and Kurt Pfister 1958; Erwin Mueller's building 1976; David Chipperfield Architects' extension across the
Heimplatz, Heimplatz 5, opened 2021).

The museum stands on both sides of the Heimplatz, and the record covers both. South of the square is the old house:
Moser's sandstone front to the Heimplatz, a tall block with a relief frieze under a glazed hipped roof and a low
entrance porch, with the lower exhibition wing (figures between pilasters, glazed hipped roof) running off to the
Raemistrasse, where it ends in a rounded corner. Behind the front stands a taller hall under a glazed pyramid, and
behind that the flat-roofed blocks of 1925 and the low 1976 building with its rows of skylights towards the
Hirschengraben. North-west of the old house, the Pfister wing of 1958 is a long closed box on piers over a glazed
ground floor. Across the square, Chipperfield's extension is one flat-roofed stone block, about 61 by 62 m.
Sources: OpenStreetMap (relation 3768127 "Kunsthaus", way 506741267 "Kunsthaus Erweiterung", height 21), whose
outlines are kept as they are; the swisstopo surface model swissSURFACE3D (2024) less the terrain model swissALTI3D,
sampled at 0.5 m, which gives every height below; SWISSIMAGE aerial imagery; Wikimedia Commons photographs of the
Heimplatz front, the Raemistrasse wing and the Pfister wing (2011, 2014), and a 1960s aerial view of the square.
Published: the extension's 21 m (OpenStreetMap). Read from the surface model (to about half a metre): the front's
cornice 18.6 m and its roof 24 m, the pyramid 28 m, the exhibition wing 11 m at the eaves and 15.5 m at the ridge,
the Pfister wing 13 m at its sides and 17 m in the middle, the 1925 blocks 15.5 and 13.8 m, the 1976 building 9.3 m,
the extension's roof 20 to 21.6 m. Estimated: the Pfister wing's ground floor (4.5 m, set in under the box), the
porch (5.5 m), and which block is of which year behind the front.
`along` runs north-north-east (bearing 32), towards the Heimplatz; `out` runs east-south-east, towards the
Raemistrasse. The Moser front stands at along = 25.7; the extension lies at along = 96 to 157.
"""


def draw(h):
    s = h.site(32.0)
    part = h.part
    p = []
    # The Pfister wing of 1958: the glazed ground floor set in under the box, the box with its skylit roof,
    # and the low annex on its north-west side.
    p.append(part(s.box(-19.0, 59.0, -41.5, -26.0), 0, 4.5))
    p.append(part(s.box(-21.2, 60.9, -43.5, -24.0), 4.5, 17.0, 4.0, 'gabled'))
    p.append(part(s.box(14.7, 23.5, -54.1, -43.5), 0, 3.0))
    # The low link between the Pfister wing and the old house, north of the courtyard.
    p.append(part(s.box(-21.2, 0.6, -24.0, -6.0), 0, 9.0))
    # The flat-roofed blocks behind the front (1925), and the 1976 building towards the Hirschengraben.
    p.append(part(s.ring([(-37.4, -22.3), (-21.2, -22.4), (-21.2, -6.0), (-28.0, -6.0), (-28.0, 4.0),
                          (-52.2, 4.0), (-49.1, -2.1), (-45.2, -2.1), (-45.2, -8.7)]), 0, 15.5))
    p.append(part(s.ring([(-52.2, 4.0), (-28.0, 4.0), (-28.0, 20.2), (-54.8, 20.2), (-54.9, 8.0)]), 0, 13.8))
    p.append(part(s.ring([(-58.6, 14.7), (-54.8, 14.7), (-54.8, 20.2), (-28.3, 20.3), (-28.2, 21.8),
                          (-30.7, 21.8), (-30.7, 28.5), (-44.2, 28.6), (-44.2, 35.2), (-64.4, 35.3),
                          (-64.5, 24.8)]), 0, 9.3))
    # The hall under the glazed pyramid, the tallest part.
    p.append(part(s.box(-28.0, -6.0, -6.0, 20.2), 0, 28.0, 11.0, 'pyramidal'))
    # Moser's front block on the Heimplatz: its glazed hipped roof, the attic of the relief frieze, the porch.
    p.append(part(s.box(-6.0, 21.8, -6.2, 19.2), 0, 24.0, 7.0, 'hipped'))
    p.append(part(s.box(21.8, 25.7, -6.2, 19.2), 0, 18.6))
    p.append(part(s.box(25.7, 30.0, 1.6, 11.4), 0, 5.5, 1.5, 'gabled'))
    # The exhibition wing to the Raemistrasse, with its rounded end.
    p.append(part(s.ring([(-5.8, 19.2), (21.1, 19.2), (21.2, 47.6), (20.8, 49.1), (18.8, 52.7), (17.4, 53.7),
                          (-2.1, 53.8), (-3.3, 52.8), (-5.3, 49.5), (-5.6, 48.3)]), 0, 15.5, 4.5, 'hipped'))
    # Chipperfield's extension across the square.
    ext = s.box(95.9, 156.8, -10.2, 51.6)
    p.append(part(ext, 0, 21.0))
    old = s.ring([(-37.4, -22.3), (-19.2, -22.4), (-19.2, -23.8), (-21.1, -23.8), (-21.2, -43.4), (14.7, -43.5),
                  (14.7, -54.1), (23.5, -54.1), (23.5, -43.7), (60.9, -43.8), (60.9, -24.1), (21.8, -24.0),
                  (21.8, -6.2), (25.7, -6.2), (25.7, 1.6), (29.9, 1.6), (30.0, 11.4), (25.8, 11.4), (25.8, 19.2),
                  (21.1, 19.2), (21.2, 47.6), (20.8, 49.1), (18.8, 52.7), (17.4, 53.7), (-2.1, 53.8), (-3.3, 52.8),
                  (-5.3, 49.5), (-5.6, 48.3), (-5.8, 20.1), (-28.3, 20.3), (-28.2, 21.8), (-30.7, 21.8),
                  (-30.7, 28.5), (-44.2, 28.6), (-44.2, 35.2), (-64.4, 35.3), (-64.5, 24.8), (-58.6, 14.7),
                  (-54.8, 14.7), (-54.9, 8.0), (-52.2, 3.4), (-49.1, -2.1), (-45.2, -2.1), (-45.2, -8.7)])
    # Its mark: Moser's front, the tall block under its hipped roof with the frieze, the porch, the low wings.
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '..#######..',
            '..#.#.#.#..',
            '###########',
            '#.##...##.#',
            '#.##...##.#',
            '###########']
    # Seen from the Raemistrasse side of the Heimplatz, looking west-south-west: Moser's front at an angle, with the
    # extension off to the right rather than in the way.
    return {'o': [old, ext], 'p': p, 'v': 250, 'g': mark}
