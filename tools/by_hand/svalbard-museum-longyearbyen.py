"""Svalbard Museum in the Svalbard Science Centre (Svalbard forskningspark, Forskningsparken), Longyearbyen.

One building on about 390 steel piles, its floors raised clear of the permafrost. It has two parts. The first is the
University Centre in Svalbard (UNIS), built in 1995 to designs by Arkiplan: brown-clad wings under mansard roofs with
rows of dormers, a three-storey block where they turn, and an octagonal canteen pavilion with a pyramid roof and a
glazed lantern on the south side of the west wing. The second is the copper-clad extension by Jarmund/Vigsnaes
(2005-2006), which holds the Svalbard Museum, more of UNIS and the Norwegian Polar Institute. Its arms spread out from a
taller hub: one north-west, one east, and one long arm south to a raised prow, where the museum is. The arms have
sloping copper roofs folded along ridges.

Sources: OpenStreetMap way 1576771201 (building=university, name Forskningsparken, the Svalbard Museum node at the pin
inside it), with ways 1576771202 and 1576771215 (the block north of the 1995 east wing) and 1576771203 (the canteen).
These outlines match the Esri World Imagery aerial to a few metres, and their corners give every part here. The aerial
shows the roofs: each arm has a sunlit slope and a dark slope either side of a ridge, a skylight in the hub, and long
shadows thrown north-east by the 2006 arms. Photographs seen: the six in the UiT Arkitekturguide for Nord-Norge og
Svalbard entry "UNIS Svalbard" (2017). They show the north side with the three-storey block and the red stair tower,
the 1995 mansard wing with the canteen, the red entrance wall under the sloping copper roof, the prow on its posts with
its raking glass, and a distant view from the south. Also e-architect's winter view of the copper facade.
Published: the piles (390), the architects and dates, timber frame with copper cladding (Arkitekturguide), about
8,500 m2 gross. Estimated from the photographs and storey counts: every height. Floors stand 1.5 m above the ground.
The 1995 wings have eaves at about 8 m and tops at 11.5 m. The 1995 block is 13 m. The canteen glazing reaches 5.5 m,
its roof 9.5 m and the lantern 12.5 m. The copper arms have eaves at about 6 m and ridges at 12.5 m, the hub stands at
13.5 m and the prow rises to 11 m.

Frame: h.site(0) at the pin, `along` runs north and `out` runs east, in metres. Corners below are written
(east, north).
"""
import math

LAT, LON = 78.222378, 15.652313
POSTS = 1.5

# The 1995 UNIS building (Arkiplan).
WEST_WING = [(-106.0, 66.0), (-66.1, 51.4), (-70.0, 39.5), (-110.0, 53.0)]
EAST_WING = [(-62.0, 37.0), (-37.0, 27.9), (-39.9, 15.1), (-66.0, 25.5)]
BLOCK = [(-73.0, 44.0), (-62.0, 46.5), (-57.5, 24.0), (-68.5, 22.0)]
CANTEEN = (-84.5, 41.0, 13.0)   # middle and radius of the octagon

# The 2006 copper extension (Jarmund/Vigsnaes): polygon, and the ridge as two points.
NW_ARM = ([(-18.0, 26.0), (-31.0, 63.0), (-29.0, 68.7), (-24.6, 69.1), (-21.1, 65.9), (-6.7, 33.7)],
          ((-12.5, 30.0), (-26.0, 67.0)))
EAST_ARM = ([(12.9, 35.6), (28.6, 50.1), (38.9, 48.9), (39.9, 45.8), (59.4, 38.4), (79.6, 33.4), (80.3, 30.4),
             (83.2, 29.4), (82.9, 16.7), (71.4, 14.9), (58.8, 18.5), (28.7, 20.3)],
            ((20.0, 31.0), (83.0, 24.0)))
SOUTH_ARM = [(-11.9, 11.6), (-7.8, 4.6), (-2.1, -5.2), (1.8, -9.6), (11.5, -32.3), (19.5, -39.2), (22.7, -40.1),
             (42.5, -45.8), (43.0, -41.9), (28.8, 0.3), (17.5, 4.2), (15.7, 8.0)]
SOUTH_RIDGE = ((12.0, 12.0), (34.0, -42.0))
PROW_CUT = -26.0               # the prow: the arm south of this line
NORTH_BLOCK = [(-60.0, 37.0), (-58.1, 47.6), (-50.4, 60.3), (-43.2, 67.5), (-29.0, 68.7), (-31.0, 63.0), (-18.0, 26.0),
               (-33.0, 27.5)]
LINK = [(-37.0, 27.9), (-33.0, 29.7), (-22.7, 34.6), (-18.0, 26.0), (-11.3, 17.6), (-24.5, 22.3), (-39.9, 15.1)]
HUB = [(-18.0, 26.0), (-6.7, 33.7), (12.9, 35.6), (28.7, 30.0), (28.7, 20.3), (15.7, 8.0), (-7.8, 4.6), (-11.9, 11.6),
       (-11.3, 17.6)]

