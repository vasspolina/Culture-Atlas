"""Tishreen (October) War Panorama, Tishreen / Qaboun, Damascus (opened 1998; built with North Korean architects and
artists of the Mansudae Art Studio, like the 6th of October War Panorama in Cairo).

A stone drum of about 46 m across, fort-like: ten tower-like buttresses with flared caps and three merlons each round a
rusticated wall, a projecting canopy ring over the set-back ground floor, a shallow ribbed roof with a small lantern and
finial in the middle, and two low halls with crenellated corners and reliefs on their fronts either side.
Sources: the building's OpenStreetMap way 481685683 (the drum, a circle of radius 23.1 m fitted to its points, and the
two halls, about 24.5 by 17.5 m each, on an axis at bearing 57); Esri World Imagery (the ribbed roof and its lantern,
the halls, and the round statue plaza to the south-southeast that the entrance faces); Wikimedia Commons
"SyriaPanorama1.jpg" (the front, with the statue), "October war panorama.jpg" (an oblique view showing the roof and the
lantern) and the 1999 Syrian stamp of the building. No height is published. The plan is OSM's; every height is
estimated from the front photograph, scaled by the canopy ring's 46 m width: the canopy ring at 6.7 to 10.1 m, the halls
at about 10 m (corner merlons to 11.3 m), the wall at about 30 m, the buttresses' caps from about 24 m and their
merlons to about 32 m, the roof rising about 3 m, the lantern and finial to about 39 m. The buttresses are counted
from the front photograph (ten, two flanking the entrance axis). The oblique view also shows a low flat block against
one side of the drum, not seen in the satellite image or the front view; it is left out.
`along` runs east-northeast through the two halls (bearing 57), `out` runs towards the front (south-southeast); the
drum's centre, the middle of OSM's circle, is at along = 0, out = 0.
"""


def draw(h):
    s = h.site(57, 33.535805, 36.321145)
    part = h.part
    p = []
    # The ground floor, set back under the canopy ring; the canopy ring.
    p.append(part(s.circle(0, 0, 21.0), 0, 6.7))
    p.append(part(s.circle(0, 0, 23.1), 6.7, 10.1))
    # The drum wall, rusticated, up to its top band.
    p.append(part(s.circle(0, 0, 20.0), 10.1, 30.0))
    # The shallow ribbed roof, the lantern and its finial.
    p.append(part(s.circle(0, 0, 19.6), 30.0, 33.0, 3.0, 'dome'))
    p.append(part(s.circle(0, 0, 1.3, 8), 32.6, 36.0, 0.8, 'pyramidal'))
    p.append(part(s.circle(0, 0, 0.5, 8), 36.0, 39.0, 2.4, 'cone'))
    # Ten buttresses, two either side of the entrance axis (out = 90 degrees): a shaft, a flared cap, three merlons.
    for k in range(10):
        a = 90 + 18 + 36 * k
        p.append(part(s.arc(0, 0, 19.5, 22.3, a - 9.5, a + 9.5, 4), 10.1, 24.0))
        p.append(part(s.arc(0, 0, 19.5, 23.0, a - 11.5, a + 11.5, 4), 24.0, 30.6))
        for d in (-7.5, 0, 7.5):
            p.append(part(s.arc(0, 0, 21.4, 23.0, a + d - 2.0, a + d + 2.0, 1), 30.6, 32.2))
    # The two halls either side, with a merlon at each front corner (the back corners are left plain).
    for sign in (-1, 1):
        a0, a1 = sorted((sign * 20.0, sign * 46.0))
        p.append(part(s.box(a0, a1, -8.8, 9.0), 0, 10.1))
        e0, e1 = sorted((sign * 42.5, sign * 46.0))
        p.append(part(s.box(e0, e1, 5.5, 9.0), 10.1, 11.3))
    # The ground it covers: OSM's outline, the drum between the two halls.
    import math
    pts = [(-21.7, 7.8), (-46.6, 8.7), (-46.4, -8.8), (-21.2, -9.0)]
    pts += [(23.1 * math.cos(math.radians(d)), 23.1 * math.sin(math.radians(d))) for d in range(240, 339, 10)]
    pts += [(21.7, -8.0), (45.2, -7.7), (45.0, 9.7), (22.0, 7.3)]
    pts += [(23.1 * math.cos(math.radians(d)), 23.1 * math.sin(math.radians(d))) for d in range(30, 151, 10)]
    o = s.ring(pts)
    # Its mark: the drum with its merloned buttresses over the canopy ring, the low halls beside it.
    mark = ['..#..#..#..',
            '.#########.',
            '.##.###.##.',
            '.##.###.##.',
            '.#########.',
            '###########',
            '#.#######.#',
            '###########']
    # The front faces south-southeast: the camera looks north-northwest at it.
    return {'o': [o], 'p': p, 'v': 327, 'g': mark}
