"""Mehrangarh Fort, Jodhpur (founded by Rao Jodha, 1459; most of what stands from Maharaja Jaswant Singh, 1638 to 1678,
and his successors; Jai Pol 1806), where the Mehrangarh Museum Trust keeps its museum in the palaces.

There is no mapped building here. OpenStreetMap maps the fort's outer wall as one ring (way 31725311, `Mehrangarh`,
Wikidata Q1483099), the inner wall along the west cliff (way 802697431) and the broad east rampart that faces the old
city (way 802697426), but none of the palaces. The palaces and the great walled court south of them are laid out here
from Esri World Imagery (about 0.5 m a pixel), checked against the walls OpenStreetMap maps, which sit on the imagery.
The massing and the views come from the Wikimedia Commons photograph of the fort seen from Jaswant Thada
(Mehrangarh_Fort_sanhita.jpg): the palace stands at the north end of the ridge and rises above the sheer north and east
ramparts. Published: walls up to 36 m high and 21 m wide, and the fort 122 m above the plain (Wikipedia). Estimated
from that photograph and from shadows in the imagery: every height below. The rock the fort stands on is not drawn, so
heights are counted from the foot of the east rampart: the rampart 32 m, the palace blocks 40 to 46 m, the court's
walls 26 m, the inner west wall 22 m and the outer wall 12 m.

The frame is square to the compass: `along` runs north and `out` runs east from the pin, which sits in the open
ground just west of the great court, inside the walls. The palace lies 50 to 180 m north and 50 to 150 m east of it.

The frame stays at the record's former pin (26.298, 73.01837), which the offsets below are measured from; the pin
itself now sits on the building.
"""
import math

# The outer wall (OpenStreetMap way 31725311, simplified to 3 m), in metres east and north of the pin, anticlockwise.
OUTER = [(-134, 0), (-116, -31), (-151, -66), (-165, -67), (-169, -81), (-185, -103), (-200, -109), (-211, -99),
         (-211, -91), (-226, -90), (-226, -128), (-234, -155), (-182, -182), (-173, -211), (-157, -213), (-151, -205),
         (-144, -209), (-88, -196), (-83, -200), (-80, -194), (-74, -193), (-40, -195), (-24, -178), (-10, -175),
         (25, -145), (35, -145), (61, -121), (78, -125), (101, -92), (100, -88), (114, -74), (107, -65), (115, -37),
         (125, -41), (134, 1), (132, 39), (141, 87), (165, 87), (168, 137), (144, 140), (150, 166), (133, 171),
         (125, 212), (76, 180), (72, 185), (64, 183), (65, 173), (41, 140), (30, 125), (-16, 117), (-48, 124),
         (-51, 131), (-55, 130), (-69, 138), (-74, 135), (-89, 145), (-107, 149), (-111, 157), (-119, 155),
         (-127, 137), (-138, 133), (-138, 122), (-151, 105), (-156, 106), (-168, 82), (-181, 81), (-181, 70),
         (-199, 69), (-207, 60), (-199, 39), (-186, 43), (-179, 39)]
# The east rampart above the old city (way 802697426, simplified to 1.5 m).
RAMPART = [(19, -140), (20, -132), (24, -127), (54, -120), (96, -73), (120, 11), (128, 7), (134, 130), (142, 130),
           (141, 87), (132, 39), (134, 1), (125, -41), (115, -37), (107, -65), (114, -74), (100, -88), (101, -92),
           (78, -125), (61, -121), (54, -130), (48, -131), (35, -145), (21, -144)]
# The inner wall along the west cliff of the ridge (way 802697431) and its turn north of the palace (way 802697434).
INNER = [(-136, -208), (-120, -160), (-18, -75), (-7, -35), (35, 25), (39, 75), (56, 105)]
NORTH = [(55, 130), (64, 139), (81, 152), (104, 159)]


def band(pts, width):
    """A wall of the given thickness along an open line of (east, north) points, on its left."""
    left, right = [], []
    for i, (x, y) in enumerate(pts):
        a = pts[max(i - 1, 0)]
        b = pts[min(i + 1, len(pts) - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = math.hypot(dx, dy) or 1
        nx, ny = -dy / n, dx / n
        left.append((x + nx * width, y + ny * width))
        right.append((x, y))
    return right + left[::-1]


def draw(h):
    s = h.site(0, 26.298, 73.01837)
    part = h.part

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    def box(e0, e1, n0, n1):
        return s.box(n0, n1, e0, e1)

    def round_tower(e, n, r):
        return s.circle(n, e, r, 16)

    outline = [ring(OUTER)]
    p = []
    # The outer wall, from the east rampart round the north gates, the west terrace and the south back to it.
    i0, i1 = OUTER.index((141, 87)), OUTER.index((61, -121))
    p.append(part(ring(band(OUTER[i0:] + OUTER[:i1 + 1], 5)), 0, 12.0))
    # The east rampart, the fort's tallest wall.
    p.append(part(ring(RAMPART), 0, 32.0))
    # The inner wall on the west cliff, and its return north of the palace.
    p.append(part(ring(band(INNER, -6)), 0, 22.0))
    p.append(part(ring(band(NORTH, -6)), 0, 22.0))
    # The great walled court south of the palace: its west, south and east walls and the buildings in its north-east corner.
    p.append(part(box(38, 46, -12, 46), 0, 26.0))
    p.append(part(box(38, 96, -14, -5), 0, 26.0))
    p.append(part(box(88, 96, -14, 34), 0, 26.0))
    p.append(part(box(66, 96, 34, 50), 0, 32.0))
    # The block east of the court, against the rampart, round its own small court.
    p.append(part(box(98, 124, 8, 16), 0, 36.0))
    p.append(part(box(98, 124, 44, 52), 0, 36.0))
    p.append(part(box(98, 105, 16, 44), 0, 36.0))
    p.append(part(box(117, 124, 16, 44), 0, 36.0))
    # The palaces: the lower west half, the taller east half over the rampart, and the north part round a deep court.
    p.append(part(box(52, 88, 50, 104), 0, 40.0))
    p.append(part(box(88, 124, 52, 100), 0, 44.0))
    p.append(part(box(72, 100, 100, 150), 0, 46.0))
    p.append(part(box(100, 124, 100, 108), 0, 42.0))
    p.append(part(box(100, 124, 126, 150), 0, 46.0))
    p.append(part(box(114, 124, 108, 126), 0, 42.0))
    # The hall at the north end, with its skylit roof, and its range on the west.
    p.append(part(box(100, 148, 150, 182), 0, 34.0))
    p.append(part(box(100, 112, 150, 172), 0, 38.0))
    # Round towers: one at the north gate, the big one outside the north-east corner, a small one on the east slope.
    p.append(part(round_tower(123, 212, 6), 0, 22.0))
    p.append(part(round_tower(156, 135, 8), 0, 28.0))
    p.append(part(round_tower(165, 77, 6), 0, 16.0))
    # Chokelao Mahal, the garden palace on the west terrace.
    p.append(part(box(-73, -49, 49, 73), 0, 16.0))
    # Its mark: the sheer rampart on the rock with the palace rising at its north end.
    mark = ['......#.#.#',
            '......#####',
            '.##########',
            '.#.#.######',
            '.##########',
            '.###.#.##.#',
            '.##########',
            '###########',
            '###########']
    # Seen from Jaswant Thada, north-east of the fort, looking south-west at the palace over the ramparts.
    return {'o': outline, 'p': p, 'v': 215, 'g': mark}
