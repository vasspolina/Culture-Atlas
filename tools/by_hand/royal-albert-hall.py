"""Royal Albert Hall, Kensington Gore, London (Francis Fowke and Henry Y. D. Scott, Royal Engineers; dome by
Rowland Mason Ordish; built 1867-1871). The south porch (Door 12) was rebuilt in the 2000s on the scale of the others.

Sources: the hall's Wikipedia article (elliptical plan, external axes 83 m by 72 m, internal 67 m by 56 m; glass and
wrought-iron dome; 41 m to the top), two Wikimedia Commons photographs ("Royal Albert Hall from the Albert Memorial -
geograph.org.uk - 6698089.jpg", the north side with Door 6; "Royal Albert Hall, Londres, Inglaterra, 2022-11-25, DD
35.jpg", the south porch's pediment behind the Prince Albert statue), and OpenStreetMap's footprint, whose main ellipse
(84 m by 73 m) and four porches are right and are kept: the outline is its ring, the porch boxes are read from it.
Published: the plan axes and the 41 m total. Estimated from the north photograph, scaled to the 41 m: the arcaded wall
to the balustrade 20 m, the frieze wall set back behind the balcony to 27.5 m, the attic drum to 32 m, the glass dome
to 40 m and the low lantern ring to 41 m; the porches 20 m (the south porch's pediment to 27 m); the narrow canopy band
round the ground storey. OpenStreetMap had the dome to 43.8 m and the lantern to 46.6 m, higher than published.

`along` runs up the long axis of the ellipse, from the south porch (Prince Consort Road steps) to the north porch
(Kensington Gore, facing the Albert Memorial), bearing 352; `out` runs east. The frame's origin is the ellipse's middle.
"""
import math

OUTLINE = [
    [-0.177936, 51.500905], [-0.177943, 51.500904], [-0.177943, 51.500907], [-0.17802, 51.500901],
    [-0.17802, 51.500897], [-0.17805, 51.500895], [-0.178068, 51.501015], [-0.178073, 51.501015],
    [-0.178077, 51.501038], [-0.178049, 51.50104], [-0.178048, 51.501034], [-0.177969, 51.501038],
    [-0.177969, 51.501041], [-0.177961, 51.501041], [-0.17795, 51.501099], [-0.17793, 51.50115],
    [-0.177903, 51.501196], [-0.177839, 51.501267], [-0.177779, 51.501312], [-0.177714, 51.501346],
    [-0.17759, 51.501387], [-0.1776, 51.501441], [-0.17761, 51.50144], [-0.177613, 51.501456],
    [-0.177559, 51.501459], [-0.177558, 51.501454], [-0.177439, 51.501464], [-0.177441, 51.501469],
    [-0.177383, 51.501474], [-0.177378, 51.501403], [-0.177324, 51.501402], [-0.177252, 51.50139],
    [-0.177132, 51.501354], [-0.177033, 51.501301], [-0.176954, 51.50124], [-0.176913, 51.501193],
    [-0.176873, 51.501129], [-0.176863, 51.501129], [-0.176863, 51.501126], [-0.17677, 51.50114],
    [-0.176752, 51.501018], [-0.176747, 51.501018], [-0.176743, 51.500997], [-0.176774, 51.500995],
    [-0.176775, 51.500999], [-0.176826, 51.500995], [-0.176825, 51.500991], [-0.176845, 51.50099],
    [-0.176847, 51.500959], [-0.17686, 51.500906], [-0.176889, 51.50085], [-0.176923, 51.500803],
    [-0.176986, 51.50074], [-0.177048, 51.500699], [-0.177081, 51.500682], [-0.177167, 51.500649],
    [-0.177226, 51.500634], [-0.177216, 51.500587], [-0.177206, 51.500588], [-0.177202, 51.50057],
    [-0.177258, 51.500566], [-0.177259, 51.500571], [-0.177385, 51.500563], [-0.177384, 51.500558],
    [-0.17744, 51.500555], [-0.177442, 51.500572], [-0.177434, 51.500572], [-0.177441, 51.500621],
    [-0.177506, 51.500628], [-0.177595, 51.500647], [-0.177668, 51.500675], [-0.177734, 51.500706],
    [-0.177802, 51.500751], [-0.177859, 51.500799], [-0.177902, 51.500849], [-0.177936, 51.500905]
]


def draw(h):
    s = h.site(352, 51.501014, -0.177402)
    part = h.part

    def ellipse(ra, ro, n=48):
        return s.ring([(ra * math.cos(2 * math.pi * i / n), ro * math.sin(2 * math.pi * i / n)) for i in range(n)])

    def band(ra0, ro0, ra1, ro1, deg0, deg1, n=12):
        t = [math.radians(deg0 + (deg1 - deg0) * i / n) for i in range(n + 1)]
        outer = [(ra1 * math.cos(x), ro1 * math.sin(x)) for x in t]
        inner = [(ra0 * math.cos(x), ro0 * math.sin(x)) for x in reversed(t)]
        return s.ring(outer + inner)

    p = []
    # The drum in three steps: the arcaded wall to the balustrade, the frieze wall behind the balcony, the attic.
    p.append(part(ellipse(42.0, 36.5), 0, 20.0))
    p.append(part(ellipse(40.6, 35.1), 20.0, 27.5))
    p.append(part(ellipse(37.0, 31.6), 27.5, 32.0))
    # The glass and iron dome and the low ring of the lantern on its crown.
    p.append(part(ellipse(31.5, 26.5), 32.0, 40.0, 8.0, 'dome'))
    p.append(part(ellipse(6.0, 5.0, 24), 39.0, 41.0))
    # The canopy band round the ground storey, between the porches.
    for d0, d1 in ((14, 76), (104, 166), (194, 256), (284, 346)):
        p.append(part(band(41.5, 36.0, 44.0, 38.4, d0, d1), 3.4, 4.2))
    # Door 6, the north porch on Kensington Gore: flat-topped at the balustrade.
    p.append(part(s.box(38.0, 50.8, -7.9, 8.2), 0, 20.0))
    # Doors 3 and 9, the east and west porches, with low pitched roofs across them.
    for o0, o1 in ((32.0, 45.3), (-46.3, -32.0)):
        q = part(s.box(-8.0, 8.8, o0, o1), 0, 20.0, 2.0, 'gabled')
        q[6] = 1
        p.append(q)
    # Door 12, the south porch over the Prince Consort Road steps: its pediment rises against the frieze.
    q = part(s.box(-50.9, -38.0, -9.7, 6.9), 0, 27.0, 5.0, 'gabled')
    q[6] = 1
    p.append(q)

    g = ['....###....',
         '..#######..',
         '.#########.',
         '###########',
         '...........',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '#.#.#.#.#.#',
         '###########']
    return {'o': [OUTLINE], 'p': p, 'v': 172, 'g': g}
