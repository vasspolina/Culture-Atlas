"""The National Preserve Kyiv-Pechersk Lavra: the Upper Lavra, the walled monastery on the hill that the preserve runs
as a museum. The Near and Far Caves on the slope below, and the houses outside the walls, are not drawn.

The Great Bell Tower stands on the square with the Dormition Cathedral (destroyed in 1941, consecrated again in 2000), the
Refectory Church with its broad low dome and long hall, the metropolitan's house and the Annunciation church. Round them
lie the monks' cells, the printing house, the Kovnir building, the gate churches of the Trinity and All Saints, the
Onuphrius tower and the fortress wall. The cathedral is drawn whole: its roof burned after a drone strike in June 2026,
its repair has been announced.

Published: the bell tower's 96.5 m with the cross; the cathedral's 45 by 45 m and 51.6 m (the Lavra's own rebuilding
notes). Measured: the ground plans, and the places of the domes, from OpenStreetMap, checked against an aerial view.
Seen in photographs (Flickr, Wikimedia Commons): the tower, the cathedral from the west, north and east, the Refectory
Church from the tower, All Saints, the Trinity gate, and the hill from the river. Estimated from them: the tower's
storeys, all other heights. The ranges of cells and the fortress wall are given plain heights by their storeys. The hill
falls to the east and south; the drawing stands on level ground.

`along` runs from west to east and `out` from north to south, in metres from a point between the tower and the cathedral.
"""
import math


