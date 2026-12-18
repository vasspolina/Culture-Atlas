"""Three Revolutions Exhibition, Ryonmot-dong, Pyongyang (opened in this form in 1983, enlarged 1993; architect not found).

A park of six halls on either side of a central avenue that runs north to south. The one everyone knows is the
Electronics Industry hall at the south-west: a long low hall with rounded ends under a flat overhanging roof slab, and
on its south end a silver sphere with a tilted ring, a planet like Saturn, which holds a planetarium.

Sources. Positions and outlines: OpenStreetMap, which maps each hall by name (ways 42416733 electronics, 1104974677
light industry, 42416636 heavy industry, 239185873 agriculture, 42416634 technical innovation, 42416731 Juche works);
their rings are kept here in metres east and north of 39.081, 125.756. Photographs seen: the sphere and its hall from
the avenue, from the north-east and the east (Wikimedia Commons, "Electronics Hall, Three Revolutions Exhibition,
Pyongyang (6073954838).jpg", "North Korea - Three Revolutions Exhibition - IMG 7242", "North Korea — Pyongyang
(1027699004).jpg", "Laika ac 3 Revolutions Exhibition (7953894916).jpg"), and one hall front with two pylons
("... IMG 7243", geotagged on the Light Industry hall, whose mapped fan-shaped east front it matches). No view of the
Heavy Industry, Agriculture, Technical Innovation or Juche works halls from outside was found.

No dimension is published. Estimated from people standing on the steps in the photographs: the roof slab about 19 m
above the ground, the sphere about 40 m across with its top near 47 m, the ring about 55 m across and tilted about
20 degrees, low to the south and high to the north; the Light Industry hall about 20 m with an entrance block near
27 m and pylons near 31 m. The other four halls stand on their mapped outlines at a guessed 16 to 18 m.

In the electronics hall's frame `along` runs up the hall's long axis from the sphere northwards (bearing 355.4) and
`out` runs east, towards the avenue; 0, 0 is the middle of the hall's rounded south end.
"""
import math

ELECTRONICS = [(-80.9, -344.5), (-83.4, -343.6), (-88.9, -343.1), (-94.3, -341.6), (-99.2, -339.1), (-103.6, -335.8), (-107.4, -331.7), (-110.3, -326.9), (-112.3, -321.8), (-113.2, -316.7), (-117.0, -317.1), (-123.4, -246.9), (-123.5, -240.9), (-122.4, -234.9), (-122.5, -229.3), (-121.5, -223.7), (-119.6, -218.4), (-116.8, -213.5), (-113.1, -209.1), (-108.8, -205.4), (-103.9, -202.6), (-98.6, -200.6), (-93.0, -199.6), (-87.4, -199.6), (-81.8, -200.6), (-76.4, -202.5), (-71.5, -205.3), (-67.2, -208.9), (-63.5, -213.3), (-60.7, -218.2), (-58.7, -223.5), (-57.7, -229.0), (-55.6, -234.7), (-54.6, -240.6), (-48.2, -310.8), (-53.4, -311.3), (-53.4, -316.4), (-54.4, -321.8), (-56.5, -327.0), (-59.4, -331.7), (-63.1, -335.8), (-67.6, -339.2), (-72.5, -341.6), (-77.9, -343.1)]
LIGHT_FRONT = [(-101.0, -130.1), (-99.0, -129.1), (-96.5, -120.3), (-94.6, -121.1), (-92.1, -114.7), (-90.4, -114.7), (-87.6, -110.7), (-86.5, -111.2), (-82.4, -107.0), (-81.1, -108.5), (-77.4, -105.8), (-71.8, -105.2), (-72.2, -101.3), (-69.7, -101.0), (-71.9, -81.6), (-74.2, -81.9), (-74.4, -79.7), (-80.0, -80.3), (-83.8, -78.8), (-85.6, -80.6), (-90.5, -77.5), (-91.5, -78.2), (-95.0, -75.0), (-96.7, -75.3), (-100.6, -69.7), (-102.3, -70.8), (-105.6, -62.6), (-107.5, -62.7), (-108.7, -50.6), (-110.6, -50.8), (-111.1, -45.1)]
LIGHT_NORTH = [(-106.1, -44.6), (-104.2, -48.6), (-89.8, -47.2), (-87.3, -42.8), (-87.7, -39.0), (-86.0, -38.8), (-86.3, -35.3), (-84.8, -35.2), (-85.3, -30.7), (-86.7, -30.8), (-87.0, -27.5), (-88.7, -27.6), (-89.1, -23.5), (-92.4, -18.9), (-106.8, -20.2), (-107.9, -25.2), (-116.6, -26.0), (-117.7, -14.6), (-119.5, -14.7), (-121.0, 1.5), (-154.4, -1.7), (-153.8, -8.1), (-157.8, -8.5)]
LIGHT_BACK = [(-145.5, -137.8), (-141.5, -137.5), (-140.8, -144.3), (-100.3, -140.5)]
HEAVY = [(91.3, -17.1), (101.8, -140.3), (197.1, -132.1), (186.6, -8.9)]
AGRICULTURE = [(-173.9, 101.2), (-182.2, 186.3), (-103.7, 193.9), (-95.5, 108.8)]
TECHNOLOGY = [(91.8, 108.5), (91.4, 113.3), (99.1, 122.3), (134.7, 125.7), (142.5, 118.2), (143.0, 113.4), (143.7, 113.5), (160.6, 115.1), (158.6, 135.5), (157.3, 149.1), (153.3, 148.7), (138.3, 161.9), (135.3, 193.3), (147.9, 204.7), (152.0, 205.1), (148.7, 239.5), (131.0, 237.8), (131.9, 229.1), (125.9, 222.8), (89.5, 219.3), (80.8, 224.2), (79.9, 232.9), (62.6, 231.2), (65.9, 196.8), (71.4, 197.3), (84.2, 188.4), (87.2, 157.0), (76.8, 141.3), (71.3, 140.7), (74.6, 106.7)]
JUCHE = [(121.1, -315.6), (120.5, -308.4), (116.5, -308.8), (114.9, -301.2), (119.8, -299.8), (115.0, -243.7), (111.1, -244.0), (109.4, -236.4), (114.3, -235.0), (113.9, -229.5), (185.1, -223.5), (185.5, -229.0), (189.1, -228.7), (191.1, -236.0), (186.3, -237.7), (191.0, -293.8), (194.6, -293.5), (196.2, -300.8), (191.7, -302.5), (192.3, -309.6)]


