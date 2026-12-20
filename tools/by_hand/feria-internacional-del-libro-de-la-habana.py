"""Feria Internacional del Libro de La Habana: the fair is held in the Fortaleza de San Carlos de La Cabaña, on the
ridge east of the harbour channel facing Old Havana (begun July 1763 under the engineer Silvestre Abarca, plan revised
with Agustín Crame, finished 1774; UNESCO World Heritage with Old Havana since 1982). The fair has had the fortress as
its main venue since 2001, its stands in the barracks, casemates and squares, so the model is the fortress.

The pin (rounded to 23.148, -82.35) falls on the gorge of the ravelin in front of the main gate, about 48 m north of
the gate in the north curtain, so it is on the fortress's own works.

Sources: OpenStreetMap, whose wall ring for the enceinte (way 23880668), the ravelin (1008780050 and the building
23918422 inside it), the lunette east of the enceinte (23918423) and the barrack blocks match the aerial to a few metres;
an Esri World Imagery aerial (z17 and z18) for the width of the ramparts and terraces and which blocks carry tile roofs;
Wikimedia Commons photographs ("Cabaña fortress.jpg", the moat and main gate from the ravelin; "Caserna Fortalessa de
San Carlos de la Cabaña.JPG" and "Capella Fortalessa de San Carlos de la Cabaña.JPG", the barrack ranges round the
squares; "Havana - Cabañas moat.jpg", a street between the ranges). They show sheer stone walls about ten metres high
over the dry moat on the land side, flat-roofed vaulted ranges of one tall storey round the squares and streets, and a
few later buildings under red tile roofs. Spanish Wikipedia gives the length (over 700 m) and area (about 10 ha), and
names the half-bastions San Francisco and San Lorenzo, the central bastion San Ambrosio, two tenailles and two lunettes.

Published: the length and area only. Estimated from the photographs and the aerial: the escarp and rampart 10 m over
the ground outside (the model stands on one level, so the moat is not dug), the ravelin's casemates 8 m, the lunette
and the south-east outworks 7 m, the harbour-side wall along the cliff 8 m and a few metres thick, the vaulted ranges
10 m, the red-roofed buildings 7 to 11 m to the ridge. The rampart widths (22 m along the north curtain, about 40 m
over the casemates of the San Francisco half-bastion at the north-west end, 10 to 14 m elsewhere) are measured on the
aerial. The squares and streets inside are left at ground level.

The rings are kept in longitude and latitude as OpenStreetMap maps them. The ramparts are bands drawn inward from the
enceinte's wall ring, one strip for each run of sides that share the width and height given in WALL; the frame
`s` (bearing 90) is used only for that: `along` runs east, `out` south, from the pin.
"""

ENCEINTE = [[-82.349665, 23.14616], [-82.349652, 23.146074], [-82.349552, 23.146023], [-82.349527, 23.145985],
            [-82.349463, 23.145924], [-82.349369, 23.145891], [-82.349276, 23.145833], [-82.349308, 23.145791],
            [-82.348647, 23.145327], [-82.348505, 23.145226], [-82.348216, 23.14507], [-82.348149, 23.144861],
            [-82.347259, 23.144748], [-82.347167, 23.144737], [-82.346767, 23.144817], [-82.346971, 23.14502],
            [-82.347613, 23.145665], [-82.347668, 23.145678], [-82.347704, 23.145662], [-82.347706, 23.145611],
            [-82.347694, 23.145529], [-82.347781, 23.145477], [-82.347917, 23.145445], [-82.348006, 23.145564],
            [-82.348596, 23.146791], [-82.34878, 23.146833], [-82.348568, 23.146968], [-82.34843, 23.147016],
            [-82.348347, 23.146926], [-82.348276, 23.146933], [-82.34824, 23.14702], [-82.348348, 23.147764],
            [-82.348365, 23.147887], [-82.349334, 23.147782], [-82.349359, 23.147765], [-82.349383, 23.147748],
            [-82.349367, 23.14768], [-82.349322, 23.147647], [-82.349262, 23.147616], [-82.349274, 23.14749],
            [-82.349398, 23.147341], [-82.349482, 23.147405], [-82.350156, 23.147494], [-82.350206, 23.147502],
            [-82.350883, 23.147626], [-82.351008, 23.147603], [-82.351016, 23.147726], [-82.350995, 23.147813],
            [-82.350978, 23.147869], [-82.350857, 23.147904], [-82.350838, 23.147965], [-82.35086, 23.148018],
            [-82.352166, 23.148583], [-82.352133, 23.148109], [-82.352199, 23.14809], [-82.352235, 23.14799],
            [-82.352215, 23.147946], [-82.352116, 23.147881], [-82.351929, 23.14769], [-82.351843, 23.147288],
            [-82.351672, 23.147156], [-82.351636, 23.147129], [-82.351562, 23.147192], [-82.351449, 23.147098],
            [-82.350771, 23.146734], [-82.350107, 23.14667], [-82.349702, 23.146252], [-82.349665, 23.14616]]

