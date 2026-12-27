"""Kanta Museum (Gidan Nabame), Argungu: the earth-built palace that Yakubu Nabame raised in 1831, the emirs' seat until 1942
and a museum since 1958 (Turkiye Today, Wikipedia).

The street range of the old palace: domed rooms of moulded earth behind one wall with pinnacles, bent at an angle. The door,
under a panel with crossed swords, stands in the short west face; the longer face runs away from the bend to the south-east.
Behind lies the walled court with round thatched huts.

Sources: photographs of the front (Irene Becker, Flickr, 2011; Nigeria Galleria; Anadolu Agency in Turkiye Today, February
2026) and of the court (the same 2026 set), and three dated Esri satellite pictures. The museum is not mapped, and was found
on the satellite pictures, 1.4 km west of the record's pin: the bent front on the open ground north of the central mosque,
the round huts, the red gabled roof at its south-east end and the pale roofs north of the court all agree with the photographs.
Measured on them, to a metre or two: the plan. Estimated against the door: wall 4.3 m, domes 5.6 m, court wall 2.5 m. The
number and places of the domes follow the photographs and the shading from above; the use and height of the flat
block in the court are guesses. The huts, too small to tell from bushes on the satellite pictures, are left out,
and so is the thatched gatehouse to the left of the front, whose place is not sure.

`along` runs east, `out` runs south.
"""


def draw(h):
    s = h.site(90, 12.74668, 4.52365)
    P = h.part
    q = 0.1333
    at = lambda x, y: ((x - 450) * q, (y - 450) * q)   # from the satellite picture's grid to metres
    R = lambda *pts: s.ring([at(*c) for c in pts])
    west = [(274, 494), (268, 562), (322, 545), (320, 492)]
    south = [(268, 562), (395, 652), (423, 609), (322, 545)]
    north = [(286, 462), (283, 494), (326, 492), (330, 466)]
    p = [P(R(*north), 0, 4.0), P(R(*west), 0, 4.3), P(R(*south), 0, 4.3)]
    # the domes, set back a little from the wall
    for x, y, r, top in ((306, 479, 2.7, 5.4), (296, 522, 2.9, 5.6), (307, 562, 2.9, 5.9), (346, 588, 2.9, 5.7), (386, 616, 2.9, 5.6)):
        a, o = at(x, y)
        p.append(P(s.circle(a, o, r, 24), 3.9, top, round(top - 4.2, 2), 'dome'))
    # the door's surround and panel, the pinnacles, the piers of the long face
    p += [P(R((269, 521), (268, 538), (274, 538), (275, 521)), 0, 4.8)]
    pins = [(277, 496), (272, 519), (271, 540), (271, 561), (302, 584), (332, 605), (363, 627), (393, 648), (289, 465)]
    p += [P(s.circle(*at(x, y), 0.35, 8), 4.0, 5.3, 1.3, 'cone') for x, y in pins]
    p += [P(s.circle(*at(x, y), 0.45, 10), 0, 4.3) for x, y in ((301, 585), (331, 606), (362, 628))]
    # the lower wall on to the red-roofed house, and the one before the north room
    p += [P(R((395, 652), (448, 690), (451, 686), (398, 648)), 0, 2.5), P(R((271, 508), (250, 478), (253, 475), (275, 504)), 0, 2.5)]
    # the flat block in the court
    p.append(P(R((397, 497), (424, 484), (459, 545), (424, 566), (401, 558)), 0, 3.0))
    # Mark: domes and pinnacles over the wall, the door under its panel.
    g = ['..##...##..',
         '#####.#####',
         '###########',
         '####...####',
         '####.#.####',
         '####...####',
         '###########',
         '####...####',
         '####...####',
         '####...####',
         '####...####']
    o = R((286, 462), (283, 494), (274, 494), (268, 562), (395, 652), (423, 609), (322, 545), (320, 492), (326, 492), (330, 466))
    return {'o': [o], 'p': p, 'v': 66, 'g': g}
