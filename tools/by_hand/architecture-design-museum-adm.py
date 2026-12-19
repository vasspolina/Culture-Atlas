"""Architecture & Design Museum, Helsinki: the Korkeavuorenkatu 23 building, formerly the Design Museum (Gustaf Nystrom,
1894 to 1895, built as the Swedish-language school Laroverket for gossar och flickor; the Design Museum's home from
1978; since the 2024 merger with the Museum of Finnish Architecture it is the ADM's building on Korkeavuorenkatu).
The pin and the address stand on this building; the architecture museum's old house at Kasarmikatu 24 is a separate
building at the back of the same block and is not drawn here.

Red-brick neo-Gothic: a raised basement and two storeys in the side wings, and a central block one storey higher whose
front carries five small gables between two corner turrets, with a slim pinnacle either side of the middle gable
(the one with the rose window) and a tall spire on the roof behind.

Sources: OpenStreetMap way 22500092 ("Arkkitehtuuri- ja designmuseo", 3 levels, no heights), whose outline matches
the Bing aerial view and is kept as mapped; photographs on Wikimedia Commons ("Designmuseo 2019", the Korkeavuorenkatu
front from the south-west; "Ullanlinna, Helsinki, Finland - panoramio (3)", the centre head on; "Designmuseo Helsinki
2022-09-18 01", the front from below); the Bing aerial, which shows hipped roofs on the two wings with ridges running
back from the street, and a larger hipped roof over the centre.

Published: the plan, from the mapped outline: 41.7 m along Korkeavuorenkatu, the wings 10.6 m (south) and 9.8 m
(north) wide and about 23 m deep, the centre 21.3 m wide, 1 m proud of the front and 26-27 m deep. Estimated from the
photographs (the 41.7 m front as the scale): wing cornice 15 m and wing roofs to 17.5 m; centre walls 16 m, its five
front gables to 19 to 19.5 m, its hipped roof to 21 m; the corner turrets to 22.5 m, the two pinnacles to 21 m; the
spire from a small lantern at 19 to 21.5 m up to 28.5 m. The gable widths are read off the head-on view.

`along` runs north up Korkeavuorenkatu along the main front (bearing 356.3) from the south-west corner; `out` runs
east, into the block. The front is out = 0 (the centre's face out = -1), the back out = 22.7 to 26.1.
"""

OUTLINE = [[[24.9463625, 60.1632669], [24.9467765, 60.1632802], [24.9467852, 60.1632132], [24.9467871, 60.1631986],
            [24.9468454, 60.1632004], [24.9468711, 60.1630036], [24.946809, 60.1630016], [24.9468214, 60.1629063],
            [24.9464401, 60.162894], [24.9464132, 60.1628931], [24.9464008, 60.1629883], [24.9463831, 60.1629878],
            [24.9463746, 60.1630537], [24.946372, 60.1630737], [24.9463689, 60.163097], [24.9463582, 60.1631789],
            [24.9463739, 60.1631794], [24.9463641, 60.1632546], [24.9463625, 60.1632669]]]


def draw(h):
    s = h.site(356.3, 60.1628931, 24.9464132)
    part = h.part
    p = []
    # The two side wings: raised basement and two storeys, hipped roofs running back from the street.
    p.append(part(s.box(0.0, 10.6, 0.0, 22.7), 0, 17.5, 2.5, 'hipped'))       # south wing
    p.append(part(s.box(31.9, 41.7, 0.0, 22.9), 0, 17.5, 2.5, 'hipped'))      # north wing
    # The central block, a storey higher, under one large hipped roof.
    p.append(part(s.box(10.6, 31.9, -1.0, 26.1), 0, 21.0, 5.0, 'hipped'))
    # Its five front gables, ridges running back into the roof; the middle one (the rose window) wider and higher.
    for a0, a1, top in ((12.6, 15.85, 19.0), (15.85, 19.15, 19.0), (19.15, 23.35, 19.5),
                        (23.35, 26.65, 19.0), (26.65, 29.9, 19.0)):
        p.append(part(s.box(a0, a1, -1.0, 4.5), 15.0, top, top - 16.0, 'gabled'))
    # The corner turrets of the centre, with their pointed caps.
    for a0, a1 in ((10.6, 12.6), (29.9, 31.9)):
        p.append(part(s.box(a0, a1, -1.4, 0.8), 0, 17.0))
        p.append(part(s.box(a0, a1, -1.4, 0.8), 17.0, 22.5, 5.5, 'pyramidal'))
    # The two slim pinnacles either side of the middle gable.
    for a in (19.15, 23.35):
        p.append(part(s.box(a - 0.5, a + 0.5, -1.3, -0.3), 15.0, 21.0, 4.0, 'pyramidal'))
    # The spire on the roof behind the middle gable: a small lantern and its tall point.
    p.append(part(s.box(19.9, 22.7, 5.0, 7.8), 18.0, 21.5))
    p.append(part(s.box(20.2, 22.4, 5.3, 7.5), 21.5, 28.5, 7.0, 'pyramidal'))
    mark = ['.....#.....',
            '.....#.....',
            '..#.###.#..',
            '..#######..',
            '..##.#.##..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#####.#####']
    return {'o': OUTLINE, 'p': p, 'v': 86.3, 'g': mark}
