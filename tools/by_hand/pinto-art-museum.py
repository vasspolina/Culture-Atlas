"""Pintô Art Museum, Antipolo, Rizal: Dr Joven Cuanang's hillside museum on Sierra Madre Street in Grand Heights. Six
whitewashed buildings in an arboretum, designed by the artist Tony Leaño in a mixed Mediterranean, Spanish-mission and
pueblo manner. The Pinto Art Gallery opened about 2000, the museum in 2010, and Gallery 7 (the largest wing) in
January 2020.

Sources: Wikipedia (six buildings on 1.2 ha; architect; dates; no building dimensions), Wikimedia Commons photographs
(the two-storey entrance block with its orange arched gate and bell, the chapel with its bell tower, the amphitheatre
with its round colonnaded stage), Esri World Imagery at zoom 19, and OpenStreetMap (the site outline, way 1299933341,
and buildings 235459964 Pinto Art Gallery, 235459974, 529013507 chapel and 529013509 Museum of Primitive Art).

Positions are read off the aerial image, which lies within about 2 m of the OpenStreetMap outlines, and the mapped
rings are used where they fit it. All heights are estimated from the photographs (one or two storeys, no figure is
published). The large white block at the north-west, with a shallow ridge, is taken to be Gallery 7; it joins a paved
court with a tile-roofed range and a lattice-roofed gallery on its east. The site outline cuts through it, so that
identification is the least certain part. The amphitheatre's grass steps are left out; only its built stage and the
white block behind it are drawn.

The frame is east/north at the pin: `along` runs east, `out` runs south (so -out is north), in metres.
"""


def draw(h):
    s = h.site(90)
    M = 0.289                       # metres per pixel of the zoom-19 tile mosaic
    PIN = (548, 551)                # the pin's pixel in that mosaic

    def P(pts):                     # mosaic pixels to a ring
        return s.ring([((x - PIN[0]) * M, (y - PIN[1]) * M) for x, y in pts])

    def E(pts):                     # east/north metres to a ring
        return s.ring([(e, -n) for e, n in pts])

    parts = []
    add = lambda ring, base, top, roof=0, shape='flat': parts.append(h.part(ring, base, top, roof, shape))

    # Gallery 7, the big white hall at the north-west, shallow gabled roof with its ridge running WNW-ESE
    g7 = P([(115, 217), (247, 242), (220, 350), (87, 324)])
    add(g7, 0, 10, 1.5, 'gabled')
    # the stepped range along its north edge, a storey lower at the uphill side
    add(P([(117, 205), (247, 230), (247, 242), (115, 217)]), 0, 7)
    add(P([(105, 222), (118, 224), (95, 315), (84, 312)]), 0, 5)

    # the court east of it: tile-roofed range on the north, lattice-roofed gallery on the east, a low west arcade
    add(P([(255, 246), (317, 260), (313, 276), (251, 263)]), 0, 6, 1.5, 'gabled')
    add(P([(313, 267), (357, 280), (337, 368), (290, 372)]), 0, 6.5)
    add(P([(250, 262), (262, 265), (240, 350), (228, 347)]), 0, 4)

    # north-central gallery with skylights, and the small pavilion below it
    add(P([(446, 234), (536, 216), (544, 258), (454, 276)]), 0, 6.5)
    add(P([(372, 347), (404, 342), (406, 366), (374, 371)]), 0, 4.5)

    # amphitheatre: the white block on the north rim, its stage rotunda (an arcade under a round terrace), low walls
    add(P([(646, 190), (690, 186), (692, 218), (648, 221)]), 0, 7.5)
    add(P([(690, 188), (712, 188), (712, 203), (690, 203)]), 0, 5)
    add(s.circle((674 - PIN[0]) * M, (264 - PIN[1]) * M, 5.4, 24), 0, 4.5)
    add(P([(622, 270), (656, 268), (656, 286), (622, 288)]), 0, 3.5)
    add(P([(594, 268), (614, 268), (614, 290), (594, 290)]), 0, 3.5)

    # the white building half-way down the slope, and the small tile-roofed house east of it
    add(P([(512, 384), (548, 368), (560, 384), (524, 414), (506, 404)]), 0, 6)
    add(E([(13.1, 50.5), (23.1, 55.8), (28.3, 44.7), (18.2, 40.3)]), 0, 5, 1.5, 'hipped')

    # the old residence by the road (mapped outline), two storeys with a round corner turret
    house = [(-37.8, 4.4), (-30.7, 9.3), (-23.6, 11.9), (-23.9, 14.5), (-22.8, 16.9), (-21.1, 18.0), (-18.6, 18.1),
             (-20.2, 20.6), (-12.5, 25.1), (2.5, -1.3), (-11.5, -9.4), (-15.4, -2.8), (-29.6, -10.4)]
    add(E(house), 0, 6.5)
    add(E([(-25, 8), (-8, 18), (0, 4), (-15, -5)]), 6.5, 8.5, 1.5, 'hipped')
    add(s.circle(-21.0, -16.0, 2.6, 16), 0, 8.5, 2, 'cone')

    # the Pinto Art Gallery, the two-storey entrance block on Sierra Madre Street (mapped outline)
    add(E([(0.4, 6.8), (5.0, -0.8), (26.5, 12.4), (21.9, 20.0)]), 0, 8)
    # the arched entrance gate with its bell, at the street end
    add(E([(-0.6, 3.0), (2.4, -1.8), (4.4, -0.6), (1.4, 4.2)]), 0, 5.5, 1.5, 'gabled')

    # the chapel (mapped outline) with its bell tower at the west corner
    add(E([(5.7, 18.1), (10.0, 19.9), (12.2, 21.3), (10.1, 25.6), (6.1, 24.0), (1.9, 19.2), (4.9, 20.2)]), 0, 5.5, 1.5, 'gabled')
    add(E([(2.0, 19.0), (4.2, 19.6), (3.6, 21.8), (1.4, 21.2)]), 0, 8)

    # the Museum of Primitive Art, the L-shaped wing at the south-west (mapped outline)
    add(E([(-71.3, -17.2), (-61.6, -36.0), (-42.2, -26.0), (-45.9, -18.7), (-57.4, -24.6), (-59.6, -25.8),
           (-65.5, -14.2)]), 0, 5.5)

    # pool pavilion west of the residence
    add(P([(330, 512), (352, 506), (360, 528), (338, 534)]), 0, 3.5)

    outline = [q[0][0] for q in parts if q[1] == 0]
    return {
        'o': outline,
        'p': parts,
        'v': 315,
        'g': [
            '.....#.....',
            '....###....',
            '..#######..',
            '.#########.',
            '.####.####.',
            '.##.....##.',
            '.##.....##.',
            '.##.....##.',
            '.##.....##.',
            '###.....###',
        ],
    }
