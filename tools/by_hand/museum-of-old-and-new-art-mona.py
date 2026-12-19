"""Museum of Old and New Art (MONA), 655 Main Road, Berriedale, on the tip of the Berriedale peninsula in the River
Derwent (Nonda Katsalidis of Fender Katsalidis, opened 21 January 2011; the Pharos wing by the same practice, opened
26 December 2017; built round two houses by Roy Grounds, the Courtyard House and the Round House).

The museum itself is underground: from the entrance a spiral stair leads down to three levels of galleries cut into
the Triassic sandstone of the peninsula, the lowest (the Void) beside a sandstone wall about 12 m high. Those levels,
their tunnels and the stair are left out; only what stands in the open is drawn. Above ground the visitor finds a
plaza on the cliff top with a tennis court, James Turrell's Amarna (an open canopy on thin posts with an aperture in
it), a ticket kiosk, and Roy Grounds' Courtyard House, whose mirror-clad front to the court is the museum's entrance.
On the river side the upper galleries come out of the cliff as a row of volumes faced with waffle concrete and rusted
Corten steel, with planted roofs, a tapered Corten volume between them and Corten walls rising above them.

Sources: OpenStreetMap (the museum's area, the Courtyard House, Amarna, the Pharos wing, the Round House, called the
Round Library there, the ticket kiosk, the ferry shelter and four of the MONA Pavilions); Esri World Imagery at about
0.2 m a pixel (the planted roofs and Corten rims along the cliff top, the court, the kiosk, the lift head); the
photograph from the river on Wikimedia Commons, "James Turrell's Amarna at Mona 2015.jpg" (the facade: two waffle
walls, the tapered Corten volume, the Corten walls above, Amarna's canopy at the top left); the museum's ferry page
(99 steps from the jetty to the entrance); press on the Pharos wing (a 14 m inverted parabola at its front).

Published: the 99 steps (so the plaza stands roughly 15 m above the water). Everything else is estimated. The flat map
cannot show the cliff, so the two levels are drawn each from its own ground: the cliff-face volumes stand from the
river bank, the waffle walls 11 m and the Corten walls and the tapered volume 13.5 to 14.5 m high, which is how they
read from the river; the buildings on the plaza stand from the plaza: the Courtyard House 4 m, its entrance wing
3.6 m, the kiosk 3.5 m, Amarna's canopy at 4.5 m on posts, the lift head 4 m. The Pharos wing on the water 11 m with
its roof stepping down to the river; the Round House 6 m with a lantern; the pavilions 4.5 m.

`along` runs east (bearing 90) and `out` runs south, towards the river, in metres from the pin, which stands on the
tennis court in the middle of the plaza; the cliff top is at out = 20 to 25. The Courtyard House is laid out in its own
frame (bearing 82.8), square to its walls.
"""