def draw(h):
    s = h.site(90, 50.43505, 30.5570)
    p = []

    def add(ring, base, top, roof=0, shape=''):
        p.append(h.part(ring, base, round(top, 2), roof, shape))

    def house(pts, eave, top, shape='hipped'):
        add(s.ring(pts), 0, top, round(top - eave, 2), shape)

    def cupola(a, o, r, base, drum, bulb, tip, cross=0):
        """A Ukrainian baroque dome: drum, pear-shaped bulb, lantern and a small onion, from the heights given."""
        add(s.circle(a, o, r, 8), base, drum)
        add(s.circle(a, o, r * 1.16, 16), drum, bulb, round(bulb - drum, 2), 'dome')
        neck = bulb + (tip - bulb) * 0.45
        add(s.circle(a, o, r * 0.36, 8), bulb - 0.6, neck)
        add(s.circle(a, o, r * 0.5, 12), neck, tip, round(tip - neck, 2), 'onion')
        if cross:
            add(s.box(a - 0.15, a + 0.15, o - 0.15, o + 0.15), tip - 0.3, cross)

    def strip(pts, width, top):
        """A wall along a line of points."""
        left, right = [], []
        for i, (a, o) in enumerate(pts):
            b, c = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]
            n = math.hypot(c[0] - b[0], c[1] - b[1])
            x, y = -(c[1] - b[1]) / n * width / 2, (c[0] - b[0]) / n * width / 2
            left.append((a + x, o + y))
            right.append((a - x, o - y))
        add(s.ring(left + right[::-1]), 0, top)

    # The Great Bell Tower: four storeys, each narrower, the gilt dome, the lantern and the cross.
    a, o = -37.3, 30.0
    for r, z0, z1 in ((14.4, 0, 13.4), (12.8, 13.4, 34.6), (10.2, 34.6, 57.6), (7.6, 57.6, 77.6)):
        add(s.circle(a, o, r, 8 if r < 14 else 16), z0, z1)
    add(s.circle(a, o, 6.4, 16), 77.6, 86.0, 7.4, 'dome')
    add(s.circle(a, o, 2.0, 8), 85.0, 89.6)
    add(s.circle(a, o, 2.6, 12), 89.6, 93.6, 4.0, 'onion')
    add(s.box(a - 0.2, a + 0.2, o - 0.2, o + 0.2), 93.0, 96.5)

    # The Dormition Cathedral: the body with its recess in the west front, the apses, the roof, the baroque gables.
    west = [(2.0, -30.0), (7.0, -13.0), (11.0, -14.2), (13.0, -7.9), (9.0, -6.7), (15.0, 13.0)]
    add(s.ring(west + [(54.0, 1.0), (41.0, -42.0)]), 0, 18.6)
    add(s.ring([(41.0, -42.0), (45.5, -40.0), (46.0, -34.5), (52.0, -29.0), (54.5, -22.0), (50.5, -15.0), (55.0, -11.0), (57.5, -3.0), (54.0, 1.0)]),
        0, 16.0)
    add(s.ring([(4.4, -28.4), (40.0, -39.4), (52.0, -0.6), (16.4, 10.4)]), 18.6, 22.6, 4.0, 'hipped')

    def gable(c, d, inward, low, high):
        """A curved baroque gable on the wall from c to d, in two steps."""
        def piece(f0, f1, z0, z1):
            q = [(c[0] + (d[0] - c[0]) * f, c[1] + (d[1] - c[1]) * f) for f in (f0, f1)]
            add(s.ring([q[0], q[1], (q[1][0] + inward[0], q[1][1] + inward[1]), (q[0][0] + inward[0], q[0][1] + inward[1])]), z0, z1)
        piece(0.06, 0.94, 18.6, low)
        piece(0.32, 0.68, low, high)

    east, south = (1.2, -0.37), (0.37, 1.2)
    gable(west[0], west[1], east, 22.2, 26.6)
    gable(west[4], west[5], east, 22.2, 26.6)
    gable((12.0, -33.0), (30.0, -38.6), south, 21.6, 25.0)
    gable((25.0, 9.9), (43.0, 4.4), (-0.37, -1.2), 21.6, 25.0)
    cupola(36.0, -16.0, 5.1, 18.6, 31.8, 39.4, 48.6, 51.6)
    cupola(18.0, -12.4, 3.9, 18.6, 27.0, 33.2, 40.0)
    for x, y in ((15.0, -29.0), (36.4, -32.4), (46.0, -4.4), (25.0, 5.0), (45.0, -19.4)):
        cupola(x, y, 3.0, 18.6, 25.0, 29.4, 35.4)

    # The Refectory Church: the round church with its wide dome and four small ones, and the long hall.
    add(s.ring([(56.0, 19.0), (62.0, 12.0), (72.0, 7.0), (81.0, 6.0), (84.0, 11.5), (89.0, 13.0), (87.5, 19.0), (90.0, 25.0), (86.0, 28.0),
                (85.0, 31.5), (73.0, 36.0), (64.0, 37.4)]), 0, 11.6)
    add(s.circle(72.6, 22.3, 10.9, 24), 11.6, 14.4)
    add(s.circle(72.6, 22.3, 11.3, 24), 14.4, 20.8, 6.4, 'dome')
    add(s.circle(72.6, 22.3, 1.5, 8), 20.2, 23.4)
    add(s.circle(72.6, 22.3, 2.0, 12), 23.4, 26.8, 3.4, 'onion')
    for x, y in ((60.6, 17.0), (67.4, 33.8), (78.4, 9.6), (84.8, 27.0)):
        add(s.circle(x, y, 1.3, 8), 11.6, 15.0)
        add(s.circle(x, y, 1.6, 12), 15.0, 18.4, 3.4, 'onion')
    house([(30.0, 30.0), (56.0, 19.0), (64.0, 37.4), (38.0, 49.0)], 9.4, 13.0, 'gabled')
    house([(39.0, 50.0), (60.0, 39.4), (71.4, 63.0), (50.2, 74.0)], 8.6, 12.0)
    # The Annunciation church and the metropolitan's house.
    house([(15.0, 68.0), (40.0, 56.0), (50.0, 78.0), (24.0, 89.0)], 9.4, 14.0, 'gabled')
    house([(-10.0, 78.0), (15.0, 68.0), (24.0, 89.0), (-1.0, 100.0)], 9.4, 15.0)

    # The gate church of the Trinity, All Saints over the north gate, St Nicholas and the Onuphrius tower.
    add(s.ring([(-130.0, 26.0), (-143.0, 33.0), (-134.0, 47.0), (-123.0, 41.0)]), 0, 16.4)
    cupola(-132.6, 36.6, 3.4, 16.4, 19.6, 23.4, 28.4)
    add(s.ring([(-52.0, -154.0), (-42.0, -155.0), (-40.0, -150.0), (-44.0, -148.0), (-41.0, -141.0), (-51.0, -137.0), (-55.0, -132.0), (-62.0, -128.0),
                (-68.0, -132.0), (-71.0, -138.0), (-71.0, -143.0), (-69.0, -147.0), (-59.0, -152.0)]), 0, 17.0)
    add(s.circle(-56.0, -141.6, 9.0, 8), 17.0, 20.4, 3.0, 'hipped')
    cupola(-56.0, -141.6, 3.9, 17.0, 26.6, 31.6, 38.4)
    for x, y in ((-46.4, -150.0), (-47.0, -141.4), (-60.6, -131.8), (-66.6, -142.0)):
        add(s.circle(x, y, 2.3, 8), 17.0, 23.4)
        add(s.circle(x, y, 2.7, 12), 23.4, 27.0, 3.6, 'dome')
        add(s.circle(x, y, 1.0, 8), 26.6, 31.8, 2.4, 'onion')
    add(s.circle(-130.6, -10.0, 5.6, 12), 0, 12.0)
    add(s.circle(-130.6, -10.0, 5.0, 12), 12.0, 16.4, 4.4, 'dome')
    add(s.circle(-130.6, -10.0, 1.0, 8), 16.0, 20.6, 2.4, 'onion')
    add(s.circle(119.6, -120.0, 8.0, 8), 0, 11.0)
    add(s.circle(119.6, -120.0, 8.4, 8), 11.0, 16.6, 5.6, 'pyramidal')

    # The ranges of cells, workshops and offices, by their storeys.
    house([(-121.0, 14.0), (-13.0, -65.0), (-5.0, -56.0), (-115.0, 23.0)], 5.8, 9.4, 'gabled')
    house([(-76.0, -33.0), (-61.0, -45.0), (-53.0, -35.0), (-69.0, -23.0)], 6.6, 11.4)
    house([(-50.0, -63.0), (-42.0, -70.0), (-29.0, -54.0), (-38.0, -47.0)], 6.6, 10.4)
    house([(-109.0, -39.0), (-40.0, -99.0), (-35.6, -93.6), (-104.0, -34.0)], 5.4, 8.0, 'gabled')
    house([(-40.0, -99.0), (-13.0, -65.0), (-18.0, -61.6), (-44.0, -94.8)], 5.4, 8.0, 'gabled')
    house([(-114.0, -58.0), (-48.0, -115.0), (-41.0, -106.0), (-107.0, -50.0)], 7.0, 10.6, 'gabled')
    house([(-122.0, 43.0), (-62.0, 22.0), (-59.0, 30.0), (-120.0, 52.0)], 5.8, 9.2, 'gabled')
    house([(-45.0, -129.0), (-36.0, -136.0), (19.0, -70.0), (10.0, -63.0)], 7.6, 11.8, 'gabled')
    house([(-18.0, -115.0), (-8.0, -127.0), (0.0, -118.0), (-10.0, -105.4)], 7.6, 11.0)
    house([(44.0, -95.0), (78.0, -60.0), (65.0, -49.0), (34.0, -87.0)], 8.0, 13.0, 'gabled')
    house([(70.0, -71.0), (95.0, -92.0), (104.0, -81.0), (83.0, -64.0)], 10.4, 13.6)
    house([(83.0, -64.0), (94.0, -73.0), (117.0, -30.0), (106.0, -25.0)], 10.4, 14.4)
    house([(91.0, -49.6), (125.0, -49.0), (131.0, -36.0), (106.0, -25.0)], 9.4, 13.0)
    house([(100.0, -4.0), (115.0, -12.0), (129.0, 14.0), (113.0, 22.0)], 7.4, 11.0)
    house([(-53.0, 67.0), (-24.0, 62.0), (-22.0, 71.0), (-51.0, 76.0)], 7.0, 10.4)
    house([(-33.0, 73.0), (-22.0, 71.0), (-20.0, 89.0), (-30.0, 91.0)], 7.0, 10.2)
    house([(-59.0, 91.0), (-20.0, 89.0), (-19.0, 102.0), (-59.0, 104.0)], 7.0, 10.6)
    house([(-146.0, -63.0), (-133.0, -70.0), (-98.0, -8.0), (-111.0, 0.0)], 7.4, 11.0)
    house([(-169.0, -49.0), (-145.0, -61.0), (-138.0, -49.0), (-162.0, -36.0)], 7.4, 11.0)
    house([(-169.0, 3.0), (-138.0, -8.0), (-133.0, 0.0), (-164.0, 13.0)], 7.4, 11.0)
    house([(-181.0, -38.0), (-169.0, -44.0), (-157.0, -18.0), (-168.0, -10.0)], 7.4, 11.0)
    house([(100.0, 73.0), (141.0, 30.0), (150.0, 38.0), (109.0, 81.0)], 7.4, 10.8)
    house([(59.0, -172.0), (115.0, -130.0), (111.0, -124.0), (52.0, -163.0)], 6.4, 8.6, 'gabled')

    # The fortress wall, where it is mapped.
    strip([(-194.0, -66.0), (-154.0, 40.0), (-143.0, 34.0)], 2.4, 7.0)
    strip([(-145.0, 50.0), (-145.0, 88.0), (-142.0, 149.0), (-137.0, 155.0), (-78.0, 140.0), (-10.0, 168.0), (-2.0, 169.0), (105.0, 87.0)], 2.4, 7.0)
    strip([(-70.0, -136.0), (-192.0, -66.0)], 2.4, 7.0)

    outline = s.ring([(-194.0, -66.0), (-70.0, -138.0), (-59.0, -152.0), (-42.0, -155.0), (52.0, -164.0), (59.0, -172.0), (113.0, -132.0), (127.0, -128.0),
                      (128.0, -112.0), (134.0, -77.0), (144.0, -33.0), (150.0, 38.0), (109.0, 81.0), (-2.0, 169.0), (-10.0, 168.0), (-78.0, 140.0), (-137.0, 155.0),
                      (-142.0, 149.0), (-145.0, 88.0), (-145.0, 50.0), (-154.0, 40.0)])
    # Its mark: the bell tower, storey on storey, and the domes of the cathedral beside it.
    mark = ['..#........',
            '..#........',
            '.###.......',
            '.###....#..',
            '.#.#....#..',
            '.###.#.###.',
            '.#.#.#.###.',
            '#####.#.#.#',
            '#.#.#.#####',
            '#####.#.#.#',
            '#####.#####']
    # From the river side, looking west.
    return {'o': [outline], 'p': p, 'v': 290, 'g': mark}
