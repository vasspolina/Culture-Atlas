"""Kunsthaus Baselland, Helsinki-Strasse 5, Dreispitz, Münchenstein (Buchner Bründler Architekten, competition 2015,
opened 2024): a former champagne warehouse on the Dreispitz site, re-roofed and given three concrete light towers.
The Kunsthaus holds the whole hall, so it is drawn.

Sources: the architects' drawings as published by Baunetz Wissen (cross section, long section and west elevation to
Helsinki-Strasse at 1:500, axonometric), a drone photograph from the north-east during construction (2024), and the
Baunetz Wissen text (three towers about 25 m high, a shallow, widely overhanging gable roof of new trusses and
fibre-cement sheets, the foyer at the south end, entrances on the street and rail sides).
OpenStreetMap way 160920127 (63.9 by 35.1 m) is the roof outline, overhangs included, and is kept as the outline.
Measured from the 1:500 drawings (estimates to about half a metre): hall 63 m long, walls 25.5 m apart, the roof
overhanging about 3 m to the street (west) and 6.6 m over the rail-side loading dock (east); eaves about 5.5 m,
ridge about 10.5 m; towers about 4.6 m thick and 10-12 m wide, their tops about 28.5 m above the street (the text's
25 m is presumably from the hall floor). The two outer towers stand against the east wall, the middle one against
the west wall. The towers' slanted top cuts and the ridge's slight offset to the west are left out.
`along` runs south from the north-east corner of the roof outline; `out` runs west, across the hall.
"""


def draw(h):
    o = [[7.6093443, 47.5332006], [7.6094507, 47.5326312], [7.6094115, 47.5326279], [7.6090414, 47.5325963],
         [7.6089883, 47.5325918], [7.6088819, 47.5331612], [7.6093443, 47.5332006]]
    s = h.site(173.0, o[0][1], o[0][0])
    part = h.part
    L = s.of(o[1])[0]                     # about 63.9 m
    W = s.of(o[5])[1]                     # about 35.1 m
    ew, ww = 6.6, W - 3.0                 # east and west walls
    p = []
    # The hall's walls, under the roof.
    p.append(part(s.box(0.4, L - 0.4, ew, ww), 0, 5.5))
    # The shallow gable roof over the whole outline, overhangs included.
    p.append(part(s.box(0, L, 0, W), 5.0, 10.5, 5.0, 'gabled'))
    # The three light towers: the outer two against the east wall, the middle one against the west wall.
    p.append(part(s.box(18.0, 22.6, ew, ew + 12.0), 0, 28.5))
    p.append(part(s.box(33.6, 38.2, ww - 11.4, ww - 1.5), 0, 28.5))
    p.append(part(s.box(43.6, 48.2, ew, ew + 12.0), 0, 28.5))
    mark = ['...........',
            '..#...#.#..',
            '..#...#.#..',
            '..#...#.#..',
            '..#...#.#..',
            '..#...#.#..',
            '.#########.',
            '###########',
            '.#.......#.',
            '.#########.']
    # Seen from Helsinki-Strasse: the camera looks east at the long west side and its three towers.
    return {'o': [o], 'p': p, 'v': 83, 'g': mark}