def draw(h):
    s = h.site(90)
    part = h.part

    def R(pts):
        # a ring from points in metres east and north of the pin
        return s.ring([(e, -n) for e, n in pts])

    def B(e0, e1, n0, n1):
        return R([(e0, n0), (e1, n0), (e1, n1), (e0, n1)])

    p = []
    # The cliff face, west to east, as seen from the river. Under Amarna and west of it: a block with lit waffle glazing,
    # and at its foot a lower Corten volume.
    p.append(part(R([(-92, -12), (-75, -26), (-62, -24), (-63, -16), (-71.4, -19.2)]), 0, 13.5))
    p.append(part(B(-82, -50, -29, -23), 0, 5.0))
    # The long waffle wall under the first planted roofs, and the Corten wall above it at the plaza's edge.
    p.append(part(R([(-63, -5), (-12, -4), (-14, -11), (-12, -21), (-63, -23)]), 0, 11.0))
    p.append(part(B(-63, -12, -5, -1.5), 0, 14.5))
    p.append(part(R([(-41, -5), (-30, -5), (-30, -21), (-38, -22)]), 0, 13.0))
    # The tapered Corten volume under the lawn's southern point.
    p.append(part(R([(-8, -14), (8, -12), (7, -23), (-3, -24)]), 0, 9.0))
    p.append(part(R([(-6, -14), (7, -12.5), (6, -21), (-2, -22)]), 9.0, 13.5))
    # The second waffle wall under the eastern planted roofs, the Corten wall behind it, and the Corten box at the
    # east end.
    p.append(part(R([(8, -2), (44, 2), (44, -15), (30, -18), (10, -18)]), 0, 11.0))
    p.append(part(R([(8, -2), (44, 2), (44, 5.5), (8, 1.5)]), 0, 13.5))
    p.append(part(R([(44, 5.5), (56, 5), (55, -6), (44, -15)]), 0, 14.0))

    # On the plaza. Roy Grounds' Courtyard House: four wings round an open court, the eastern bay, and the low entrance
    # wing whose mirrored wall faces the tennis court.
    c = h.site(82.8)
    p.append(part(c.box(18.7, 28, -31.2, -8.3), 0, 4.0))
    p.append(part(c.box(41, 49.3, -31.2, -8.3), 0, 4.0))
    p.append(part(c.box(28, 41, -18, -8.3), 0, 4.0))
    p.append(part(c.box(28, 41, -31.2, -29), 0, 4.0))
    p.append(part(c.box(49.3, 53.7, -15.3, -8.3), 0, 4.0))
    p.append(part(c.box(5.9, 18.7, -31.2, -25), 0, 3.6))
    # The ticket kiosk by the court, and the head of the lift from the jetty.
    p.append(part(R([(-6.1, 23.3), (0.1, 23.8), (-0.2, 26.3), (-6.3, 25.8)]), 0, 3.5))
    p.append(part(B(37, 41, -5, 5), 0, 4.0))
    # Turrell's Amarna: a thin square canopy on four posts, turned 45 degrees, standing on the plaza.
    am = [(-56.9, -4.8), (-71.4, -19.2), (-91.6, 1.1), (-77.2, 15.5)]
    p.append(part(R(am), 4.5, 5.1))
    cx, cy = sum(e for e, n in am) / 4, sum(n for e, n in am) / 4
    for e, n in am:
        pe, pn = cx + (e - cx) * 0.8, cy + (n - cy) * 0.8
        p.append(part(B(pe - 0.3, pe + 0.3, pn - 0.3, pn + 0.3), 0, 4.5))
    # The shelter at the ferry jetty, at the eastern point.
    p.append(part(R([(86.1, 5.1), (90.4, 5.5), (91.0, -0.6), (86.7, -1.0)]), 0, 3.0))

    # The Pharos wing, on the water to the west: a body with a planted roof and the roof stepping down to the river.
    p.append(part(R([(-118.6, -10.9), (-89.2, -9.6), (-92.5, -20.8), (-91.3, -36), (-116.0, -36), (-114.5, -21.1)]), 0, 11.0))
    p.append(part(R([(-116.0, -36), (-91.3, -36), (-90.6, -44), (-115.3, -44)]), 0, 9.0))
    p.append(part(R([(-115.3, -44), (-90.6, -44), (-89.9, -52), (-110.7, -52)]), 0, 7.0))
    p.append(part(R([(-110.7, -52), (-89.9, -52), (-89.4, -54.8), (-91.2, -55.0), (-90.5, -62.4), (-108.8, -64.0),
                     (-109.4, -56.7), (-111.4, -56.9)]), 0, 5.0))
    # Roy Grounds' Round House (the library), with its wing to the west and a lantern on the roof.
    p.append(part(s.circle(-136.0, 20.0, 10.0), 0, 6.0))
    p.append(part(s.circle(-136.0, 20.0, 2.5, 16), 6.0, 7.5))
    p.append(part(R([(-148.7, -29.7), (-150.9, -25.9), (-156.8, -27.6), (-158.2, -21.9), (-164.0, -22.1), (-164.0, -17.5),
                     (-163.3, -12.8), (-162.0, -9.0), (-158.4, -2.5), (-144.2, -11.2)]), 0, 4.0))
    # Four of the MONA Pavilions along the eastern shore, as OpenStreetMap maps them.
    pav = [[(55.0, 123.7), (68.1, 127.3), (70.8, 122.8), (70.4, 117.7), (56.9, 115.3), (54.9, 119.1)],
           [(61.6, 106.6), (75.2, 106.9), (76.5, 101.9), (74.8, 97.1), (61.0, 98.0), (60.0, 102.3)],
           [(64.0, 84.0), (76.5, 85.4), (78.5, 80.5), (77.6, 75.6), (63.7, 75.2), (62.1, 79.5)],
           [(47.2, 143.5), (60.8, 147.7), (63.3, 142.9), (62.8, 137.7), (49.5, 135.3), (47.5, 139.4)]]
    for q in pav:
        p.append(part(R(q), 0, 4.5))

    # The ground: the museum's area on the cliff top as OpenStreetMap outlines it, the Pharos wing, the Round House and
    # the pavilions.
    site = [(61.9, 15.7), (59.8, 37.2), (17.9, 36.4), (-80.7, 26.7), (-77.2, 15.5), (-91.6, 1.1), (-71.4, -19.2),
            (-71.3, -25.8), (-68.7, -36.4), (-7.8, -30.3), (25.9, -35.5), (68.0, -18.4), (77.6, -9.3), (91.0, -0.6),
            (92.9, 4.3), (96.7, 4.9), (96.6, 8.9), (96.3, 10.1), (92.9, 17.5)]
    pharos = [(-118.6, -10.9), (-89.2, -9.6), (-92.5, -20.8), (-89.4, -54.8), (-91.2, -55.0), (-90.5, -62.4),
              (-108.8, -64.0), (-109.4, -56.7), (-111.4, -56.9), (-114.5, -21.1)]
    o = [R(site), R(pharos), s.circle(-136.0, 20.0, 10.0)] + [R(q) for q in pav]
    # Its mark: the river front, Amarna's canopy at the top left over the Corten wall, two waffle walls either side of
    # the tapered Corten volume.
    mark = ['####.......',
            '.#.#.......',
            '###########',
            '#.#.#.###.#',
            '#####.###.#',
            '#.#.#####.#',
            '###########']
    # Seen from the river, as in the photograph: the camera looks north-north-east at the cliff face.
    return {'o': o, 'p': p, 'v': 5, 'g': mark}
