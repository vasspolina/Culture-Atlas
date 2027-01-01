"""Museo de Itaipu Tierra Guarani, in the Itaipu Binacional grounds at Hernandarias. Opened in 1979 and fully
refitted in 2012, when the front got its present look.

From press and tourist-board photographs of the entrance (the museum's name on the brown wall by the door), and
Esri's imagery. A long low hall under two strips of white metal roof, side-on to the drive. At the middle of the
front a flat slatted canopy stands high over the door on thin white posts; a low flat canopy on posts runs from it
along the front to the south. The hall is the white roof in the imagery, 63 by 31 m; OpenStreetMap's outline (way
427825643) is a little larger and takes in the forecourt. Heights are read from the door in the photographs: the
front wall a little over two doors, the high canopy about three and a half. Nothing of the hall shows above the
front wall, so its roof is drawn flat at the wall's height; the back and the ends are known only from above.
`along` runs south-south-east with the front, `out` runs west-south-west, into the hall, from the pin (on the drive).
"""


def draw(h):
    s = h.site(147)
    part = h.part
    p = []
    p.append(part(s.box(-33.0, 30.0, 14.0, 45.0), 0, 5.8))
    # The high slatted canopy over the door and its posts.
    p.append(part(s.box(-9.0, 5.0, 6.5, 16.0), 8.4, 8.8))
    for a in (-8.4, -2.0, 4.4):
        p.append(part(s.box(a - 0.2, a + 0.2, 7.0, 7.4), 0, 8.4))
    # The low canopy along the front.
    p.append(part(s.box(5.0, 23.0, 9.0, 14.0), 3.3, 3.7))
    for a in (8.0, 12.8, 17.6, 22.4):
        p.append(part(s.box(a - 0.15, a + 0.15, 9.3, 9.6), 0, 3.3))
    mark = ['.#########.',
            '.#.......#.',
            '.#.......#.',
            '###########',
            '#...###...#',
            '#...###...#']
    o = [s.ring([(-33.0, 14.0), (-9.0, 14.0), (-9.0, 6.5), (5.0, 6.5), (5.0, 9.0), (23.0, 9.0), (23.0, 14.0),
                 (30.0, 14.0), (30.0, 45.0), (-33.0, 45.0)])]
    # From the drive, a little from the north, towards the door.
    return {'o': o, 'p': p, 'v': 225, 'g': mark}