# The ground covered: OpenStreetMap's ways 1576771201, 1576771215 and 1576771203 joined.
OUTLINE = [(-105.1, 66.1), (-66.1, 51.4), (-63.4, 45.2), (-58.1, 47.6), (-50.4, 60.3), (-43.2, 67.5), (-24.6, 69.1),
           (-21.1, 65.9), (-19.9, 62.6), (-6.7, 33.7), (12.9, 35.6), (28.6, 50.1), (38.9, 48.9), (39.9, 45.8),
           (59.4, 38.4), (79.6, 33.4), (80.3, 30.4), (83.2, 29.4), (82.9, 16.7), (71.4, 14.9), (58.8, 18.5),
           (28.7, 20.3), (15.7, 8.0), (17.5, 4.2), (28.8, 0.3), (43.0, -41.9), (42.5, -45.8), (22.7, -40.1),
           (19.5, -39.2), (11.5, -32.3), (1.8, -9.6), (0.6, -9.7), (-0.7, -7.5), (-2.1, -5.2), (-7.8, 4.6),
           (-10.0, 8.3), (-11.9, 11.6), (-11.3, 17.6), (-24.5, 22.3), (-39.9, 15.1), (-68.7, 25.0), (-70.6, 29.3),
           (-71.8, 28.9), (-72.3, 29.5), (-73.1, 28.8), (-74.9, 27.9), (-77.0, 27.4), (-80.1, 27.2), (-83.6, 27.8),
           (-87.7, 28.8), (-91.1, 30.7), (-93.8, 33.0), (-95.9, 36.0), (-97.1, 38.6), (-97.5, 42.2), (-97.5, 45.2),
           (-96.9, 48.4), (-109.8, 52.9), (-108.6, 56.2)]


def clip(poly, a, b, keep_left):
    """The part of a polygon on one side of the line a-b (left: counter-clockwise of a->b)."""
    def side(p):
        v = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
        return v if keep_left else -v
    out = []
    for i in range(len(poly)):
        p, q = poly[i], poly[(i + 1) % len(poly)]
        sp, sq = side(p), side(q)
        if sp >= 0:
            out.append(p)
        if (sp >= 0) != (sq >= 0):
            t = sp / (sp - sq)
            out.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t))
    return out


def bearing(a, b):
    return math.degrees(math.atan2(b[0] - a[0], b[1] - a[1])) % 360


def draw(h):
    s = h.site(0, LAT, LON)

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])
    part = h.part
    p = []

    def folded(poly, ridge, eave, top):
        """A copper roof folded along a ridge: two slopes, each falling away from it."""
        a, b = ridge
        axis = bearing(a, b)
        for keep_left, faces in ((True, (axis + 270) % 360), (False, (axis + 90) % 360)):
            half = clip(poly, a, b, keep_left)
            if len(half) >= 3:
                p.append([[ring(half)], POSTS, top, round(top - eave, 2), 'skillion', round(faces), 0])

    # The 1995 building: the mansard wings, the three-storey block where they turn, the canteen and its lantern.
    p.append(part(ring(WEST_WING), POSTS, 11.5, 3.5, 'mansard'))
    p.append(part(ring(EAST_WING), POSTS, 11.5, 3.5, 'mansard'))
    p.append(part(ring(BLOCK), POSTS, 13.0))
    ce, cn, cr = CANTEEN
    octagon = [(ce + cr * math.cos(math.radians(22.5 + 45 * i)), cn + cr * math.sin(math.radians(22.5 + 45 * i)))
               for i in range(8)]
    p.append(part(ring(octagon), POSTS, 5.5))
    p.append(part(ring(octagon), 5.5, 9.5, 4.0, 'pyramidal'))
    lantern = [(ce + 1.8 * math.cos(math.radians(22.5 + 45 * i)), cn + 1.8 * math.sin(math.radians(22.5 + 45 * i)))
               for i in range(8)]
    p.append(part(ring(lantern), 9.0, 12.5, 1.2, 'pyramidal'))

    # The 2006 copper extension: the hub, the arms with folded roofs, the block to the north, the entrance link.
    p.append(part(ring(HUB), POSTS, 13.5))
    folded(*NW_ARM, eave=7.0, top=13.0)
    folded(*EAST_ARM, eave=6.0, top=12.5)
    a, b = SOUTH_RIDGE
    north = clip(SOUTH_ARM, (0.0, PROW_CUT), (1.0, PROW_CUT), True)
    folded(north, (a, b), eave=6.0, top=12.5)
    # The prow: one slope rising south to the raised point over the museum's end.
    prow = clip(SOUTH_ARM, (0.0, PROW_CUT), (1.0, PROW_CUT), False)
    p.append([[ring(prow)], POSTS, 11.0, 4.5, 'skillion', round((bearing(a, b) + 180) % 360), 0])
    # North of the 1995 east wing: lower, its slope falling to the north road.
    p.append([[ring(NORTH_BLOCK)], POSTS, 10.5, 3.5, 'skillion', 330, 0])
    # The entrance side, the red wall under a copper slope that falls to the forecourt.
    p.append([[ring(LINK)], POSTS, 12.0, 5.5, 'skillion', 200, 0])

    o = ring(OUTLINE)
    # Its mark: from the south, the copper prow and folded roofs over a row of posts.
    mark = ['...........',
            '......##...',
            '#....#####.',
            '##..#######',
            '###########',
            '###########',
            '#.#.#.#.#.#']
    # Seen from the south-south-west, from the road below, looking at the prow and the entrance side.
    return {'o': [o], 'p': p, 'v': 25, 'g': mark}