# (width m, height m) for each side of ENCEINTE, side i running from corner i to corner i + 1.
HARBOUR = (6, 8)       # the wall along the cliff over the channel
OUTWORK = (8, 7)       # the low south-east works
WALL = ([HARBOUR] * 13                 # 0-12: the harbour side, east of the barracks
        + [OUTWORK] * 10               # 13-22: round the south-east outworks
        + [(12, 9)]                    # 23: the long land face over the lunette's moat
        + [(6, 10)] * 6                # 24-29: the re-entrant of the east front, round the curved range
        + [(12, 10)] * 2               # 30-31: the east front
        + [(14, 10)] * 9               # 32-40: the north-east bastion and its flank
        + [(22, 10)] * 3               # 41-43: the north curtain with the main gate
        + [(10, 10)] * 7               # 44-50: the flank of the San Francisco half-bastion
        + [(40, 10)]                   # 51: its north-west face, over its casemates
        + [(20, 10)]                   # 52: its west face
        + [HARBOUR] * 14)              # 53-66: the harbour side, west

# The ravelin before the main gate: its casemates round a court open to the gorge (OpenStreetMap building 23918422).
RAVELIN = [[-82.350466, 23.148141], [-82.350255, 23.148096], [-82.350234, 23.14817], [-82.350179, 23.148215],
           [-82.350136, 23.148249], [-82.350005, 23.148313], [-82.34985, 23.148116], [-82.34983, 23.148011],
           [-82.349601, 23.14797], [-82.349623, 23.148134], [-82.349973, 23.14852], [-82.350331, 23.148349],
           [-82.350373, 23.148327], [-82.350466, 23.148141]]
RAVELIN_WALL = [[-82.349973, 23.14852], [-82.350331, 23.148349], [-82.350373, 23.148327], [-82.350466, 23.148141],
                [-82.350255, 23.148096], [-82.350066, 23.148055], [-82.34983, 23.148011], [-82.349601, 23.14797],
                [-82.349623, 23.148134], [-82.349973, 23.14852]]

# The lunette east of the enceinte; its faces are sides 2 to 5 of this ring.
LUNETTE = [[-82.347492, 23.146467], [-82.347513, 23.146264], [-82.347629, 23.146148], [-82.34753, 23.146026],
           [-82.347386, 23.146126], [-82.347216, 23.146602], [-82.347758, 23.146805], [-82.347915, 23.146762],
           [-82.347853, 23.146599], [-82.347761, 23.146623], [-82.347525, 23.146524], [-82.347492, 23.146467]]
LUNETTE_WALL = [None, None, (10, 7), (10, 7), (10, 7), (10, 7), None, None, None, None, None]

