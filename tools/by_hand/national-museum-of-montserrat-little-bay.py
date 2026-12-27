"""National Museum of Montserrat, Museum Road, Little Bay (Alford Dyett Associates, as TravelMole reports; opened 2012).

One storey, pink walls under white metal hipped roofs with deep eaves: a square entrance block turned to the road, a long
wing to the south-west and a shorter one to the east, with the door in the angle between the block and the east wing. From
two photographs of the entrance (Flickr; the OECS heritage catalogue), an interior from the same catalogue that shows
the hipped timber roof, and Esri World Imagery. The plan is traced from the imagery, where the roofs are plain: it fits
better than OpenStreetMap's rougher outline, which lies within about 2 m of it. Heights are estimates against the door, taken
as 2.4 m: eaves about 4 m, ridges about 6 m. The pitch of the roofs over each wing, and how they meet, are estimates.
The frame is east (`along`) and south (`out`), its middle the record's pin.
"""

import math


def draw(h):
    s = h.site(90, 16.8002532, -62.2018549)
    p = []

    # imagery to frame: 17.25 px to the metre
    def m(x, y):
        return ((x - 345) / 17.25, (y - 345) / 17.25 + 3)

    def wing(x, y, bearing, length, width, top, eave=4.0):
        """A wing from the middle of its end (x, y in the imagery), running in the bearing given."""
        a, o = m(x, y)
        b = math.radians(bearing)
        u, v = (math.sin(b), -math.cos(b)), (math.cos(b), math.sin(b))

        def ring(i):
            c = ((i, i - width / 2), (length - i, i - width / 2), (length - i, width / 2 - i), (i, width / 2 - i))
            return s.ring([(a + t * u[0] + w * v[0], o + t * u[1] + w * v[1]) for t, w in c])
        p.append(h.part(ring(0.6), 0, eave))
        p.append(h.part(ring(0), eave - 0.2, top, top - eave, 'hipped'))

    # The south-west wing, the east wing, the entrance block.
    wing(112, 557, 25.7, 20.5, 9.2, 6.1)
    wing(556, 325, 289, 19.0, 9.6, 6.1)
    wing(220, 117, 152, 13.0, 10.5, 6.4)
    # The flat hood over the door, in the angle, with the sign on it.
    hood = [m(*q) for q in ((318, 112), (372, 172), (372, 215), (300, 200))]
    p.append(h.part(s.ring(hood), 2.7, 3.7))
    # The entrance: two hipped roofs meeting over the door.
    mark = ['...........',
            '..##...##..',
            '.####.####.',
            '###########',
            '###########',
            '#####.#####',
            '#.##...##.#',
            '#.##...##.#',
            '####...####']
    o = [s.ring([m(*q) for q in ((140, 160), (300, 75), (345, 135), (345, 180), (385, 180), (575, 245), (535, 405), (385, 350),
                                 (300, 370), (240, 415), (185, 590), (40, 525), (165, 265))])]
    return {'o': o, 'p': p, 'v': 215, 'g': mark}
