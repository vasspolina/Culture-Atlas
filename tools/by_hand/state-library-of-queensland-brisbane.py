"""State Library of Queensland, Stanley Place, Kurilpa Point, South Brisbane (Robin Gibson and Partners, 1988, the
Cultural Centre's fourth stage; rebuilt and doubled by Donovan Hill with Peddle Thorp, 2004 to 2006, the Millennium
Library Project).

From the views on Wikimedia Commons: "Exterior of the State Library of Queensland, 2021.jpg" and "SLQ exterior from
SW 1.jpg" (the fin-clad wing and the open entrance room at the south corner), "Southern end of the State Library of
Queensland.jpg" (the white framed box on the Stanley Place end beside Gibson's concrete), "Stanley Place State Library
of Queensland.jpg" (the whole Grey Street front), "Northern end of the State Library of Queensland.jpg", "Riverside view
State Library of Queensland.JPG" and "Gallery of Modern Art (right) and State Library of Queensland (left) from Kurilpa
Bridge.JPG" (the river front: Gibson's concrete floors under a glazed top floor and a thin overhanging roof, the red
box over the river stairs); Esri World Imagery of the roofs; the Wikipedia article (five floors, 28,000 m2, Gibson's
C-shaped plan kept, a fifth floor and a river-facing addition built in 2006) and ArchitectureAU (the new wing lines up
with the Art Gallery's Watermall as the Knowledge Walk; the collection sits on the upper floors over open public lower
floors). Published: five floors. No height is published. Estimated from the photographs and the storeys, above the
Stanley Place forecourt: the green concrete base 11 m; the fin-clad wing's roof 22 m, its fins rising 1 to 2 m above
it and to 27 m in the cluster at the south corner; the glazed Knowledge Walk roof 19 m (it lies in the wing's shadow in
the imagery); Gibson's concrete 16.5 m, his glazed top floor to 21 m and its roof slab 22 m; the raised roof light over
the middle 23.5 m; the white box 11 to 20.5 m; the red box 4.5 to 13.5 m; the river stairs and decks 1 to 5 m. The
ground is OpenStreetMap's outline of the library (way 146305691), whose rectangles the roofs in the imagery follow (the
imagery sits about 5 m further north-west, taken here as the imagery's shift). The division between the wing (cream
roof) and Gibson's building (white roof), the atrium, the white box and the red box are read from the imagery.
`along` runs up the Grey Street front (bearing 328.7) from the library's south corner on Stanley Place towards the
Gallery of Modern Art; `out` runs from the Grey Street front towards the river. The Stanley Place end is at along = 0
(Gibson's part at 5), the north-west end at 90.5; the river front at out = 70.
"""


