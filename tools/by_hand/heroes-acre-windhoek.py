"""Heroes' Acre, Windhoek (designed and built by North Korea's Mansudae Overseas Projects; opened 26 August 2002).

The national war memorial, built into the hills about 10 km south of the city off the B1: a symmetric polygon of
terraces climbing a hillside to a white marble obelisk, with the bronze Unknown Soldier on a black granite plinth in
front of it and a curved wall of bronze reliefs behind it. At the foot are a parade ground and a grandstand for 5000.
Two small white pavilions with orange roofs flank the obelisk. Between the parade ground and the tomb terraces is a
black granite terrace bearing a large bronze cross relief, with the eternal flame in front of it. The tombs (174 places)
stand in rows across three groups of terraces, split by a central stair.

Sources: English Wikipedia (layout, grandstand, 174 tombs); namibian.org (site 287 m by 134 m, statue 8 m);
dark-tourism.com (obelisk 34 m, statue 8 m, curved relief wall behind the obelisk); Wikidata Q5743019 gives 15 m,
which the photographs do not support: beside the 8 m soldier the obelisk stands about four times as tall.
OpenStreetMap ways 120802721 (the terraced polygon), 725276144 (the obelisk terrace), 691038071 (the paved ground
behind it), 691038075 (the curved wall), 691038073 and 691038074 (the two pavilions), and the obelisk, statue and
flame nodes; Esri World Imagery (the grandstand and parade ground, the three groups of tomb rows, the black terrace
with the cross); Wikimedia Commons photographs "Heldenacker Namibia Vogelperspektive. 2017.jpg" (aerial view from
the north-west: the terraces, the obelisk, the two pavilions), "Namibia Heroes Acre.jpg" (from the flame up the axis:
the cross, the terraces, the soldier before the obelisk) and "Namibia Heroes Acre (92343).jpg" (the soldier on his
plinth, the relief wall to one side).

Published: the obelisk (34 m), the statue (8 m), the site's size. Estimated: the obelisk's taper (about 5.6 m square
at the foot, 3.4 m under a 3 m pyramidion); the plinth (6 m square, 3.5 m); the relief wall (6 m); the pavilions
(5 m to the ridge). The hill is not drawn as terrain: the terraces stand as solid steps from the map, and their rise
is compressed to 8 m at the obelisk terrace (the real climb is larger) so that the stepped rows read without lifting
the obelisk far off the map. The grandstand's four tiers (to 6 m) are estimated from the imagery.

`along` runs down the memorial's axis from the obelisk toward the parade ground (north-north-west, bearing 348.7),
from the axis point beside the obelisk (OpenStreetMap's obelisk node lies about 3 m east of the axis); `out` runs
square to it, to the east-north-east. The obelisk is at along 0, the top of the terraces at 41.5, the flame terrace
from 141 to 182, the parade ground to 220 and the grandstand to 258.
"""


