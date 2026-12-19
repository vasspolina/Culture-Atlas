"""Australian War Memorial, Canberra (Emil Sodersten and John Crust, 1929 to 1941; east and west extension wings
1968 to 1971; new Anzac Hall and glazed Anzac Atrium, Cox Architecture with Scott Carver, opened June 2026).

Sources: the front view from the forecourt (Wikimedia Commons, "Australian War Memorial.jpg"): two tall pylons beside
the entrance, the Hall of Memory's tower and dome behind, long low wings to each side; the view down the courtyard to the
Hall of Memory ("Australian War Memorial front view.jpg"): the arcaded cloisters, the square tower with lower corner
strips, a short drum and the copper dome; Esri World Imagery, for the cross plan, the open courtyard, the apse behind the
hall and the new buildings behind it. OpenStreetMap's outline of the memorial building (way 5090724) matches the
imagery and is kept as it is. Published or mapped: the building 11.2 m, the pylons 15.4 m, the tower 21.7 m and the dome
top 28.7 m (OpenStreetMap, measured from LPI imagery); the plan of the hall, the courtyard and the pylons from the same
mapping. Estimated from the photographs: the cloister wings 10.5 m, the blocks beside the pylons 12 m, the entrance
block 8 m, the corner strips of the tower 17.5 m, the drum 2.2 m high and 9.6 m in radius, the pylons widened to 3.8 m.
The atrium's roof (10 m) is a guess; Anzac Hall's 14 m with its roof falling 2.8 m towards the old building is
OpenStreetMap's. `along` runs across the front from north-west to south-east (126.5 degrees, square to the land axis
and Anzac Parade); `out` runs down the axis towards Anzac Parade and Parliament House. The dome's middle is at the origin;
the front is at out = 75 to 79, the back of Anzac Hall at out = -108.
"""
import math


def draw(h):
    s = h.site(126.5, -35.28047, 149.14906)
    part = h.part
    p = []
    # The cross block: the gallery wings to either side of the hall, from the back of the courtyard to the rear.
    p.append(part(s.box(-50.5, -7.6, -20.2, 22.8), 0, 11.2))
    p.append(part(s.box(7.9, 49.6, -20.4, 22.6), 0, 11.2))
    p.append(part(s.box(-7.6, 7.9, -20.2, 13.6), 0, 11.2))
    # Behind the hall: the rear block and its apse.
    p.append(part(s.box(-20.6, 19.0, -35.0, -20.2), 0, 11.2))
    p.append(part(s.circle(-0.5, -37.0, 8.7), 0, 11.2))
    # The cloister wings either side of the open courtyard and its pool (along -7.6 to 7.9, out 13.6 to 72.3).
    p.append(part(s.box(-21.0, -7.6, 22.8, 75.0), 0, 10.5))
    p.append(part(s.box(7.9, 20.8, 22.6, 75.0), 0, 10.5))
    p.append(part(s.box(20.4, 28.9, 22.6, 35.1), 0, 10.5))
    # The front: the low entrance block between the two pylons, and the taller blocks stepping down to the wings.
    p.append(part(s.box(-4.3, 4.4, 72.3, 78.5), 0, 8.0))
    p.append(part(s.box(-8.1, -4.3, 72.3, 79.1), 0, 15.4))
    p.append(part(s.box(4.4, 8.1, 72.2, 79.1), 0, 15.4))
    p.append(part(s.box(-11.4, -8.1, 66.0, 76.6), 0, 12.0))
    p.append(part(s.box(8.1, 11.6, 66.0, 76.5), 0, 12.0))
    # The Hall of Memory: the notched square tower (OpenStreetMap's plan) to its lower corner strips, the main body to
    # 21.7 m, the drum and the dome.
    tower = [(-12.3, 8.8), (-9.7, 8.9), (-9.7, 10.7), (-7.7, 10.7), (-7.6, 13.7), (7.9, 13.6), (7.9, 10.8), (10.1, 10.8),
             (10.2, 8.4), (12.3, 8.4), (12.1, -8.0), (9.5, -8.0), (9.5, -9.8), (8.0, -9.7), (8.1, -12.3), (-7.8, -12.2),
             (-7.8, -10.0), (-9.5, -10.0), (-9.6, -7.6), (-12.3, -7.5)]
    p.append(part(s.ring(tower), 0, 17.5))
    p.append(part(s.box(-9.6, 10.0, -9.9, 10.7), 17.5, 21.7))
    p.append(part(s.box(-7.7, 7.9, -12.2, 13.6), 17.5, 20.6))
    p.append(part(s.circle(0.3, -0.8, 9.6), 21.7, 23.9))
    p.append(part(s.circle(0.3, -0.8, 8.3), 23.9, 28.7, 4.8, 'dome'))
    # Behind: the glazed Anzac Atrium, a half disc round the back of the old building ...
    atrium = s.ring([(48.4 * math.cos(math.radians(d)), -20.5 + 48.4 * math.sin(math.radians(d)))
                     for d in range(180, 361, 10)])
    p.append(part(atrium, 0, 10.0))
    # ... and the new Anzac Hall, a fan with its inner edge on the atrium's curve.
    inner = [(48.4 * math.cos(math.radians(d)), -20.5 + 48.4 * math.sin(math.radians(d))) for d in range(320, 219, -10)]
    hall = [(41.1, -48.0), (49.1, -53.1), (49.3, -104.5), (32.3, -106.5), (13.8, -107.5), (-4.7, -107.6), (-23.2, -106.8),
            (-41.6, -104.9), (-51.5, -103.6), (-51.1, -53.1), (-39.4, -46.5)] + inner
    p.append([[s.ring(hall)], 0, 14.0, 2.8, 'skillion', 216.5, 0])
    # The ground: the memorial building as OpenStreetMap outlines it, the atrium and Anzac Hall.
    main = [(-50.5, 23.0), (-50.6, 10.9), (-49.6, 10.8), (-50.3, -20.2), (-20.6, -20.1), (-20.7, -34.8), (-18.1, -34.8),
            (-18.2, -36.7), (-8.5, -37.5), (-7.2, -41.8), (-5.5, -44.1), (-2.3, -45.5), (0.1, -45.7), (2.4, -44.9),
            (4.1, -43.6), (5.7, -42.1), (6.8, -40.0), (7.5, -36.9), (16.0, -36.5), (16.5, -34.9), (18.8, -34.8),
            (19.2, -20.4), (49.4, -20.9), (49.4, -8.2), (48.2, -8.2), (48.3, 9.5), (49.7, 9.5), (49.8, 22.3), (28.8, 22.6),
            (28.9, 35.1), (20.4, 35.2), (20.8, 73.9), (11.6, 74.1), (11.6, 75.1), (8.0, 75.1), (8.1, 79.1), (5.0, 79.1),
            (5.0, 78.4), (-4.7, 78.5), (-4.6, 79.2), (-8.1, 79.2), (-8.1, 76.6), (-7.7, 76.6), (-7.7, 75.3), (-11.4, 75.3),
            (-11.4, 74.9), (-20.7, 75.0), (-21.2, 22.8)]
    o = [s.ring(main), atrium, s.ring(hall)]
    # Its mark: the front from Anzac Parade, the dome between the two pylons, the wings either side.
    mark = ['....###....',
            '...#####...',
            '.##.###.##.',
            '.##.###.##.',
            '.##.....##.',
            '###########',
            '###########',
            '####...####']
    # Seen up Anzac Parade: the camera looks north-east along the land axis at the front.
    return {'o': o, 'p': p, 'v': 36.5, 'g': mark}
