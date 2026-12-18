"""Kigali Genocide Memorial, Gisozi, Kigali (begun by Kigali City Council in 2000; fitted out by the Aegis Trust and
opened in 2004).

The memorial house is a two-storey building on a four-leaf plan: four wings with rounded ends, set on the diagonals,
under dark tiled roofs whose ridges cross in the middle. OpenStreetMap (way 25796157, named Kigali Genocide Memorial)
outlines the plan well; it lines up with the Esri aerial view, so the outline is kept here as the ground. It carries no
height. The roofs come from the aerial view: a ridge down each wing, and the rounded end roofed in facets that meet at
the middle of the lobe. The walls (cream render, two storeys, a small gable over each wing's end, left out here) come
from photographs on Wikimedia Commons: the forecourt with the Kwibuka letters (looking south-west, a wing's end square
to the camera), the garden with the fountain (looking south over the city to the city centre's towers) and the Dave
Proffer view from the terrace. The lobe centres and radii are fitted to the mapped
outline; the north-east wing, towards the car park and the entrance, runs about 4 m further than the other three.
No dimensions are published: the eaves at 7 m (two storeys on a low plinth) and the ridges at 10.5 m are estimates from
the photographs, scaled by the width of a gable end.

`along` runs up the north-east wing from the middle of the building (bearing 43); `out` runs to its right, down the
south-east wing. The record's pin lies about 50 m south of the building, among the trees below the mass graves; the
building's middle is at -1.93126, 30.06015.
"""

OUTLINE = [(30.0601372, -1.9313551), (30.0601109, -1.9313705), (30.0600932, -1.9313763), (30.0600738, -1.9313779),
           (30.0600548, -1.9313734), (30.0600399, -1.9313641), (30.0600284, -1.9313503), (30.0600249, -1.9313322),
           (30.0600234, -1.931314), (30.0600286, -1.9312968), (30.0600433, -1.9312735), (30.0600602, -1.9312582),
           (30.0600346, -1.931219), (30.0600301, -1.9311972), (30.0600336, -1.9311762), (30.0600434, -1.9311602),
           (30.0600566, -1.9311499), (30.0600716, -1.9311451), (30.060089, -1.931143), (30.0601106, -1.9311471),
           (30.060133, -1.9311585), (30.0601654, -1.9311897), (30.0601926, -1.9311605), (30.0602271, -1.9311443),
           (30.0602643, -1.9311397), (30.0602917, -1.9311438), (30.06031, -1.9311661), (30.0603079, -1.9311932),
           (30.0602964, -1.9312229), (30.0602665, -1.9312498), (30.0602292, -1.9312672), (30.0602634, -1.9313142),
           (30.0602667, -1.9313338), (30.0602627, -1.9313534), (30.0602519, -1.9313708), (30.0602349, -1.9313839),
           (30.0602157, -1.9313896), (30.0601957, -1.9313915)]


def draw(h):
    s = h.site(43, -1.9312619, 30.0601464)
    part = h.part
    ring = [[round(x, 7), round(y, 7)] for x, y in OUTLINE]
    ring.append(ring[0])
    eave, ridge = 7.0, 10.5
    # The walls: the mapped four-leaf plan, two storeys to the eaves.
    p = [[[ring], 0, eave, 0, '', None, 0]]
    # The four wings: (lobe centre along, out, its radius), fitted to the mapped outline.
    lobes = [(14.3, 2.6, 6.2),     # north-east, the long wing towards the entrance
             (-1.2, 10.1, 6.5),    # south-east
             (-9.8, -1.0, 6.4),    # south-west
             (0.8, -9.5, 6.4)]     # north-west
    # Two gabled roofs that cross in the middle, each running from one lobe's centre to the opposite one's, so that the
    # ridges run down the wings (north-east to south-west, north-west to south-east), as the aerial view shows.
    w = 6.0
    for (a0, o0, _), (a1, o1, _) in ((lobes[2], lobes[0]), (lobes[3], lobes[1])):
        if abs(a1 - a0) > abs(o1 - o0):
            quad = [(a0, o0 - w), (a1, o1 - w), (a1, o1 + w), (a0, o0 + w)]
        else:
            quad = [(a0 - w, o0), (a1 - w, o1), (a1 + w, o1), (a0 + w, o0)]
        p.append(part(s.ring(quad), eave, ridge, ridge - eave, 'gabled'))
    # Each rounded end, roofed in facets that rise to the ridge at the lobe's centre; the eaves overhang the wall a little.
    for a, o, r in lobes:
        p.append(part(s.circle(a, o, r + 0.4, 12), eave, ridge, ridge - eave, 'pyramidal'))
    # Its mark: the four-leaf plan as it reads from above.
    mark = ['..##...##..',
            '.####.####.',
            '#####.#####',
            '#####.#####',
            '.#########.',
            '..#######..',
            '.#########.',
            '#####.#####',
            '#####.#####',
            '.####.####.',
            '..##...##..']
    # Seen from the forecourt by the car park, as in the photographs: the camera looks south-west at the north-east
    # wing's gable end, with the city behind.
    return {'o': [ring], 'p': p, 'v': 220, 'g': mark}