def draw(h):
    s = h.site(348.7, -22.663756, 17.078205)
    part = h.part
    p = []

    def trap(a0, a1, w0, w1):
        """A strip across the axis from along a0 to a1, half as wide as w0 at a0 and w1 at a1."""
        return s.ring([(a0, -w0), (a1, -w1), (a1, w1), (a0, w0)])

    def hw(a):
        """Half the width of the terraced polygon (OpenStreetMap way 120802721) at along a."""
        if a <= 141:
            return 22.8 + (a - 41.5) * 0.389
        return 61.5 - (a - 141) * 0.85

    # The parade ground, paved, at the foot.
    p.append(part(trap(180.5, 220, 28, 28), 0, 0.2))
    # The grandstand: four tiers rising away from the parade ground, on its six-sided plan.
    def gs(a):
        return 28 + (a - 220) / 19 * 20.5 if a <= 239 else 48.5 - (a - 239) / 19 * 16.5
    for i, (a0, a1) in enumerate(((220, 230), (230, 239), (239, 249), (249, 258))):
        p.append(part(trap(a0, a1, gs(a0), gs(a1)), 0, 1.5 * (i + 1)))
    # The flame terrace with its black granite floor and side blocks. (The path that runs round the terraces, on the
    # slope of the hill, is left as ground: it is inside the outline.)
    p.append(part(trap(141, 182, 39, 18), 0, 1.2))
    p.append(part(s.box(140, 164, -19, 19), 1.2, 1.6))
    p.append(part(s.box(145, 160, -42, -27), 1.2, 2.2))
    p.append(part(s.box(145, 160, 27, 42), 1.2, 2.2))
    # The tomb terraces: three groups of rows, each row a step up toward the obelisk, set in from the path.
    rows = [(140, 131.5), (131.5, 123), (123, 114.5), (114.5, 104),      # the lower group, four rows
            (104, 95), (95, 86), (86, 75),                                 # the middle group, three rows
            (75, 66), (66, 56), (56, 46)]                                  # the upper group, three rows
    for i, (a1, a0) in enumerate(rows):
        p.append(part(trap(a0, a1, hw(a0) - 6.5, hw(a1) - 6.5), 0, round(1.8 + 0.6 * i, 1)))
    p.append(part(trap(41.5, 46, hw(41.5) - 2, hw(46) - 2), 0, 7.6))
    # The obelisk terrace, with its two pavilion bays, and the paved ground behind the relief wall.
    p.append(part(s.ring([(41.5, -22.5), (25, -16), (12, -18), (-1, -18), (-1, -27), (-11, -27), (-12, -18),
                          (-12, 18), (-11, 26), (-1, 26), (-1, 18), (12, 18), (25, 16), (41.5, 22.5)]), 0, 8.0))
    p.append(part(s.ring([(-12, -18.5), (-18.7, -18.7), (-24, -11), (-28.3, 0), (-24.7, 9.7), (-18.1, 20.7),
                          (-12, 20.8)]), 0, 8.0))
    # The two pavilions beside the obelisk: white boxes under orange hipped roofs.
    p.append(part(s.box(-9.9, -2.3, 15.6, 25.0), 8.0, 13.0, 2.0, 'hipped'))
    p.append(part(s.box(-8.9, -2.0, -25.9, -15.1), 8.0, 13.0, 2.0, 'hipped'))
    # The curved wall of bronze reliefs behind the obelisk.
    p.append(part(s.arc(-8.1, 0, 15.6, 16.6, 120, 241.6), 8.0, 14.0))
    # The obelisk: a low pedestal, the tapering marble shaft in five stages, and the pyramidion, 34 m above its terrace.
    p.append(part(s.box(-4.5, 4.5, -4.5, 4.5), 8.0, 9.5))
    z, w = 9.5, 2.8
    for top in (15.5, 21.5, 27.5, 33.5, 39.0):
        p.append(part(s.box(-w, w, -w, w), z, top))
        z, w = top, round(w - 0.22, 2)
    p.append(part(s.box(-w, w, -w, w), z, 42.0, 3.0, 'pyramidal'))
    # The Unknown Soldier: the black granite plinth in front of the obelisk and the 8 m bronze figure, arm raised.
    p.append(part(s.box(5.0, 11.0, -3.0, 3.0), 8.0, 10.0))
    p.append(part(s.box(5.6, 10.4, -2.4, 2.4), 10.0, 11.5))
    p.append(part(s.box(7.0, 9.0, -1.3, 1.3), 11.5, 17.5))
    p.append(part(s.box(7.3, 8.7, -0.8, 0.8), 17.5, 19.5, 0.8, 'hipped'))
    p.append(part(s.box(7.4, 8.6, -2.3, -1.3), 16.5, 20.0))

    # The ground the memorial covers: grandstand, parade ground, terraces, obelisk terrace and the ground behind it.
    outline = s.ring([(258.4, -30.8), (239.5, -48.6), (221.4, -28.3), (180.5, -28.0), (141, -61.5), (41.5, -22.8),
                      (25, -16), (12, -18), (-1, -18), (-1, -27), (-11, -27), (-12, -18.5), (-18.7, -18.7), (-24, -11),
                      (-28.3, 0), (-24.7, 9.7), (-18.1, 20.7), (-12, 20.8), (-11, 26), (-1, 26), (-1, 18), (12, 18),
                      (25, 16), (41.5, 22.8), (141, 61.5), (180.5, 28.0), (218.4, 28.7), (237.6, 49.4), (256.8, 33.5)])
    # Its mark: the obelisk with the soldier before it, the pavilions at its sides, the terraces spreading below.
    mark = ['.....#.....',
            '....###....',
            '....###....',
            '....###....',
            '....###....',
            '....###....',
            '.##.###.##.',
            '.#########.',
            '...........',
            '###########',
            '###########']
    # Seen from the parade ground, looking up the axis to the obelisk (south-south-east).
    return {'o': [outline], 'p': p, 'v': 169, 'g': mark}