def draw(h):
    s = h.site(328.7, -27.4717394, 153.0180898)
    part = h.part
    box = s.box
    p = []
    # The new wing on Grey Street, its green concrete base, with the open entrance room cut out of the south corner:
    # a wall at the corner, the café terrace slab half way up, the room open to the plaza under the fin-clad floors.
    p.append(part(box(8, 90.6, 0, 18), 0, 11.0))
    p.append(part(box(8, 84.4, 18, 30.4), 0, 11.0))
    p.append(part(box(0, 8, 0, 6.5), 0, 11.0))
    p.append(part(box(4.5, 8, 6.5, 19), 0, 4.5))
    p.append(part(box(0, 8, 6.5, 19), 4.5, 7.0))
    # The fin-clad upper floors over the base, the full length of Grey Street; the glazed roof of the Knowledge Walk in
    # the middle, lower, between the wing and Gibson's building.
    p.append(part(box(0, 90.6, 0, 13), 11.0, 22.0))
    p.append(part(box(0, 26.4, 13, 19), 11.0, 22.0))
    p.append(part(box(62, 90.6, 13, 18), 11.0, 22.0))
    p.append(part(box(62, 84.4, 18, 30.4), 11.0, 22.0))
    p.append(part(box(8, 26.4, 19, 30.4), 11.0, 22.0))
    p.append(part(box(26.4, 62, 13, 34.6), 11.0, 19.0))
    # The fins: a skin a little proud of the wing on Grey Street and on the Stanley Place end, its top ragged, rising to
    # the tall cluster at the south corner.
    fins = [(0, 4, 25.0), (4, 10, 24.0), (10, 17, 23.2), (17, 24, 23.9), (24, 31, 23.0), (31, 38, 23.7), (38, 45, 23.1),
            (45, 52, 23.8), (52, 59, 23.0), (59, 66, 23.6), (66, 73, 23.1), (73, 80, 23.8), (80, 86, 23.0), (86, 90.6, 23.5)]
    for a0, a1, top in fins:
        p.append(part(box(a0, a1, -1.5, 0), 10.5, top))
    for o0, o1, top in ((0, 4, 25.0), (4, 8, 27.0), (8, 12, 24.5), (12, 19, 23.5)):
        p.append(part(box(-1.5, 0, o0, o1), 10.5, top))
    # The white framed box that looks out over Stanley Place: a floor slab, two side walls, a roof slab, open between.
    p.append(part(box(-0.1, 8, 19, 32), 0, 11.0))
    p.append(part(box(-2, 8, 19, 32), 11.0, 12.5))
    p.append(part(box(-2, 8, 19, 20.5), 12.5, 18.5))
    p.append(part(box(-2, 8, 30.5, 32), 12.5, 18.5))
    p.append(part(box(-2, 8, 19, 32), 18.5, 20.5))
    # Gibson's building on the river side: the concrete floors, the glazed top floor set in, the thin roof slab that
    # overhangs it, and the raised roof light over the middle reading rooms.
    p.append(part(box(5, 90.5, 30.4, 70), 0, 16.5))
    p.append(part(box(6, 89.5, 31, 69), 16.5, 21.0))
    p.append(part(box(4, 91.5, 30.4, 71.5), 21.0, 22.0))
    p.append(part(box(22.4, 72, 30.4, 47), 22.0, 23.5))
    # On the river: the stepped River Stairs at the south end, the red box over a deck, the low deck to the north.
    p.append(part(box(5, 25.3, 70, 72.5), 0, 4.0))
    p.append(part(box(5, 25.3, 72.5, 75.3), 0, 2.5))
    p.append(part(box(5, 25.3, 75.3, 78.2), 0, 1.2))
    p.append(part(box(47, 62, 70, 79), 0, 3.0))
    p.append(part(box(47, 57, 70, 78.5), 4.5, 13.5))
    p.append(part(box(70.1, 90.4, 70, 75.5), 0, 5.0))
    # On Grey Street, below the wing: the low pavilion and the wall that closes the garden court.
    p.append(part(box(47.2, 61.3, -19.5, 0), 0, 5.0))
    p.append(part(box(61.3, 90.3, -19.5, -16.6), 0, 3.0))
    # The ground the building stands on, as OpenStreetMap outlines it.
    outline = [[153.0180898, -27.4717394], [153.0178949, -27.4714541], [153.0178428, -27.4713761],
               [153.017672, -27.4714675], [153.0174471, -27.4711368], [153.0174711, -27.4711239],
               [153.0176224, -27.4713467], [153.0177702, -27.4712676], [153.0176165, -27.4710414],
               [153.0177706, -27.4709589], [153.0178033, -27.471007], [153.0178527, -27.4709802],
               [153.0179086, -27.4709506], [153.0178761, -27.4709029], [153.0182678, -27.4706932],
               [153.0183741, -27.4708495], [153.0183225, -27.4708771], [153.0183649, -27.4709396],
               [153.0184481, -27.4708951], [153.0185265, -27.4710103], [153.0184479, -27.4710524],
               [153.0185613, -27.471219], [153.0186337, -27.4711802], [153.0187399, -27.4713364],
               [153.0183305, -27.4715556], [153.0183579, -27.4715959], [153.0182972, -27.4716284],
               [153.0180898, -27.4717394]]
    # Its mark: the fin-clad wing with its ragged top and the tall cluster at the corner, over the green base and the
    # open entrance room with its terrace.
    mark = ['........#..',
            '....#..##..',
            '.#.####.##.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#####....##',
            '#####.####.',
            '#####....##']
    # Seen from the forecourt south of the library, as in the photographs: the camera looks just east of north up the Grey Street
    # front at the south corner, with the entrance room facing it.
    return {'o': [outline], 'p': p, 'v': 10, 'g': mark}
