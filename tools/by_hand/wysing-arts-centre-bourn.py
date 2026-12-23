"""Wysing Arts Centre, Bourn: the gallery.

Wysing is a former dairy farm on Fox Road with about ten buildings: the Grade II farmhouse, studios, the reception
shed and the two-storey glazed studio block by Hawkins\\Brown (2008), and the gallery. The pin stands for the gallery,
a farm hay shed converted in the 1990s: a Dutch barn of corrugated sheet, green walls under a round (barrel) roof,
the arch showing on its gable ends.

Sources: the OpenStreetMap way named "Gallery" (way 624202640, about 14.6 by 9.4 m), which sits behind the reception
shed as the photographs show it; Wikimedia Commons photographs "Wysing Arts Centre, Cambridgeshire, UK" (the arched
roof seen behind the reception from the car park) and "Wysing Arts Centre, site launch 2026" (the green gable end
under its arch); Wikipedia and Design Week on the 2008 redevelopment. No dimensions are published: the plan is the
mapped outline; the wall height (4.5 m) and the crown of the barrel (7.5 m) are estimated from the photographs,
against the doors and the single-storey reception beside it.

along: the long side of the shed, the barrel's axis, running about 160 degrees (to the south-south-east) from its
north corner; out: across it, to the south-west.
"""
import math


def draw(h):
    o = [[-0.0699018, 52.1817439], [-0.0697724, 52.1817733], [-0.0696983, 52.1816503],
         [-0.0698276, 52.181621], [-0.0699018, 52.1817439]]
    # A frame on the north corner, `along` down the long east side to the east corner.
    k = math.cos(math.radians(o[1][1])) * 111320
    bearing = math.degrees(math.atan2((o[2][0] - o[1][0]) * k, (o[2][1] - o[1][1]) * 111320)) % 360
    s = h.site(bearing, o[1][1], o[1][0])
    length = s.of(o[2])[0]          # about 14.6 m
    width = s.of(o[0])[1]           # about 9.4 m, to the south-west
    eave, rise = 4.5, 3.0
    p = [h.part(o, 0, eave)]        # the green walls
    # The barrel, as slabs that narrow across the shed only, so the arch shows on both gable ends: a segment of a
    # circle spanning the width, rising 3 m above the walls.
    r = ((width / 2) ** 2 + rise ** 2) / (2 * rise)
    centre = eave + rise - r
    n = 6
    for i in range(n):
        z0, z1 = eave + rise * i / n, eave + rise * (i + 1) / n
        half = math.sqrt(max(0.0, r * r - ((z0 + z1) / 2 - centre) ** 2))
        half = min(half, width / 2)
        p.append(h.part(s.box(0, length, width / 2 - half, width / 2 + half), round(z0, 2), round(z1, 2)))
    return {
        'o': [o],
        'p': p,
        'v': 160,   # looking down the long axis at the north-west gable end with its arch
        'g': [
            '...#####...',
            '.##.....##.',
            '#.........#',
            '#.........#',
            '###########',
            '#.........#',
            '#...###...#',
            '#...#.#...#',
            '#...#.#...#',
            '#...#.#...#',
            '###########',
        ],
    }
