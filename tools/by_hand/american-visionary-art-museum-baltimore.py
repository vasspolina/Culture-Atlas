"""American Visionary Art Museum, 800 Key Highway, Baltimore: the curved main building (Rebecca Swanston and Alex Castro, 1993-1995,
joined to the brick offices of a paint company of 1913) with its mosaic drum under a tilted canopy, the tall brick barn beside it, and
the Jim Rouse Visionary Center, a whiskey warehouse opened as the museum's third building in 2004.

Measured: the open USGS laser survey of 2014 (MD_PA_SandySupp_2014), above the pavement of Key Highway: main roof 15 m, brick
enclosure on it 17.3 m, spiral roof 17.6 falling to 16.2 m, canopy 13.3 rising to 14.8 m, the glass ramp hall along the road 5.9
falling to 4.1 m, barn 13.9 m, its side room 5 m, Rouse Center 15.6 m with a corner tower of 20.3 m.
From photographs: the drum, from 4.7 to 11.6 m, and the wall set back below it (its depth is a guess).
The plan is the survey's: OpenStreetMap agrees within 0.7 m for the barn and the Rouse Center, but puts the main building about 1.6 m
further south. Whether the barn's side room has walls all round was not seen.
Left out: whirligig, mosaics, the nest balcony on the Rouse Center, roof plant.

`along` runs east, `out` runs south, from 39.28028, -76.60694, on the main building.
"""
import math


def draw(h):
    s = h.site(90, 39.28028, -76.60694)
    p = []

    def add(pts, base, top, roof=0, shape='', falls=None):
        q = h.part(s.ring(pts), base, top, roof, shape)
        q[5] = falls
        p.append(q)

    def box(a0, a1, o0, o1, base, top):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    # the old brick offices with their curved front, and the curved mosaic hall south of them
    curve = [(-8.3, -37.4), (-5.6, -36.9), (-3, -35.9), (0, -34.5), (2.8, -32.8), (5.2, -30.8), (7.6, -28.7), (10, -26.5), (12, -24.2), (12.9, -22.2)]
    add([(-9.7, -37.4)] + curve + [(10.2, -21.5), (-9.4, -21.5)], 0, 15.1)
    hall = [(-7, -21.5), (10, -21.5), (11.3, -17), (12.9, -13.5), (14.3, -10), (15.2, -6), (15.8, -2), (15.6, 1.2), (-7.2, 1.2), (-8, -5), (-9, -6),
            (-10.1, -7.6), (-6.6, -10.3), (-6.6, -11.5), (-8.2, -15), (-8.9, -16.4), (-7, -16.4)]
    add(hall, 0, 15)
    box(-9.5, -7, -21.5, -16.4, 0, 10.4)
    # the glass ramp hall along Key Highway
    ramp = [(12.9, -22.2), (14.5, -18.5), (16.1, -14.5), (17.6, -10.5), (18.7, -6.5), (19.3, -2.5), (19.5, 2.3), (15.6, 2.3), (15.6, 1.2)]
    add(ramp + [(15.8, -2), (15.2, -6), (14.3, -10), (12.9, -13.5), (11.3, -17), (10, -21.5)], 0, 5.9, 1.8, 'skillion', 180)
    # on the roof: the spiral roof in four steps, and the brick enclosure
    def fan(d0, d1, r0, r1, top):
        t = [math.radians(d0 + (d1 - d0) * i / 5) for i in range(6)]
        add([(4.6, -19.2)] + [(4.6 + (r0 + (r1 - r0) * i / 5) * math.cos(x), -19.2 + (r0 + (r1 - r0) * i / 5) * math.sin(x)) for i, x in enumerate(t)],
            14.9, top)
    fan(150, 192, 5, 5.7, 17.6)
    fan(192, 235, 5.7, 6.2, 17.3)
    fan(235, 278, 6.2, 6.7, 16.9)
    fan(278, 320, 6.7, 7.3, 16.3)
    p.append([[s.box(6.3, 14.9, -6.9, .6), s.box(6.8, 14.4, -6.4, .1)], 14.9, 17.3, 0, '', None, 0])
    # the mosaic drum over the plaza, and the canopy over its terrace
    def disc(r):
        c, half = -1.8, math.acos((1.2 + 1.8) / r)
        t = [math.pi / 2 - half + 2 * half * i / 16 for i in range(17)]
        return [(5.8 + r * math.cos(x), c + r * math.sin(x)) for x in t]
    add(disc(9), 4.7, 11.6)
    add([(-3, 1.2), (14.5, 1.2), (13, 4), (-1.2, 4)], 0, 4.7)
    add(disc(9.7), 13, 14.8, 1.5, 'skillion', 270)
    # the barn and its side room
    barn = [(7.9, 20.7), (21.2, 20.2), (21.8, 45.8), (9, 46.4)]
    add(barn, 0, 13.9)
    add([(3.9, 23.3), (8, 23.3), (8.6, 40), (4.2, 40)], 0, 5.3, 1.2, 'skillion', 270)
    # Jim Rouse Visionary Center with its corner tower
    rouse = [(-5, 63.8), (21.2, 63.2), (22.3, 105.5), (-4, 106.7)]
    add(rouse, 0, 15.6)
    box(16.7, 21.2, 63.3, 67.6, 15.5, 20.3)
    o = s.ring([(-9.7, -37.4)] + curve + ramp[1:8] + [(15.2, 1.2)] + disc(9)[1:-1] + [(-7.2, 1.2), (-8, -5), (-10.1, -7.6), (-6.6, -10.3), (-6.6, -11.5),
                (-8.9, -16.4), (-9.5, -16.4), (-9.5, -21.5)])
    return {'o': [o, s.ring([(3.9, 23.3), (8, 23.3)] + barn[:3] + [barn[3], (8.6, 40), (4.2, 40)]), s.ring(rouse)], 'p': p, 'v': 285, 'g': [
        '....###....',
        '###########',
        '###.#######',
        '....#######',
        '###########',
        '###########',
        '###########',
        '###########',
        '.##########',
        '.##########']}
