"""Contemporary Art Museum St. Louis, 3750 Washington Boulevard, Grand Center, St. Louis (Brad Cloepfil, Allied Works
Architecture; opened 19 September 2003).

A two-storey concrete building, 27,000 sq ft, on the corner of Washington Boulevard and the curving North Spring
Avenue. The Pulitzer Arts Foundation (Tadao Ando, 2001) stands next door to the east and is a separate building; it is
not drawn here. The architects describe two ribbons: a ground-floor wall of board-formed concrete around the
galleries, and an upper wall of concrete and steel mesh that runs above it along the street fronts. Behind the upper
wall the gallery roofs sit at several heights. On Washington Boulevard the upper wall overhangs a covered walk at the
entrance; along Spring Avenue the wall follows the street's curve and carries on past the building as a lower
freestanding wall. At the north-east corner a walled court opens toward the Pulitzer.

Sources: OpenStreetMap way 379499179 (outline, one height of 7 m) and the wall beside it; the ground- and upper-floor
plans, two sections and the site plan published on ArchDaily (2011); photographs seen: ArchDaily's "Facade" (the curve
and the freestanding wall from Spring Avenue) and interiors, Wikimedia Commons "Stl contemporary art museum" (from the
Washington and Spring corner), "Contemporarystlouis-net" (the entrance under the overhang) and "Pulitzer Arts
Foundation courtyard". Published: 27,000 sq ft, two storeys (Allied Works). The OpenStreetMap outline matches the
plans to about 1 m once read square to Washington Boulevard: the 4.3 m set-back of the entrance walk (the overhang),
the court, the step in the east side, the curve and the freestanding wall all agree. Estimated: every height, scaled
from the sections at the plans' size (43 m by 55 m): the upper wall's top 9.4 m, the first floor 3.9 m, roofs at 7.3,
9.1 and 7.4 m across the galleries; the freestanding wall 5 m. Which roofs are higher at the classroom bar and the
office bar is not shown in the sections: both are drawn at full height, as the photographs show their walls.

Frame: h.site(119) at the corner of Washington and Spring (the ground-floor corner in OpenStreetMap): `along` runs
east-south-east with Washington Boulevard, `out` runs south-south-west into the block, in metres.
"""
import math

LAT, LON = 38.6407596, -90.2350379
TOP, FLOOR = 9.4, 3.9          # the upper wall's top; the first floor
FRONT = -4.3                   # the upper wall's face on Washington Boulevard (the ground floor stands at 0 west of along 18)
EAST, STEP = 42.85, 30.8       # the east side, and where it steps in south of the court
SOUTH = 50.6

# The Spring Avenue wall, (along, out), from OpenStreetMap way 379499179, north to south.
CURVE = [(0.0, 0.0), (0.2, 3.3), (0.6, 8.6), (1.2, 14.1), (2.2, 20.3), (3.3, 25.8), (4.6, 31.4), (6.1, 36.5),
         (7.9, 41.2), (10.2, 46.4), (12.4, 50.4)]
# The freestanding wall that carries the curve on past the building (OpenStreetMap, barrier=wall).
TAIL = [(12.4, 50.4), (14.7, 54.4), (18.3, 59.5), (21.1, 63.1), (23.6, 66.2)]


def curve_a(o):
    """Where the Spring Avenue wall stands (along) at a given out."""
    for (a0, o0), (a1, o1) in zip(CURVE, CURVE[1:]):
        if o0 <= o <= o1:
            return a0 + (a1 - a0) * (o - o0) / (o1 - o0)
    return CURVE[-1][0] if o > CURVE[-1][1] else CURVE[0][0]


def by_curve(o0, o1, a1):
    """A block from the curved wall to along a1, between out o0 and o1."""
    pts = [(curve_a(o0), o0)] + [(a, o) for a, o in CURVE if o0 < o < o1] + [(curve_a(o1), o1)]
    return pts + [(a1, o1), (a1, o0)]


def strip(line, width):
    """A wall of the given thickness along a line of (along, out), set to its left (into the block for CURVE)."""
    left, right = [], []
    for i, (a, o) in enumerate(line):
        p, q = line[max(i - 1, 0)], line[min(i + 1, len(line) - 1)]
        da, do = q[0] - p[0], q[1] - p[1]
        n = math.hypot(da, do)
        na, no = do / n, -da / n
        left.append((a + na * width, o + no * width))
        right.append((a, o))
    return right + left[::-1]


def draw(h):
    s = h.site(119, LAT, LON)
    part = h.part
    p = []
    # Galleries behind the upper wall: roofs at three heights across the block (the long section).
    p.append(part(s.ring(by_curve(0.2, 16.1, 18.0)), 0, 7.3))            # front gallery, under the entrance overhang
    p.append(part(s.ring(by_curve(16.1, 34.4, STEP)), 0, 9.1))           # main gallery, the high roof
    p.append(part(s.ring(by_curve(34.4, SOUTH, 15.9)), 0, 7.4))          # south gallery
    p.append(part(s.box(15.9, STEP, 34.4, SOUTH), 0, 9.1))               # classroom bar over the south galleries
    # The office bar and the lobby on the north-east, full height to the street.
    p.append(part(s.box(18.0, STEP, FRONT, 16.1), 0, TOP))
    p.append(part(s.box(STEP, EAST, FRONT, 17.4), 0, TOP))
    # The entrance overhang: the upper wall carried out over the covered walk, 4.3 m deep.
    p.append(part(s.box(0.0, 18.0, FRONT, 0.2), FLOOR, 7.3))
    p.append(part(s.box(0.0, 18.0, FRONT, FRONT + 0.6), FLOOR, TOP))     # its parapet, the ribbon's top
    p.append(part(s.box(0.0, 18.0, 0.0, 0.6), 0, FLOOR))                 # the ground-floor wall behind the walk
    # The upper ribbon along Spring Avenue: the curved wall, full height, round the galleries.
    p.append(part(s.ring(strip([(0.0, FRONT)] + CURVE, 0.6)), 0, TOP))
    # The walled court at the north-east corner, open to the sky.
    p.append(part(s.box(EAST - 0.5, EAST, 17.4, 29.4), 0, TOP))
    p.append(part(s.box(37.4, EAST - 0.5, 28.9, 29.4), 0, TOP))
    p.append(part(s.box(STEP, 32.5, 28.9, 29.4), 0, TOP))
    # The freestanding wall carrying the curve on toward Olive Street.
    p.append(part(s.ring(strip(TAIL, 0.5)), 0, 5.0))

    outline = [(0.0, FRONT), (EAST, FRONT), (EAST, 29.4), (STEP, 29.4), (STEP, SOUTH)] + CURVE[::-1]
    o = [s.ring(outline), s.ring(strip(TAIL, 0.5))]
    # Its mark: the Washington Boulevard front, the concrete box floating over the glazed band and the low wall at the
    # entrance, the door at its east end, the corner window at the west end.
    mark = ['...........',
            '###########',
            '###########',
            '###########',
            '#####......',
            '#####.####.',
            '#####.####.']
    # From the Washington and Spring corner, looking south-east at the front and the curve.
    return {'o': o, 'p': p, 'v': 165, 'g': mark}
