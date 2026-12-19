"""Currier Museum of Art, 150 Ash Street, Manchester, New Hampshire (Tilton & Githens, 1929; north pavilions Hardy
Holzman Pfeiffer, 1982; south addition with the Winter Garden and the north lobby, Ann Beha Architects, 2008).

The Zimmerman and Kalil houses (Frank Lloyd Wright), which the museum owns, are a separate record and are not drawn.

Sources: Esri World Imagery at zoom 19 laid on this frame (the plan of every part); the photographs on Wikimedia Commons
"ManchesterNH CurrierMuseumExterior.jpg" and "Currier Front.jpg" (the north side: two buff-brick pavilions with low
hipped glass roofs, a glazed lobby between them, the 1929 building's tile roof behind) and "Currier Art Museum,
Manchester, NH MG 2792.JPG"; Ann Beha's east elevation and a photograph of the terracotta-and-glass south addition
on ArchDaily. OpenStreetMap's single outline (2 levels, flat) is drawn about 4 m east of where the imagery and the
mapped streets put the building, so the plan here is taken from the imagery, which lines up with Ash, Beech and
Orange Streets.

Published: the dates and architects; the 2008 addition's 33,000 sq ft. Estimated: every height, scaled from the
east elevation using the plan depths (the 1929 building's eaves about 10.3 m and its roof about 13 m, the pavilions
8 m with roofs to about 10 m, the south addition about 10.5 m) and from the people in the photographs (the lobby).

`along` runs east, with Orange Street (bearing 82.5); `out` runs south, from the north entrance plaza (out = -42)
towards Orange Street (out = 25.6).
"""


def draw(h):
    s = h.site(82.5)
    part = h.part
    p = []
    # The 1929 building: brick walls under a low tile roof that steps in to a broad flat skylight, and a small lantern.
    p.append(part(s.box(-22.5, 12.5, -21.5, 0), 0, 10.3))
    p.append(part(s.box(-21.2, 11.2, -20.2, -1.3), 10.3, 11.4))
    p.append(part(s.box(-19.9, 9.9, -18.9, -2.6), 11.4, 12.2))
    p.append(part(s.box(-10.0, -2.0, -12.5, -9.4), 12.2, 13.2))
    # The 1982 pavilions on the north, buff brick under low hipped glass roofs.
    for a0, a1 in ((-30.2, -17.8), (8.8, 21.0)):
        p.append(part(s.box(a0, a1, -42.0, -22.2), 0, 10.2, 2.2, 'hipped'))
    # The 2008 lobby between them, glazed, set back from the pavilions' fronts.
    p.append(part(s.box(-17.8, 8.8, -38.0, -20.5), 0, 6.5))
    # A low wing behind the west pavilion.
    p.append(part(s.box(-30.0, -22.5, -22.2, -17.5), 0, 4.0))
    # The 2008 south addition: two terracotta gallery blocks, the Winter Garden between them against the 1929 building's
    # old south front, with three skylights, and a lower glazed bar along the Orange Street side.
    p.append(part(s.box(-31.9, -20.0, 0, 25.6), 0, 10.5))
    p.append(part(s.box(10.0, 20.0, 0, 25.6), 0, 10.5))
    p.append(part(s.box(-20.0, 10.0, 0, 21.0), 0, 11.0))
    p.append(part(s.box(-20.0, 10.0, 21.0, 25.6), 0, 8.0))
    for o0, o1 in ((3.8, 7.3), (8.8, 12.5), (14.4, 18.1)):
        p.append(part(s.box(-10.6, -0.6, o0, o1), 11.0, 12.2))
    outline = s.ring([(-30.2, -42.0), (-17.8, -42.0), (-17.8, -38.0), (8.8, -38.0), (8.8, -42.0), (21.0, -42.0),
                      (21.0, -22.2), (12.5, -22.2), (12.5, 0), (20.0, 0), (20.0, 25.6), (-31.9, 25.6), (-31.9, 0),
                      (-22.5, 0), (-22.5, -17.5), (-30.2, -17.5)])
    # Its mark: the north front, two hipped pavilions and the glazed lobby, the 1929 roof rising behind.
    mark = ['...#####...',
            '..#######..',
            '.#.#...#.#.',
            '###.....###',
            '###########',
            '###.#.#.###',
            '###.#.#.###',
            '###########']
    # Seen from the north entrance plaza, as in the photographs: the camera looks south.
    return {'o': [outline], 'p': p, 'v': 172.5, 'g': mark}
