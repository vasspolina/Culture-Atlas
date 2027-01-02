"""The Stanton Center, Monterey: the Monterey History and Art Museum on Custom House Plaza.

The museum's own site says the association owns and runs the building (built 1991, design credited to Robert Stanton).
A hook of two-storey stucco wings under one dark hipped roof, with a square glazed lantern over the north wing, an open
corner of two storeys on the plaza, and a low lean-to with a porch along the west side.

Measured: plan edges, eaves (7 m), ridges (9.8 m), lantern (11.8 m), stair block (9.25 m) and lean-to (2.85 to 3.75 m)
from the open FEMA laser survey of 2018 (USGS 3DEP), above the paving at the plaza entrance. The survey puts the walls up
to a metre east of OpenStreetMap's outline; the survey is followed.
Estimated from photographs: how far the glass of the open corner and the upper west gallery stand back, the beam between
the storeys of the open corner, the posts.

`along` runs east-south-east (bearing 107.6) with the north front, `out` runs south-south-west, away from that front.
"""
import math

B = 107.6


def draw(h):
    s = h.site(B, 36.602377, -121.893233)
    P = []

    def box(a0, a1, o0, o1, lo, hi):
        P.append(h.part(s.box(a0, a1, o0, o1), lo, hi))

    def face(pts, at, ga, go, z0, base=None):
        """A roof plane: z0 at the point `at`, rising ga a metre along and go a metre out."""
        z = [z0 + ga * (a - at[0]) + go * (o - at[1]) for a, o in pts]
        lo, hi = round(min(z), 2), round(max(z), 2)
        q = h.part(s.ring(pts), round(lo - .25, 2) if base is None else base, hi, round(hi - lo, 2), 'skillion')
        q[5] = round((B + math.degrees(math.atan2(-go, -ga))) % 360, 1)
        P.append(q)

    EV = 6.85                                   # underside of the eaves
    # north wing, behind the open corner
    box(-12.0, -4.6, -13.6, -5.2, 0, EV)
    box(-4.6, 15.6, -17.2, -5.2, 0, EV)
    box(15.6, 18.5, -13.6, -7.8, 0, EV)
    # the open corner: pier, beams, glass standing back
    box(-15.3, -13.5, -17.2, -15.4, 0, EV)
    box(-13.5, -4.6, -15.3, -13.6, 0, 3.5)
    box(-13.5, -4.6, -17.2, -13.6, 3.5, 4.4)
    box(-13.5, -4.6, -17.2, -16.7, 6.3, EV)
    box(-14.4, -12.0, -15.4, -9.0, 0, EV)
    box(-15.3, -14.4, -15.4, -9.0, 6.3, EV)
    box(-15.3, -12.0, -9.0, -5.2, 0, EV)
    # west wing, its upper floor set back behind a gallery
    box(-16.6, -2.3, -5.2, 17.4, 0, EV)
    box(-16.6, -3.8, 17.4, 19.4, 0, EV)
    box(-16.6, -6.3, 19.4, 21.3, 0, EV)
    box(-18.0, -16.6, -5.2, 21.3, 0, 3.8)
    for o in (-5.0, -1.2, 2.6, 6.4, 10.2, 14.0, 17.6, 21.1):
        box(-18.0, -17.7, o - .15, o + .15, 3.8, EV)
    # south arm, south-east arm with its stair block
    box(-2.3, 3.4, 10.2, 17.4, 0, EV)
    box(4.9, 14.9, -5.2, 2.9, 0, EV)
    box(4.3, 8.3, -2.9, 1.2, 0, 9.25)
    # lean-to: closed north end, then a porch on posts
    box(-25.4, -18.0, -4.5, -1.0, 0, 2.7)
    box(-23.2, -18.0, -1.0, 10.6, 0, 2.7)
    for o in (1.3, 3.6, 5.9, 8.2, 10.5):
        box(-25.5, -25.2, o - .15, o + .15, 0, 2.7)
    face([(-25.8, -4.9), (-18.0, -4.9), (-18.0, 11), (-25.8, 11)], (-25.8, 0), .128, 0, 2.85)

    # the main roof
    W, R, S = -9.1, -10.9, 13.9                 # ridge of the west wing, of the north wing, of the south arm
    g = .31                                     # pitch of the west face
    zw = 6.9
    n0 = -17.8
    face([(-18.6, 22.1), (-18.6, -5.9), (-15.9, -5.9), (-15.9, -16.9), (W, R), (W, 14.0)], (-18.6, 0), g, 0, zw)
    face([(-15.9, n0), (16.6, n0), (9.2, R), (W, R), (-15.9, -16.9)], (0, n0), 0, .377, 7.2)
    face([(W, R), (9.2, R), (10.0, -9.1), (10.0, -4.4), (-1.7, -4.4)], (0, R), 0, -.377, 9.8)
    face([(W, R), (-1.7, -4.4), (-1.7, 18.0), (-3.1, 20.0), (W, 14.0)], (W, 0), -.36, 0, 9.8)
    face([(-18.6, 22.1), (W, 14.0), (-3.1, 20.0), (-5.9, 22.1)], (0, 22.1), 0, -.358, 6.9)
    face([(9.2, R), (16.6, n0), (16.6, -13.9), (19.2, -13.9), (19.2, -7.6), (16.6, -7.6), (16.6, -5.2), (10.0, -5.2)],
         (19.2, 0), -.235, 0, 7.45)
    # south arm
    face([(-6.5, S), (.3, S), (4.1, 9.6), (-2.5, 9.6)], (0, S), 0, .36, 8.8)
    face([(-6.5, S), (.3, S), (4.1, 18.0), (-3.0, 18.0)], (0, S), 0, -.38, 8.8)
    face([(.3, S), (4.1, 9.6), (4.1, 18.0)], (.3, 0), -.42, 0, 8.8)
    # south-east arm
    face([(4.2, -6.0), (9.5, -8.5), (9.5, -2.2), (4.2, 3.5)], (9.5, 0), .36, 0, 9.2)
    face([(9.5, -8.5), (15.6, -5.2), (15.6, 3.5), (9.5, -2.2)], (9.5, 0), -.34, 0, 9.2)
    face([(4.2, 3.5), (9.5, -2.2), (15.6, 3.5)], (0, 3.5), 0, -.34, 7.25)
    # the lantern
    box(-7.3, -4.6, -12.2, -9.6, 8.6, 11.1)
    P.append(h.part(s.box(-7.7, -4.2, -12.5, -9.3), 11.1, 11.8, .6, 'pyramidal'))

    o = [s.ring([(-25.8, -4.9), (-18.6, -4.9), (-18.6, -5.9), (-15.9, -5.9), (-15.9, n0), (16.6, n0), (16.6, -13.9),
                 (19.2, -13.9), (19.2, -7.6), (16.6, -7.6), (15.6, -5.2), (15.6, 3.5), (4.2, 3.5), (4.2, -4.4),
                 (-1.7, -4.4), (-1.7, 9.6), (4.1, 9.6), (4.1, 18), (-3, 18), (-3, 20), (-5.9, 22.1), (-18.6, 22.1),
                 (-18.6, 11), (-25.8, 11)])]
    return {'o': o, 'p': P, 'v': 160,
            'g': ['.....###...', '.....#.#...', '.#########.', '###########', '.#######.#.', '.#.#...#.#.',
                  '.#######.#.', '.#.#...#.#.', '.#.#...#.#.']}
