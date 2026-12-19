"""Pitt Rivers Museum, Parks Road, Oxford (T. N. Deane & Son, with Thomas Manly Deane, built 1885 to 1886 against the
back of the Oxford University Museum of Natural History; reroofed in slate 1998 to 2000; research centre, stairs and
Balfour Library added on its south side by Pringle Richards Sharratt, 2005 to 2007).

No mapped file. The outline is OpenStreetMap's way 99873920 "Pitt Rivers Museum", read from the OSM API: it covers the
1880s hall and the 2006 extension, and its west side is the east side of the Natural History Museum (way 25999883,
the same nodes). The Natural History Museum is NOT drawn here: no other file draws it, and it is a separate building,
the one visitors walk through to reach this hall. This file's frame starts at the shared north-west corner and runs
along the shared wall, so a later drawing of that museum can take the same wall (along = 0) and meet this one exactly.

Sources: the Pitt Rivers Museum Conservation Plan (Oxford University Estates Services, May 2012) and the Grade I
listing text: a pitched-roof hall of seven bays with a nave and an aisle on each side, two galleries round the court,
the court's long sides to the north and south, the entrance from the Natural History Museum at the west end and the
totem pole at the east end; yellow brick, the north elevation (the only exposed one, on Dorothy Hodgkin Road) seven
windowless bays of blind arcading; a sharply pitched slate roof, now without rooflights, with galvanised walkways
(2009), its gables rising above the buildings that abut it; the extension of 2005 to 2007 along the south side.
Pringle Richards Sharratt's page: 2,100 sq m, a steep roof with a large rooflight at the top. From aerial imagery
(Google and Bing, read in this frame): the hall's single slate roof with its ridge running east-west and two walkway
lines, and south of it the extension's hipped metal roof with a glazed rooflight on the ridge. Interior photograph
looking east (Wikimedia Commons, "Pitt Rivers Museum (64525p).jpg").

Published: the breadth of 76 ft (23 m) and a length cut to about 98 ft (30 m) in 1884 (the museum's own history
pages); first gallery 16 ft and upper gallery 12 ft above it. Estimated: the hall's eaves 12.5 m and its ridge 24 m;
the extension's eaves 14 m, its hipped roof to 21 m and the rooflight to 22 m; the low pieces at its south corners
6 to 8 m. The aerial views lean (the camera stood to the south), so the roof lines were read back to their walls with
the heights above.

`along` runs east-north-east (bearing 69.1), from the Natural History Museum's back wall towards the Anatomy
building, the hall's long axis; `out` runs south-south-east. The hall stands at along 0 to 29.5, out 0 to 22.5 (ridge
at out 11.25), the extension at out 22.5 to 47.2. The pin (along 15, out 25) stands on the extension, 14 m south of
the middle of the hall.
"""


def draw(h):
    s = h.site(69.1, 51.7589248, -1.2553942)
    part = h.part
    p = []
    L = 29.5          # the hall's length, west wall (shared with the Natural History Museum) to east gable
    B = 22.5          # the hall's breadth, north wall to the south wall behind the extension
    # The hall: brick walls to the eaves, then the sharply pitched slate roof, ridge east-west, gabled at both ends.
    p.append(part(s.box(0, L, 0, B), 0, 24.0, 11.5, 'gabled'))
    # The north elevation's seven bays of blind arcading, as shallow piers along the wall.
    for i in range(8):
        a = i * L / 7
        p.append(part(s.box(max(0, a - 0.4), min(L, a + 0.4), -0.5, 0), 0, 12.5))
    # The modern brick chimney at the east end of the north side.
    p.append(part(s.box(26.0, 27.6, 0.6, 2.2), 12.0, 17.0))
    # The 2006 extension: three floors of stone walls under a steep hipped metal roof with a rooflight on the ridge.
    p.append(part(s.box(0, L, B, 47.2), 0, 21.0, 7.0, 'hipped'))
    p.append(part(s.box(10.5, 22.0, 32.0, 37.5), 19.5, 22.0))
    # Low pieces at its south corners, between it and Robinson Close.
    p.append(part(s.box(0, 4.8, 47.2, 50.7), 0, 6.0))
    p.append(part(s.box(18.7, 29.3, 47.2, 50.5), 0, 7.0))
    p.append(part(s.box(22.0, 26.5, 47.2, 50.0), 7.0, 9.0))
    # The ground it covers: OpenStreetMap's outline of the museum.
    outline = [[-1.2553942, 51.7589248], [-1.2551314, 51.758499], [-1.2550663, 51.7585151], [-1.2550842, 51.7585446],
               [-1.2550593, 51.7585497], [-1.2548962, 51.7585884], [-1.2548793, 51.7585605], [-1.2547347, 51.7585941],
               [-1.2549935, 51.7590203], [-1.2553586, 51.7589333], [-1.2553942, 51.7589248]]
    # Its mark: the court seen from the entrance, the pointed roof over two tiers of galleries, the totem pole between.
    mark = ['.....#.....',
            '....#.#....',
            '...#...#...',
            '..#..#..#..',
            '.#..#.#..#.',
            '#..#.#.#..#',
            '###########',
            '#..#.#.#..#',
            '###########',
            '#..#.#.#..#',
            '###########']
    # Seen from Dorothy Hodgkin Road, looking south-south-east at the north elevation, the only side not built against.
    return {'o': [outline], 'p': p, 'v': 159, 'g': mark}
