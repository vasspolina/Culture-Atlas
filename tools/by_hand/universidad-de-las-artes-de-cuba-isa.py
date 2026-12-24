"""Universidad de las Artes de Cuba (ISA), Cubanacán, Havana: the School of Plastic Arts (Ricardo Porro, 1961-65),
one of the five National Art Schools on the old Havana Country Club golf course.

The record's pin (23.089, -82.447) is the campus's rounded middle: it falls on the edge of the old Country Club house,
whose present use the sources do not settle, so that house is not drawn. The school drawn is Porro's Plastic Arts, the
campus's best-known building, which stands about 165 m north-west of the pin (its middle near 23.0904, -82.4479).

Sources: Esri World Imagery over the site (positions and sizes of every dome, gallery and block were read from it on a
10 m grid; OpenStreetMap's outline of the school, way 288494562, follows the same domes), Porro's ground plan and
photographs by Trevor Patt on ArchEyes, and Paolo Gasparini's photograph on Wikimedia Commons ("Loomis school plastic
arts.jpg"). The plan: oval brick studios under Catalan domes, each with a glazed lantern, strung along two curving
arcs of colonnades round a central yard; a trefoil of three domes beside it; a rectangular block of lecture rooms and
offices; a classroom wing to the east; and a long band of vaulted galleries running south to the entrance.
Published: the plan and the 12,000 m2 gross area (ArchEyes). Estimated from the photographs (a person against the piers):
the colonnades and the walls under the domes about 3.8 m high, the studio domes 7 to 7.5 m at the crown, the three large
domes 8.5 to 9 m, the lanterns about 2 m above the crown; the lecture block 7 m; the galleries 5 m.
`along` runs east and `out` runs south from the pin; the helper below takes metres east and north of the pin.

The frame stays at the record's former pin (23.089, -82.447), which the offsets below are measured from; the pin
itself now sits on the building.
"""
import math


