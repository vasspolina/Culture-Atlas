"""ArtScience Museum, 10 Bayfront Avenue, Marina Bay Sands, Singapore (Moshe Safdie, engineers Arup; opened 2011).

A round glazed base over a lily pond, and on it ten curved "fingers" (petals) radiating from a bowl-shaped roof with
an oculus in the middle. Sources: OpenStreetMap's outline and parts of the building (relation 14314416, which places
the hub and the ten fingers and gives their order of height but tops out at 26 m), the view from the Bayfront
promenade towards the CBD (Wikimedia Commons, "ArtScience Museum, Marina Bay Sands, Singapore.jpg"), the drone view
from straight above ("Art Science From Above (215599371).jpeg"), the Wikipedia article and the museum's fact sheet.
Published: ten fingers, the tallest 60 m above the ground. Estimated from the photograph (scaled on the width of the
building): the other finger heights (36 to 56 m, falling from the north-northeast finger round to the south), the
glazed base (13 m), and the curve of each finger (its underside rising outward, its top rising to the tip). The
fingers' directions and lengths are the lobes of OpenStreetMap's outline, measured from the hub; the hub is the
mapped circle 8 m west-southwest of the pin.
Frame: metres from the hub, `along` running north and `out` east (h.site(0) at the hub). Each finger is cut into
five stacked radial pieces.
"""
import math

HUB = (1.286092, 103.859172)
# (compass direction of the finger's axis, its length from the hub in m, its tip height in m)
FINGERS = [(22, 41, 60), (60, 43, 56), (97, 51, 50), (130, 54, 45), (163, 50, 41),
           (197, 33, 38), (232, 33, 36), (267, 31, 36), (304, 32, 37), (340, 34, 38)]
# OpenStreetMap's outline, in metres east and north of the hub.
OUTLINE = [(-1.8, -29.5), (-3.0, -30.8), (-3.8, -32.1), (-15.2, -28.7), (-15.2, -27.0), (-15.3, -25.3), (-15.4, -22.8),
           (-17.4, -23.7), (-19.3, -24.5), (-21.0, -25.2), (-28.6, -14.0), (-27.4, -12.4), (-26.2, -10.7), (-24.9, -9.0),
           (-27.0, -8.7), (-28.6, -8.4), (-30.3, -7.9), (-30.3, 4.7), (-28.9, 5.6), (-27.3, 6.5), (-25.7, 7.4),
           (-27.0, 9.1), (-28.4, 10.5), (-29.8, 12.2), (-22.0, 22.7), (-20.3, 22.2), (-18.8, 21.7), (-16.9, 21.5),
           (-16.9, 24.7), (-16.9, 27.0), (-16.9, 29.0), (-4.4, 32.7), (-4.8, 30.4), (-5.0, 27.8), (-5.6, 24.7),
           (-6.2, 21.9), (-7.0, 17.8), (-6.2, 19.7), (-3.7, 25.4), (-2.8, 26.9), (-1.8, 28.9), (-1.3, 30.0), (0.3, 31.9),
           (1.6, 32.2), (2.9, 32.0), (4.9, 29.7), (6.2, 31.9), (5.7, 36.1), (2.5, 40.9), (12.1, 39.0), (22.4, 34.2),
           (18.2, 28.2), (17.5, 26.0), (18.7, 26.9), (19.5, 26.9), (20.2, 26.5), (20.9, 25.4), (24.6, 26.0), (27.6, 25.5),
           (31.4, 22.8), (33.8, 24.1), (35.1, 22.6), (37.7, 19.6), (40.7, 14.4), (38.8, 12.1), (37.0, 11.0), (34.8, 9.6),
           (32.5, 8.2), (37.1, 6.9), (41.3, 4.8), (46.7, 0.4), (49.9, -0.1), (49.9, -3.7), (49.9, -7.5), (49.5, -12.4),
           (46.4, -12.3), (41.0, -12.3), (32.0, -12.2), (35.7, -16.6), (38.9, -20.9), (42.6, -27.1), (44.3, -29.6),
           (41.0, -34.6), (37.7, -39.2), (35.3, -38.1), (28.9, -34.1), (24.1, -31.1), (19.0, -27.9), (19.2, -32.8),
           (19.7, -43.0), (19.8, -45.5), (8.3, -49.6), (6.8, -46.8), (2.3, -37.8), (-0.1, -33.1)]


def draw(h):
    s = h.site(0, *HUB)
    part = h.part
    p = []
    # The glazed base under the hub, and the bowl's rim where the fingers meet.
    p.append(part(s.circle(0, 0, 12.0), 0, 13.0))
    p.append(part(s.circle(0, 0, 14.0), 13.0, 19.0))

    def piece(az, r0, r1, w0, w1, tip=False):
        """A slice of a finger between radii r0 and r1, w0 and w1 its half-widths there (metres)."""
        a = math.radians(az)
        ux, uy = math.sin(a), math.cos(a)      # along the finger, east/north
        vx, vy = math.cos(a), -math.sin(a)     # across it
        pts = [(r0, -w0), (r1, -w1)] + ([(r1 + 1.2, -w1 * 0.5), (r1 + 1.6, 0), (r1 + 1.2, w1 * 0.5)] if tip else []) + [(r1, w1), (r0, w0)]
        return s.ring([(r * uy + w * vy, r * ux + w * vx) for r, w in pts])

    # Each finger: five slices outward; the top rises to the tip, the underside sweeps up under the outer end.
    edges = [0.26, 0.48, 0.66, 0.8, 0.91, 1.0]
    tops = [0.42, 0.58, 0.75, 0.9, 1.0]
    for az, length, height in FINGERS:
        half = 6.5 + (length - 31) * 0.1
        unders = [13.0, 14.0, max(15.0, 0.22 * height), 0.33 * height, 0.5 * height]
        for i in range(5):
            r0, r1 = edges[i] * length, edges[i + 1] * length
            w0 = min(half, r0 * math.tan(math.radians(17)))
            w1 = min(half, r1 * math.tan(math.radians(17)))
            p.append(part(piece(az, r0, r1, w0, w1, tip=(i == 4)), round(unders[i], 1), round(tops[i] * height, 1)))
    o = [s.at(n, e) for e, n in OUTLINE]
    # Its mark: the lotus as seen across the promenade, petals opening above the glazed base.
    mark = ['....#.##...',
            '...##.###..',
            '.#.##.###.#',
            '.##.#.##.##',
            '..##.#.###.',
            '...######..',
            '....#..#...',
            '...######..']
    # Seen from the Bayfront promenade by the Helix Bridge, the camera looking west-southwest towards the CBD.
    return {'o': [o + [o[0]]], 'p': p, 'v': 245, 'g': mark}
