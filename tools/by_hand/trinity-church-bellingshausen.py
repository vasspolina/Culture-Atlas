"""Holy Trinity Church, Bellingshausen Station, King George Island (P.I. Anisifirov, S.G. Rybak and A.B. Schmidt; cut in
cedar and larch in the Altai by K.V. Khromov's carpenters, assembled on site December 2003 to January 2004).

From photographs on Wikimedia Commons (category "Trinity Church, Antarctica": the entrance front from the west,
"St-Trinity-Church-Antarctica.jpg"; three-quarter views of the entrance and the north side, "2005-02-25 Trinity Church at
Bellingshaussen.jpg" and "Trinity Church, Antarctica 1457.JPG"; the long south side from below, "King George Island Kirche
der Bellingshausen Station.jpg", "Iglesia Rusa cercana a Villa Las Estrellas.jpg" and "Flock of Gentoo in Front of Trinity
Church.jpg"; the front at a distance, "AQ Isla Rey Jorge, Iglesia Ortodoxa 1202 (1)" and "(19)"), and OpenStreetMap's
way 749856717. A log church in three parts on one axis: an entrance block (narthex) with two gabled hoods on its front,
its roof ridge carrying a small onion; the main square block, whose roof carries a low octagonal drum, an octagonal tent
roof and the main onion with its cross; and a lower altar block to the east with a pyramidal roof and a small onion.
A straight timber stair climbs to the door. The bells hang in the narthex's upper storey (the shuttered opening on the
front); no separate bell frame shows in any photograph seen, so none is drawn.

Published: the height, 15 m to the cross (Wikipedia, English and Russian). Estimated by scaling the side and front
photographs against that height: the main block about 6.4 m square with walls to 5.8 m; the drum to 8.2 m; the tent to
11.4 m; the onion to 13.3 m; the entrance block 4.4 m wide and 2.4 m deep with eaves at 5.0 m; the altar block 4.6 by 2.8
m with eaves at 4.8 m; the stair 2.3 m wide, landing 1.3 m up. The plan sizes are uncertain by about half a metre.

Place: OpenStreetMap's outline (a 13 m square, larger than the church) sits on the only building on the hilltop in Bing
and Google imagery, about 50 m north-west of the record's pin (the pin is Wikidata's rounded coordinate, on the snow slope
below). The church is centred on that outline and turned with it: `along` runs from the entrance (west-north-west) toward
the altar (east-south-east), bearing 106.8; `out` runs to its right, toward the south-south-west. The main block's middle
is at 0, 0. The imagery is blurred at this latitude, so the turn and the place are good to about 10 m and 15 degrees.
"""


def draw(h):
    s = h.site(106.8, -62.1960778, -58.9606042)
    part = h.part
    p = []

    def turned(q):
        q[6] = 1            # ridge along the short side of its box
        return q

    # The stair to the door: a landing and two flights, stepping down to the west.
    p.append(part(s.box(-6.6, -5.6, -1.15, 1.15), 0, 1.3))
    p.append(part(s.box(-7.6, -6.6, -1.15, 1.15), 0, 0.85))
    p.append(part(s.box(-8.6, -7.6, -1.15, 1.15), 0, 0.4))
    # The entrance block: walls, the lower gabled hood over the door, and its roof, whose ridge runs on into the main roof.
    p.append(part(s.box(-5.6, -3.2, -2.2, 2.2), 0, 5.0))
    p.append(turned(part(s.box(-6.1, -5.5, -2.5, 2.5), 3.2, 3.9, 0.7, 'gabled')))
    p.append(part(s.box(-6.0, -1.0, -2.6, 2.6), 5.0, 6.5, 1.5, 'gabled'))
    # The main block and its low hipped roof, with eaves.
    p.append(part(s.box(-3.2, 3.2, -3.2, 3.2), 0, 5.8))
    p.append(part(s.box(-3.6, 3.6, -3.6, 3.6), 5.8, 6.9, 1.1, 'hipped'))
    # The octagonal drum, the tent roof that overhangs it, the onion on its neck, and the cross.
    p.append(part(s.circle(0, 0, 2.6, 8), 6.4, 8.2))
    p.append(part(s.circle(0, 0, 3.0, 8), 8.2, 11.4, 3.2, 'pyramidal'))
    p.append(part(s.circle(0, 0, 0.45, 12), 11.0, 11.8))
    p.append(part(s.circle(0, 0, 0.8, 16), 11.8, 12.2))
    p.append(part(s.circle(0, 0, 0.85, 16), 12.2, 13.3, 1.1, 'onion'))
    p.append(part(s.box(-0.1, 0.1, -0.1, 0.1), 13.3, 15.0))
    p.append(part(s.box(-0.08, 0.08, -0.55, 0.55), 14.2, 14.4))
    # The small onion on the entrance block's ridge, in front of the drum.
    p.append(part(s.circle(-3.7, 0, 0.3, 12), 6.2, 7.0))
    p.append(part(s.circle(-3.7, 0, 0.48, 12), 7.0, 7.3))
    p.append(part(s.circle(-3.7, 0, 0.5, 12), 7.3, 8.1, 0.8, 'onion'))
    p.append(part(s.box(-3.76, -3.64, -0.06, 0.06), 8.1, 9.2))
    # The altar block to the east, its pyramidal roof and small onion.
    p.append(part(s.box(3.2, 6.0, -2.3, 2.3), 0, 4.8))
    p.append(part(s.box(3.2, 6.3, -2.6, 2.6), 4.8, 5.6, 0.8, 'pyramidal'))
    p.append(part(s.circle(4.75, 0, 0.3, 12), 5.3, 6.0))
    p.append(part(s.circle(4.75, 0, 0.45, 12), 6.0, 6.3))
    p.append(part(s.circle(4.75, 0, 0.47, 12), 6.3, 7.0, 0.7, 'onion'))
    p.append(part(s.box(4.69, 4.81, -0.06, 0.06), 7.0, 7.9))
    # The ground it covers: stair, entrance block, main block, altar block.
    o = s.ring([(-8.6, -1.15), (-5.6, -1.15), (-5.6, -2.2), (-3.2, -2.2), (-3.2, -3.2), (3.2, -3.2), (3.2, -2.3), (6.0, -2.3),
                (6.0, 2.3), (3.2, 2.3), (3.2, 3.2), (-3.2, 3.2), (-3.2, 2.2), (-5.6, 2.2), (-5.6, 1.15), (-8.6, 1.15)])
    # Its mark: the long side as seen from the station below, the tent and onion over the main block, a small onion at each end.
    mark = ['.....#.....',
            '....###....',
            '.....#.....',
            '....###....',
            '...#####...',
            '.#.#####.#.',
            '.#..###..#.',
            '###########',
            '.#########.',
            '.#########.',
            '.#########.']
    # The entrance front and the long south side: the camera stands to the south-west and looks north-east.
    return {'o': [o], 'p': p, 'v': 50, 'g': mark}
