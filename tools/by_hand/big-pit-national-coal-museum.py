"""Big Pit National Coal Museum, Blaenavon: the pithead of a colliery that worked until 1980 (shaft of about 1860, steel headframe of
1921, winding house of 1952), with its workshops, pithead baths and fan house on the hillside.

Measured: plan and heights are read from the Welsh Government's 1 m lidar surface model. OpenStreetMap's outlines have the
same shapes but lie about 3 m too far to the north-west; the lidar and the Esri satellite view agree with each other.
The site climbs about 22 m from the road to the baths, so each building is given its height above its own ground, and the
long ranges between the road and the yard a height between the two. The headframe is about 20.5 m above the yard in the
lidar. Shapes are from photographs on Geograph and Wikimedia Commons (from the entrance side, from the hill above, from
the east across the road, from the car park, and the fan house). Dates of the shaft, headframe and winder: Cadw and Coflein.
Estimated: how the headframe's legs taper, its platforms, the backstays towards the winding house, and which low sheds
have pitched and which have curved roofs. `along` runs down the hill to the north-east; `out` runs to the south-east.
"""


def draw(h):
    s = h.site(45, 51.7724, -3.105)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    def ring(pts, base, top, roof=0, shape=''):
        p.append(part(s.ring(pts), base, top, roof, shape))
    # The headframe over the shaft: a sheeted trunk, four splayed legs, the platform of the two winding wheels, and the
    # open frame above them.
    for a0, a1, o0, o1, base, top in ((17.6, 26.4, 18.6, 27.6, 3.5, 6.5), (18.4, 26.2, 19.2, 27.0, 6.5, 9.5)):
        box(a0, a1, o0, o1, base, top)
    for lo, hi, d in ((9.5, 13, 0.0), (13, 16.4, 0.5)):
        for a in (18.8 + d, 25.0 - d * 0.3):
            for o in (19.6 + d, 25.8 - d):
                box(a, a + 0.8, o, o + 0.8, lo, hi)
    box(18.6, 26.0, 19.8, 26.4, 12.6, 13.0)
    box(17.6, 26.0, 19.6, 26.6, 16.4, 16.9)
    for o in (21.6, 24.0):      # the wheels, side by side
        box(18.2, 22.6, o, o + 0.4, 16.9, 17.8)
        box(19.0, 21.8, o, o + 0.4, 17.8, 18.8)
    for a in (21.6, 25.2):
        for o in (20.0, 25.6):
            box(a, a + 0.6, o, o + 0.6, 16.9, 20.0)
    box(20.6, 26.6, 19.6, 26.6, 20.0, 20.5)
    # The backstays, leaning out from the wheels towards the winding house.
    for i in range(5):
        a, z = 17.4 - i * 1.7, 13.2 - i * 2.2
        for o in (20.2, 25.6):
            box(a - 1.7, a + 0.3, o, o + 0.7, z, z + 2.8)
    # The pit-top building and the tram circuit: low iron sheds round the foot of the headframe, one with a barrel roof.
    ring([(11.5, 20), (28, 17), (28, 30), (13, 30)], 0, 4.6, 2.4, 'gabled')
    p.append([[s.box(27.5, 35.0, 14, 30)], 0, 5.2, 2.6, 'round', 135, 0])     # its arch faces the road
    ring([(30.0, 1.5), (35.3, 1.5), (34.6, 14), (28.8, 14)], 0, 4.8, 1.6, 'gabled')
    ring([(13.4, 30), (20.4, 30), (22.8, 77), (16.8, 79)], 0, 4.0, 1.5, 'gabled')
    ring([(20.4, 30), (32.4, 30), (31.4, 57), (21.8, 57)], 0, 3.6, 1.0, 'gabled')
    ring([(21.8, 57), (31.2, 57), (30.6, 66), (22.2, 66.5)], 0, 6.0, 2.0, 'gabled')
    # The winding house: brick, with a red pitched roof.
    p.append([[s.ring([(-11.2, 24), (1.0, 21.5), (3.6, 34.6), (-8.8, 36.8)])], 0, 12.6, 3.6, 'gabled', 135, 0])
    # The white building in the yard (the cafe).
    ring([(-6.2, -4.8), (3.6, -7.2), (8.6, 11.6), (-0.6, 14.0)], 0, 5.4, 2.2, 'hipped')
    # The stables, blacksmith's shop and workshop, round three sides of a yard; a small square building beyond.
    ring([(-39.6, -7.0), (-29.6, -7.6), (-29.6, 23.6), (-40.6, 22.4)], 0, 6.6, 2.6, 'gabled')
    box(-29.6, -10.4, -7.6, 1.6, 0, 5.8, 2.0, 'gabled')
    box(-29.6, -17.0, 16.6, 24.4, 0, 6.2, 2.2, 'gabled')
    ring([(-24.0, 30.0), (-17.2, 29.4), (-16.0, 40.4), (-22.8, 41.0)], 0, 5.0, 2.4, 'hipped')
    # The waiting rooms, two storeys to the road and one to the yard; and the entrance and shop, two gables side by side.
    box(12.8, 18.8, -33, -4.2, 0, 6.6, 1.5, 'gabled')
    box(12.8, 34.6, -4.2, 1.5, 0, 6.2, 1.5, 'gabled')
    box(18.6, 35.6, -47.6, -39.8, 0, 5.8, 1.9, 'gabled')
    box(17.0, 35.6, -39.8, -31.8, 0, 5.8, 1.9, 'gabled')
    # The large workshop and the store by the car park, and the old locomotive shed beyond.
    ring([(-74.4, 57.6), (-57.0, 56.0), (-53.6, 92.4), (-71.0, 94.6)], 0, 10.0, 1.8, 'gabled')
    box(-42.8, -29.8, 54.6, 62, 0, 4.2)
    box(-42.0, -16.4, 61, 74.4, 0, 6.2, 2.2, 'gabled')
    ring([(10.4, 88.4), (17.8, 86.6), (19.4, 103.0), (11.4, 104.2)], 0, 5.0, 2.0, 'gabled')
    # The pithead baths of 1939 up the hill: flat roofs at two levels, with two higher blocks.
    ring([(-121.4, -44.2), (-94.0, -39.4), (-95.2, -32.0), (-85.4, -31.0), (-86.0, -20.6), (-107.0, -24.6), (-110.4, -2.0), (-119.8, -3.0),
          (-117.4, -21.4), (-124.6, -23.0)], 0, 4.2)
    ring([(-87.4, -37.6), (-69.0, -32.8), (-71.4, -16.8), (-86.0, -20.0)], 0, 3.6)
    ring([(-119.8, -3.0), (-112.2, -2.0), (-113.8, 12.6), (-122.0, 11.6)], 0, 3.4)
    ring([(-107.0, -24.6), (-98.0, -20.6), (-100.8, -4.0), (-109.8, -4.6)], 0, 3.2)
    box(-111.4, -104.0, -5.6, 0.4, 0, 8.2)
    ring([(-101.4, -5.4), (-90.6, -3.8), (-91.8, 5.0), (-101.6, 5.6)], 0, 7.0)
    # The fan house at the far end: a pitched roof, a square brick tower, and the great duct coming down to the ground.
    box(-127.0, -118.0, -75.0, -56.0, 0, 5.4, 1.8, 'gabled')
    box(-118.0, -114.0, -73.6, -64.6, 0, 3.0)
    box(-125.6, -121.2, -70.0, -65.4, 0, 10.0)
    box(-125.0, -121.6, -77.6, -70.0, 5.4, 9.0)
    box(-125.0, -121.6, -79.4, -77.6, 2.6, 7.0)
    box(-125.0, -121.6, -81.4, -79.4, 0, 4.2)
    outline = [q[0][0] for q in p if q[1] == 0]
    # Its mark: the headframe with its wheels and its leaning legs.
    mark = ['.#####.....',
            '.#...#.....',
            '.#.#.#.....',
            '.#######...',
            '.#.#.#.#...',
            '.#######...',
            '.#.#.#.##..',
            '.######.#..',
            '.######.##.',
            '######...##',
            '###########']
    # Seen from the entrance, below: the camera looks south-west to the headframe and the hill.
    return {'o': outline, 'p': p, 'v': 212, 'g': mark}
