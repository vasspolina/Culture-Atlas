"""Kistefos, Jevnaker: the old pulp mill of Kistefos Traesliberi (brick, from 1889; production 1890 to 1955; a museum
since 1996) and The Twist, the gallery that bridges the Randselva 320 m upstream (BIG, Bjarke Ingels Group, opened 2019).

The record's pin stands in the mill yard, by the brick mill that OpenStreetMap names "Kistefosmuseet"; The Twist
(OpenStreetMap "The Twist", Wikidata Q111546399) crosses the river to the west. Both are drawn here, each on its mapped
outline (both traced from the Norwegian building register and matching the aerial view).

The Twist. Sources: Wikimedia Commons "The Twist I.jpg", "The Twist II.jpg", "The Twist III.jpg", "The Twist.jpg"
(from the south-east bank and the north bank) and an aerial view. A straight gallery beam turned through 90 degrees in
the middle: a tall, narrow, closed box on the low south bank, a wide, low box glazed down its east side and north end
on the north bank, and a twisted middle whose lowest corner hangs below the tall box like a keel. Published: about
1,000 m2; 60 m across the river (the 87 m quoted for the whole structure fits the 84 m mapped body); a 16 m bridge to
the south entrance and a 9 m footbridge at the north end. Estimated: the section 15.9 by 9.9 m, taken from the mapped
widths of the two ends (one section turned a quarter, as the architects describe it), and turned about one middle line
9.5 m up, so the tall end stands 1.55 to 17.45 m and the low end 4.55 to 14.45 m; the twist from along 30 to 46 (where
the mapped sides bend); the glazed basement under the north end on the bank. `along` runs south-south-east (bearing
168.5) down the gallery's middle line from its north face; `out` runs to its right, west-south-west; the middle line is
at out = 1.4.

The mill. Sources: Commons "Kistefoss Pulp Mill.jpg" (the brick ranges, gables and the four-storey block), "Kistefos BG
23.jpg" (the gable over the three tailrace arches) and the aerial view (the roofs). The aerial view shows a large hall
with an east-west ridge, a wing with a north-south ridge running south from its west end, and two smaller blocks to the
north, joined by a low link. All heights are estimated from the photographs: the hall 14 m to the eaves and 20 m to
the ridge; the south wing 15 m; the north block of four storeys 15.5 m; the low north wing 10 m. `along` runs east
(bearing 92.5) with the hall; `out` runs south.
"""
import math


