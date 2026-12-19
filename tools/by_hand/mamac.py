"""MAMAC, Musee d'art moderne et d'art contemporain, Place Yves Klein, Nice (Yves Bayard and Henri Vidal, opened
21 June 1990; closed for renovation since January 2024, the building still standing).

Four square towers clad in white Carrara marble stand at the four points of a cross around an open octagonal well
over Place Yves Klein, on the slab that covers the Paillon. Each tower pushes a half-cylinder into the well. Four
glazed bridges with round-topped vaults join the towers at the diagonals, high above the ground, so the whole reads as
the "tetrapod arch" of the sources. Traverse Garibaldi runs through under two of the bridges: the one facing Place
Garibaldi is the famous glass arch over the street. The roofs of the towers are terraces. The theatre that stood
next door on the Promenade des Arts was a separate building and is not drawn.

Sources: OpenStreetMap relation 1949582 (outer ring way 143921079, height 28; inner ring Place Yves Klein), whose
four tower squares and diagonal links match the Esri World Imagery aerial (the aerial shows the towers, the
half-cylinders, the four vaulted bridges and the dark well). Photographs seen: Wikimedia Commons "Place Garibaldi
MAMAC Nice" (the glass arch over the street from Place Garibaldi), "Nice - Promenade des Arts - View SSW on Musee
d'Art-Moderne" (two towers and an arch between them from the north), "Mamac (131408767)" (inside a glazed bridge).
Published: the four towers, marble, glass bridges and roof terraces (museum website, French Wikipedia), height 28 m
(OpenStreetMap) and about 29.5 m (pss-archi, itself an estimate). Estimated: the towers' 20 m squares and their
places are taken from the OpenStreetMap ring and made symmetric (within about 0.5 m); the half-cylinders' 5.5 m
radius and the bridges' 8.6 m depth from the inner ring and the aerial; the bridges' underside at 6.5 m and their
vault from 20.5 m to 25 m are scaled from the Place Garibaldi photograph against the 28 m tower.

Frame: h.site(70.6) at the middle of the well, 43.701446, 7.278499: `along` runs east-north-east with the tower
sides, `out` runs south-south-east, in metres. The street runs diagonally, from (-,-) to (+,+).
"""
import math

LAT, LON = 43.701446, 7.278499
BEARING = 70.6
TOWER_TOP = 28.0
HALF = 10.1           # half the side of a tower
OFF = 27.6            # middle of the well to the middle of a tower
CYL_R = 5.5           # the half-cylinder on each tower's inner face
BRIDGE_IN, BRIDGE_OUT = 10.9, 19.5    # bridge faces, distance from the middle along the diagonal
BRIDGE_LEN = 14.0     # tower to tower, running a little into each tower
BRIDGE_BASE, BRIDGE_TOP, VAULT = 6.5, 25.0, 4.5


def draw(h):
    s = h.site(BEARING, LAT, LON)
    part = h.part
    p, o = [], []
    for ua, uo in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        ca, co = ua * OFF, uo * OFF
        ring = s.box(ca - HALF, ca + HALF, co - HALF, co + HALF)
        p.append(part(ring, 0, TOWER_TOP))
        o.append(ring)
        # the half-cylinder on the inner face, bulging toward the well
        fa, fo = ca - ua * HALF, co - uo * HALF
        t0 = math.atan2(-uo, -ua)
        pts = [(fa + CYL_R * math.cos(t0 + math.radians(d)), fo + CYL_R * math.sin(t0 + math.radians(d)))
               for d in range(-90, 91, 15)]
        p.append(part(s.ring(pts), 0, TOWER_TOP))
    # the four glazed bridges on the diagonals, vaults running out from the well (round tops face the street)
    for sa, so in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        d = (sa / math.sqrt(2), so / math.sqrt(2))
        q = (-d[1], d[0])
        L = BRIDGE_LEN / 2
        pts = [(r * d[0] + t * q[0], r * d[1] + t * q[1])
               for r, t in ((BRIDGE_IN, -L), (BRIDGE_OUT, -L), (BRIDGE_OUT, L), (BRIDGE_IN, L))]
        ring = s.ring(pts)
        p.append([[ring], BRIDGE_BASE, BRIDGE_TOP, VAULT, 'round', None, 1])
        o.append(ring)
    return {
        'o': o,
        'p': p,
        'v': 296,   # from Place Garibaldi, looking up Traverse Garibaldi at the glass arch
        'g': [
            '###.....###',
            '###.###.###',
            '####...####',
            '###.....###',
            '####...####',
            '###.....###',
            '####...####',
            '###.....###',
            '###########',
            '###.....###',
            '###.....###',
        ],
    }