def draw(h):
    s = h.site(90, 23.089, -82.447)
    part = h.part

    def pt(e, n):
        return (e, -n)

    def ring(pts):
        return s.ring([pt(e, n) for e, n in pts])

    def oval(e, n, re, rn, k=28):
        return ring([(e + re * math.cos(2 * math.pi * i / k), n + rn * math.sin(2 * math.pi * i / k)) for i in range(k)])

    def band(pts, w):
        """A strip w metres wide along a line of (east, north) points."""
        left, right = [], []
        for i, (e, n) in enumerate(pts):
            a = pts[max(i - 1, 0)]
            b = pts[min(i + 1, len(pts) - 1)]
            de, dn = b[0] - a[0], b[1] - a[1]
            L = math.hypot(de, dn)
            ne, nn = -dn / L * w / 2, de / L * w / 2
            left.append((e + ne, n + nn))
            right.append((e - ne, n - nn))
        return ring(left + right[::-1])

    p = []
    wall = 3.8
    # The studios: (east, north, radius east, radius north, crown); a lantern on each large one.
    studios = [
        # the western arc, from the big round studio at its end towards the entrance
        (-172.0, 160.0, 9.0, 9.0, 8.5, 2.2),
        (-150.0, 158.5, 6.5, 6.5, 7.0, 1.6),
        (-133.0, 154.5, 6.0, 6.0, 7.0, 1.6),
        (-117.0, 145.5, 6.5, 6.5, 7.0, 1.6),
        (-104.0, 134.0, 6.5, 6.5, 7.0, 1.6),
        (-96.5, 110.5, 12.0, 10.0, 8.5, 2.2),
        # the northern arc round the yard
        (-100.0, 177.0, 7.0, 6.0, 7.5, 1.6),
        (-88.7, 193.6, 7.0, 7.0, 7.5, 1.6),
        (-73.6, 204.0, 7.0, 7.0, 7.5, 1.6),
        (-54.4, 207.3, 7.0, 7.0, 7.5, 1.6),
        (-35.0, 200.5, 9.5, 10.5, 9.0, 2.2),
        # the trefoil beside the lecture block
        (-44.8, 165.4, 6.0, 6.0, 7.0, 1.6),
        (-35.2, 163.4, 6.0, 6.0, 7.0, 1.6),
        (-44.1, 152.0, 6.0, 6.0, 7.0, 1.6),
    ]
    for e, n, re, rn, top, lr in studios:
        p.append(part(oval(e, n, re, rn), 0, top, top - wall, 'dome'))
        p.append(part(oval(e, n, lr, lr, 8), top - 0.4, top + 2.0, 1.1, 'pyramidal'))
    # The small domed rooms between the studios.
    for e, n, r in ((-194.5, 151.0, 3.0), (-188.0, 145.5, 3.5), (-187.0, 167.0, 3.0), (-160.0, 168.0, 4.0),
                    (-126.0, 149.0, 3.0), (-100.0, 125.0, 3.5), (-100.0, 187.0, 3.5), (-66.8, 212.8, 4.0)):
        p.append(part(oval(e, n, r, r, 16), 0, 5.2, 2.0, 'dome'))
    # The colonnades: the long outer gallery of the western arc, running on south to the entrance ...
    p.append(part(band([(-187.6, 173.7), (-179.0, 182.6), (-160.0, 182.0), (-142.0, 175.7), (-123.0, 167.5),
                        (-109.0, 161.0), (-95.6, 150.3), (-86.0, 139.0), (-80.5, 122.9), (-77.7, 106.4),
                        (-76.4, 92.6)], 3.6), 0, wall))
    # ... the inner gallery that strings the western studios together ...
    p.append(part(band([(-180.0, 168.5), (-165.0, 167.0), (-150.0, 165.5), (-133.0, 161.5), (-117.0, 153.0),
                        (-104.0, 141.5), (-97.0, 125.0), (-94.0, 120.0)], 3.0), 0, wall))
    # ... and the S-shaped gallery round the yard, in front of the northern arc.
    p.append(part(band([(-117.6, 177.8), (-115.5, 168.0), (-106.6, 162.7), (-92.9, 164.0), (-83.2, 172.3),
                        (-75.0, 184.7), (-65.4, 188.8), (-51.6, 188.8), (-43.4, 183.3), (-40.7, 175.0)], 3.4), 0, wall))
    # The lecture rooms and offices: a two-storey block with a roof terrace.
    p.append(part(ring([(-85.0, 164.3), (-56.0, 164.7), (-55.2, 155.1), (-83.2, 150.3)]), 0, 7.0))
    # The classroom wing to the east and the block below it.
    p.append(part(ring([(-80.0, 147.5), (-30.0, 147.5), (-12.0, 141.5), (-13.5, 134.0), (-80.0, 136.5)]), 0, 5.0))
    p.append(part(ring([(-65.4, 134.0), (-49.0, 134.0), (-49.0, 121.5), (-65.4, 121.5)]), 0, 5.0))
    # The vaulted galleries, widening south to the entrance.
    p.append(part(ring([(-81.0, 136.0), (-68.0, 136.0), (-60.0, 82.0), (-81.0, 83.0)]), 0, 5.0))

    # The ground the school covers, as OpenStreetMap outlines it (way 288494562), in metres east and north of the pin.
    outline = [(-190.3, 175.9), (-174.9, 185.0), (-156.8, 183.6), (-136.5, 173.9), (-117.2, 164.4), (-99.6, 153.8),
               (-86.2, 140.9), (-88.9, 167.3), (-110.4, 166.6), (-120.6, 176.4), (-117.9, 182.9), (-114.5, 173.2),
               (-100.7, 167.1), (-86.7, 175.5), (-98.5, 192.9), (-88.7, 201.7), (-79.2, 189.3), (-65.4, 193.6),
               (-80.6, 204.9), (-72.4, 216.0), (-55.9, 216.9), (-48.0, 208.9), (-59.8, 194.5), (-44.6, 190.2),
               (-39.9, 210.1), (-27.6, 211.0), (-24.0, 178.6), (-10.7, 137.5), (-22.7, 141.3), (-43.0, 131.6),
               (-63.6, 127.1), (-54.6, 81.1), (-68.1, 79.3), (-85.3, 82.0), (-81.5, 95.8), (-78.8, 105.8),
               (-81.7, 127.3), (-91.7, 127.7), (-83.1, 111.2), (-104.6, 106.2), (-101.8, 128.0), (-109.3, 138.6),
               (-117.2, 160.8), (-135.3, 151.7), (-152.8, 154.2), (-174.7, 153.1), (-189.9, 168.1)]
    o = ring(outline)
    # Its mark: the studio domes with their glazed lanterns over the colonnade's brick piers.
    mark = ['..#.....#..',
            '.###...###.',
            '.###.#.###.',
            '#####.#####',
            '###########',
            '###########',
            '#..#..#..#.',
            '#..#..#..#.',
            '#..#..#..#.']
    # Seen from the lawn to the south-west, as in the photographs: the camera looks north-east across the western arc.
    return {'o': [o], 'p': p, 'v': 35, 'g': mark}