def draw(h):
    part = h.part
    p = []

    # ---- The mill, at the pin ----
    m = h.site(92.5)

    def ring(pts):
        return m.ring(pts)
    # The hall, its ridge east-west, gables to the river (west) and the yard (east).
    p.append(part(ring([(-28.7, 20.9), (11.1, 17.3), (12.7, 43.6), (-27.0, 44.2)]), 0, 20.0, 6.0, 'gabled'))
    # The wing that runs south from the hall's west end, its ridge north-south.
    p.append(part(ring([(-27.0, 44.2), (-15.0, 44.6), (-13.7, 60.9), (-25.7, 62.0)]), 0, 15.0, 4.0, 'gabled'))
    # North of the hall: the four-storey block, a low link and the low north wing.
    p.append(part(ring([(-26.4, 9.6), (-17.1, 8.8), (-14.1, 8.5), (-13.1, 19.5), (-25.4, 20.6)]), 0, 15.5, 2.5, 'gabled'))
    p.append(part(ring([(-24.8, 5.1), (-18.2, 3.6), (-17.1, 8.8), (-23.9, 9.4)]), 0, 8.0))
    p.append(part(ring([(-28.8, -5.9), (-16.8, -8.6), (-14.3, 2.6), (-26.3, 5.4)]), 0, 10.0, 3.0, 'gabled'))

    # ---- The Twist, 320 m west ----
    t = h.site(168.5, 60.2220727, 10.3637196)
    c = 1.4                    # out of the middle line
    a, b = 4.95, 7.95          # half the section: across and up at the tall south end
    zc = 9.5                   # height of the middle line
    a0, a1 = 30.0, 46.0        # the twist, from the wide end to the tall end
    # The wide, low north end, glazed on its east side; under it, on the bank, the glazed basement and the stair.
    p.append(part(t.box(0, a0, c - b, c + b), zc - a, zc + a))
    p.append(part(t.box(1.0, 26.0, c - b + 1.2, c + b - 1.2), 0, zc - a))
    p.append(part(t.ring([(3.9, 9.0), (3.9, 12.9), (6.4, 12.9), (6.6, 10.8), (11.0, 10.8), (11.0, 9.0)]), 0, zc - a))
    # The tall, narrow south end, closed, on the south bank.
    p.append(part(t.box(a1, 83.9, c - a, c + a), zc - b, zc + b))
    p.append(part(t.box(78.0, 83.9, c - a, c + a), 0, zc - b))
    # The twist: slices along the beam, each the turned section cut into horizontal layers.
    n, layers = 8, 4
    for i in range(n):
        s0, s1 = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n
        th = math.radians(90.0 * (a1 - (s0 + s1) / 2) / (a1 - a0))
        # corners (x to the east, z up), turned clockwise as seen looking north: the tall end's roof becomes the east side
        corners = [(x * math.cos(th) + z * math.sin(th), -x * math.sin(th) + z * math.cos(th))
                   for x, z in ((-a, -b), (a, -b), (a, b), (-a, b))]
        zlo, zhi = min(z for _, z in corners), max(z for _, z in corners)
        for j in range(layers):
            l0, l1 = zlo + (zhi - zlo) * j / layers, zlo + (zhi - zlo) * (j + 1) / layers
            zm = (l0 + l1) / 2
            xs = []
            for k in range(4):
                (x0, z0), (x1, z1) = corners[k], corners[(k + 1) % 4]
                if (z0 - zm) * (z1 - zm) <= 0 and z0 != z1:
                    xs.append(x0 + (x1 - x0) * (zm - z0) / (z1 - z0))
            if len(xs) < 2 or max(xs) - min(xs) < 0.3:
                continue
            # east is the negative side of `out`
            p.append(part(t.box(s0, s1, c - max(xs), c - min(xs)), round(zc + l0, 2), round(zc + l1, 2)))
    # The bridges: 9 m at the north end, at the upper floor; 16 m to the south entrance.
    p.append(part(t.box(-9.1, 0.0, 6.2, 7.8), zc - a - 0.8, zc - a + 1.1))
    p.append(part(t.ring([(83.9, 3.2), (100.1, 3.2), (100.1, 5.4), (83.9, 5.5)]), zc - b - 0.6, zc - b + 1.2))

    mill = [[10.369525, 60.222389], [10.369536, 60.222395], [10.369531, 60.222449], [10.369093, 60.222439],
            [10.369084, 60.222538], [10.369029, 60.222537], [10.369013, 60.222584], [10.369085, 60.222591],
            [10.369049, 60.222693], [10.368829, 60.222673], [10.368865, 60.222571], [10.368892, 60.222573],
            [10.368905, 60.222534], [10.368861, 60.222533], [10.36887, 60.222434], [10.368809, 60.222433],
            [10.368826, 60.22225], [10.368814, 60.222245], [10.368831, 60.222063], [10.368841, 60.222064],
            [10.36899, 60.222067], [10.36905, 60.222068], [10.369038, 60.222202], [10.369541, 60.222213],
            [10.369525, 60.222389]]
    twist = [[10.363549, 60.222139], [10.363582, 60.222058], [10.363561, 60.222056], [10.363574, 60.222025],
             [10.363506, 60.222015], [10.363515, 60.221993], [10.363552, 60.221995], [10.363568, 60.221957],
             [10.363593, 60.221959], [10.363675, 60.22176], [10.36377, 60.221661], [10.363912, 60.221323],
             [10.363925, 60.221325], [10.363984, 60.221182], [10.364, 60.221184], [10.364024, 60.221186],
             [10.363965, 60.221329], [10.364081, 60.22134], [10.363958, 60.22167], [10.363958, 60.221742],
             [10.363932, 60.221849], [10.36383, 60.222084], [10.36361, 60.222061], [10.363577, 60.222142],
             [10.363562, 60.22214], [10.363549, 60.222139]]
    # Its mark: The Twist from the south-east bank, the tall box turning down into the low glazed box.
    mark = ['#####......',
            '######.....',
            '#######....',
            '###########',
            '###########',
            '###########',
            '###########',
            '######.....',
            '.....#.....']
    # The camera looks north-west, as in the photographs from the south-east bank: the tall end, the twist and the
    # glazed east side of the low end; the mill stands to the right, in front.
    return {'o': [mill, twist], 'p': p, 'v': 315, 'g': mark}
