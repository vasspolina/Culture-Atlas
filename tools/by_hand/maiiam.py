"""MAIIAM Contemporary Art Museum, 122 Moo 7, Ton Pao, San Kamphaeng, Chiang Mai (all(zone), Rachaporn Choochuey;
opened July 2016).

An old warehouse converted into galleries, with a new block added along its road side (north-east). The new block's
street wall is clad in thousands of small mirror tiles in vertical bands, after the glass mosaic of Thai temples. The
wall runs the length of the road side. Its top rises from the south-east end, where a glazed cafe opens at its foot,
to a tall point at the north-west tip, where it meets the warehouse's white gable end.

Sources: OpenStreetMap way 98600701 "Maiiam" (the warehouse only: a 45 m by 41 m rectangle, no height). It matches
the roof on the Esri World Imagery aerial to about 2 m, and its outline is used as it is. The aerial also shows the
warehouse's shallow gable, ridge running north-west to south-east down the middle, and the new block as a strip in
front of it. That strip is narrow at the north-west and about 10 m deep at the south-east, with a slightly bowed
street face. The aerial leans: walls facing south-west show, and the block's roof is displaced about 4 m north-east
from its foot, more than the warehouse's is, so it stands taller than the warehouse. It is drawn at its foot. Photographs
seen: designboom's set of 26 Sep 2016 (photographer Soopakorn Srisakul): the street front head-on, the cafe by day and by
night, and the north-west tip beside the warehouse's gable. Published: site 3,700 sq m, floor area 3,330 sq m
(designboom). Estimated: every height. The cafe's glazing (about 3.2 m) used as a scale in the head-on photograph
gives about 11 m for the wall at the south-east and 13 to 14 m at the north-west tip. The warehouse is drawn with
7 m eaves and a 10.5 m ridge, under the mirror wall as the photographs show. The red-tiled house to the north-west
(way 436727855) is a separate building and is not drawn.

Frame: h.site(124) at the pin, which falls in the middle of the warehouse: `along` runs south-east along the road
front, `out` runs south-west into the site (negative out is toward the road), in metres.
"""

# The warehouse: OpenStreetMap way 98600701, [lon, lat].
WAREHOUSE = [[99.0933583, 18.7570113], [99.0935729, 18.7573186], [99.0939296, 18.7570951],
             [99.0937124, 18.7567852], [99.0933583, 18.7570113]]
EAVE, RIDGE = 7.0, 10.5

# The new block's street face, (along, out), measured on the aerial and moved 4 m to its foot; its back is the
# warehouse's road-side wall at out -20.5.
FACE = [(-20.0, -22.0), (-12.0, -24.0), (-4.6, -26.1), (4.8, -29.0), (12.0, -31.0), (18.0, -32.3)]
BACK = -20.4
TOP_NW, TOP_SE = 14.0, 11.0


def face_out(a):
    for (a0, o0), (a1, o1) in zip(FACE, FACE[1:]):
        if a0 <= a <= a1:
            return o0 + (o1 - o0) * (a - a0) / (a1 - a0)
    return FACE[-1][1]


def draw(h):
    s = h.site(124)
    part = h.part
    p = [part(WAREHOUSE, 0, RIDGE, RIDGE - EAVE, 'gabled')]
    # The mirrored block in eight steps, its top falling from the north-west tip to the south-east end.
    n = 8
    a0, a1 = FACE[0][0], FACE[-1][0]
    for i in range(n):
        x0, x1 = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n
        top = TOP_NW + (TOP_SE - TOP_NW) * (i + 0.5) / n
        p.append(part(s.ring([(x0, BACK), (x1, BACK), (x1, face_out(x1)), (x0, face_out(x0))]), 0, round(top, 2)))
    # The rounded south-east end, turning back to the warehouse.
    p.append(part(s.ring([(a1, BACK), (a1 + 1.5, BACK - 1.0), (a1 + 1.5, -30.0), (a1, FACE[-1][1])]), 0, TOP_SE))
    block = [(FACE[0][0], BACK)] + FACE + [(a1 + 1.5, -30.0), (a1 + 1.5, BACK - 1.0), (a1, BACK)]
    o = [WAREHOUSE, s.ring(block)]
    # Its mark: the mirror wall from the road, banded, rising to the right, the glazed cafe low on the left.
    mark = ['.........##',
            '.......####',
            '.....######',
            '...########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '....#.#.#.#',
            '....#.#.#.#',
            '###########']
    # Seen from the road, looking south-west at the mirrored front.
    return {'o': o, 'p': p, 'v': 214, 'g': mark}