def draw(h):
    g = h.site(0, 39.081, 125.756)            # the grounds: metres east and north of this point

    def ring(pts):                            # a ring from (east, north) pairs
        return g.ring([(n, e) for e, n in pts])

    part = h.part
    p = []

    # --- The Electronics Industry hall and its planet ---
    s = h.site(355.4, *reversed(g.at(-309.6, -84.0)))
    # The lower hall, as mapped: rounded at both ends; its north end carries the wall with the emblem.
    p.append(part(ring(ELECTRONICS), 0, 11.0))
    # The glazed hall under the roof, set back from the slab's edge.
    p.append(part(s.ring([(0, -31), (48, -31), (48, 31), (0, 31)] + [(31 * math.cos(math.radians(a)), 31 * math.sin(math.radians(a))) for a in range(100, 261, 10)]), 0, 16.5))
    # The roof slab: a long flat plate with rounded ends that overhangs the glass all round.
    slab = [(60 + 35 * math.cos(math.radians(a)), 35 * math.sin(math.radians(a))) for a in range(-90, 91, 10)]
    slab += [(35 * math.cos(math.radians(a)), 35 * math.sin(math.radians(a))) for a in range(90, 271, 10)]
    p.append(part(s.ring(slab), 16.5, 19.0))
    # The sphere, 40 m across, its middle 27 m up: bands widening to the equator, then a dome.
    ca, co, R, zc = -8.0, 0.0, 20.0, 27.0
    for z0, z1 in ((19.0, 21.0), (21.0, 23.5), (23.5, 27.0)):
        zm = (z0 + z1) / 2
        p.append(part(s.circle(ca, co, math.sqrt(R * R - (zc - zm) ** 2), 32), z0, z1))
    p.append(part(s.circle(ca, co, R, 32), zc, zc + R, R, 'dome'))
    # The ring: a flat band clear of the sphere, tilted about 20 degrees, lowest at the south, highest at the north.
    n = 24
    for i in range(n):
        a0, a1 = 360 * i / n, 360 * (i + 1) / n
        z = 28.0 + 9.0 * math.cos(math.radians((a0 + a1) / 2))
        p.append(part(s.arc(ca, co, 23.5, 27.5, a0, a1, 3), round(z - 1.2, 2), round(z + 1.2, 2)))

    # --- The Light Industry hall: a fan of stepped walls either side of an entrance between two pylons ---
    west = (-154.3, -45.0)
    p.append(part(ring(LIGHT_FRONT + [west] + LIGHT_BACK), 0, 20.0))
    p.append(part(ring([(-111.1, -45.1)] + LIGHT_NORTH + [west]), 0, 14.0))
    p.append(part(ring([(-96, -102.5), (-71.5, -100.5), (-73.5, -81.5), (-98, -83.5)]), 0, 27.0))
    p.append(part(ring([(-76, -105.5), (-69.3, -104.8), (-69.7, -100.8), (-76.4, -101.5)]), 0, 31.0))
    p.append(part(ring([(-78.2, -82.4), (-71.5, -81.7), (-71.9, -77.7), (-78.6, -78.4)]), 0, 31.0))

    # --- The other halls, on their mapped outlines (heights guessed; no outside view found) ---
    p.append(part(ring(HEAVY), 0, 18.0))
    p.append(part(ring(AGRICULTURE), 0, 16.0))
    p.append(part(ring(TECHNOLOGY), 0, 16.0))
    p.append(part(ring(JUCHE), 0, 16.0))

    o = [ring(ELECTRONICS), ring(LIGHT_FRONT + LIGHT_NORTH + LIGHT_BACK), ring(HEAVY), ring(AGRICULTURE), ring(TECHNOLOGY), ring(JUCHE)]
    # Its mark: the planet with its tilted ring, standing on the hall's roof slab.
    mark = ['...#####...',
            '..#######..',
            '.#########.',
            '.#######..#',
            '.####...###',
            '##...#####.',
            '#.########.',
            '..#######..',
            '...#####...',
            '###########',
            '###########']
    # Seen from the central avenue, north-east of the sphere, as in the photographs: the camera looks west-south-west.
    return {'o': o, 'p': p, 'v': 250, 'g': mark}