# Buildings inside, as OpenStreetMap outlines them: (ring, top, roof height, roof shape).
BLOCKS = [
    # the vaulted barrack ranges south of the north curtain, flat-roofed terraces
    ([[-82.351359, 23.147423], [-82.351407, 23.147144], [-82.350324, 23.146986], [-82.350275, 23.147265]], 10, 0, ''),
    # the block east of them, under a low red tile roof
    ([[-82.350182, 23.147254], [-82.350227, 23.146989], [-82.349698, 23.146913], [-82.349653, 23.147178]], 11, 2, 'hipped'),
    # the long casemated block at the south-east end, flat-roofed
    ([[-82.349029, 23.146481], [-82.348772, 23.146579], [-82.348277, 23.14548], [-82.348534, 23.145382]], 10, 0, ''),
    # the Comandancia block (Museo de la Comandancia del Che), red tile, gabled
    ([[-82.350543, 23.146921], [-82.350071, 23.146878], [-82.350083, 23.146766], [-82.350555, 23.146809]], 7, 2.5, 'gabled'),
]
# The L-shaped red-roofed building inside the east front, in two gabled wings.
EAST_WINGS = [
    ([[-82.349102, 23.147622], [-82.348472, 23.147712], [-82.348451, 23.14759], [-82.349084, 23.147514]], 10, 3, 'gabled'),
    ([[-82.348481, 23.147586], [-82.348448, 23.147388], [-82.348503, 23.14738], [-82.348485, 23.147273],
      [-82.348641, 23.14725], [-82.348695, 23.147569]], 10, 3, 'gabled'),
]
# The curved range in the south-east outworks.
CURVED = [[-82.347956, 23.145392], [-82.347857, 23.145398], [-82.347768, 23.145415], [-82.347691, 23.145461],
          [-82.347615, 23.145529], [-82.347556, 23.145474], [-82.347636, 23.145396], [-82.347716, 23.145354],
          [-82.347851, 23.145327], [-82.34796, 23.145325]]


def closed(r):
    return r if r[0] == r[-1] else r + [r[0]]


def bands(s, ring, sides, part):
    """Wall drawn inward from a closed ring: side i gets (width, height) sides[i], or nothing for None."""
    pts = [s.of(p) for p in ring[:-1]]
    n = len(pts)
    area = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
    sign = 1 if area > 0 else -1          # which side of each edge is inside
    normals = []
    for i in range(n):
        (a0, o0), (a1, o1) = pts[i], pts[(i + 1) % n]
        da, do = a1 - a0, o1 - o0
        ln = (da * da + do * do) ** 0.5 or 1
        normals.append((-do / ln * sign, da / ln * sign))
    def width(i):
        return sides[i % n][0] if sides[i % n] else 0
    inner = []
    for i in range(n):
        n1, n2 = normals[i - 1], normals[i]
        w1, w2 = width(i - 1), width(i)
        det = n1[0] * n2[1] - n1[1] * n2[0]
        if abs(det) < 0.15:
            x = ((n1[0] + n2[0]) / 2 * max(w1, w2), (n1[1] + n2[1]) / 2 * max(w1, w2))
        else:
            x = ((w1 * n2[1] - w2 * n1[1]) / det, (n1[0] * w2 - n2[0] * w1) / det)
        lim = 2.5 * max(w1, w2, 1)
        ln = (x[0] ** 2 + x[1] ** 2) ** 0.5
        if ln > lim:
            x = (x[0] * lim / ln, x[1] * lim / ln)
        inner.append((pts[i][0] + x[0], pts[i][1] + x[1]))
    # Consecutive sides of one width and height make one strip: the outer corners, then the inner ones back.
    start = next((i for i in range(n) if sides[i] != sides[i - 1]), 0)
    out, i = [], start
    while i < start + n:
        j = i
        while j + 1 < start + n and sides[(j + 1) % n] == sides[i % n]:
            j += 1
        if sides[i % n]:
            idx = [k % n for k in range(i, j + 2)]
            out.append(part(s.ring([pts[k] for k in idx] + [inner[k] for k in reversed(idx)]), 0, sides[i % n][1]))
        i = j + 1
    return out


def draw(h):
    s = h.site(90)
    part = h.part
    p = []
    p += bands(s, ENCEINTE, WALL, part)
    p.append(part(RAVELIN, 0, 8))
    p += bands(s, LUNETTE, LUNETTE_WALL, part)
    for ring, top, roof, shape in BLOCKS + EAST_WINGS:
        p.append(part(closed(ring), 0, top, roof, shape))
    p.append(part(closed(CURVED), 0, 6))

    outline = [ENCEINTE, RAVELIN_WALL, LUNETTE]
    # Its mark: a domed stone sentry box (garita) corbelled out from the corner of the rampart.
    mark = ['....###....',
            '...#####...',
            '...#.#.#...',
            '...#####...',
            '....###....',
            '.....#.....',
            '###########',
            '#.##.##.##.',
            '###########',
            '###########',
            '###########']
    # From Old Havana across the channel, looking north-east at the harbour front.
    return {'o': outline, 'p': p, 'v': 40, 'g': mark}
