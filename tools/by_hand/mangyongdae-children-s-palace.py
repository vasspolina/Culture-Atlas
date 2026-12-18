"""Mangyongdae Children's Palace, Kwangbok Street, Pyongyang (built 1986 to 1989; refitted 2015).

OpenStreetMap maps the palace in 15 parts and its plan is right: two C-shaped wings that curve forward round the
forecourt, a central block between them, low pavilions at the far ends and the theatre behind. Positions are taken from
that mapping (assets/buildings/<id>.json as it stood before this file) and redrawn as arcs and boxes; the mapped heights
(wings 45 m, centre 55 m, drum 65 m) are lowered to fit the one published height, 60 m, which the South Korean Ministry
of Unification gives with 270 m long and 190 m wide. Added from photographs: the taller tower at the front tip of each
wing, the saucer on the central drum, and the low podium in front of the centre. The photographs were three front views
from the square and the stair terrace (Wikimedia Commons: "Mangyongdae Schoolchildren's Palace - 01.jpg", "Mangyondae
Schoolchildrens Palace in Pyongyang 01.jpg", "PingrangBuilding.JPG"). No view of the back was seen: the theatre and the
blocks behind stand as OpenStreetMap maps them, a little lowered. Every height but the 60 m is an estimate from those
views, measured against the central block's mapped width of 69 m.
`along` runs across the front from the left wing to the right (north-east); `out` runs back from the forecourt
(south-east); along = 0 is the axis through the sculpture and the drum. The wings' arcs are centred at along = -38.5 and
38.5, out = -11.
"""


def draw(h):
    s = h.site(58.6, 39.014218, 125.658459)
    part = h.part
    p = []
    wing, tower, centre = 43.0, 51.0, 50.0
    for side in (-1, 1):
        ca, co = side * 38.5, -11.0

        def arc(r_in, r_out, d0, d1, n=24):
            # angles are given for the left wing and mirrored for the right
            return s.arc(ca, co, r_in, r_out, d0, d1, n) if side < 0 else s.arc(ca, co, r_in, r_out, 180 - d1, 180 - d0, n)
        # The wing: a C that starts beside the central block and swings forward round its own court.
        p.append(part(arc(36, 52, 88, 233), 0, wing))
        # The tower at its front tip, a little thicker and taller than the wing.
        p.append(part(arc(33, 55, 213, 236, 6), 0, tower))
        # The low base inside the curve.
        p.append(part(arc(0.5, 36, 88, 208, 16), 0, 9.0))
        # The link to the central block.
        p.append(part(s.box(side * 33.5, side * 40, 28, 41), 0, 31.0))
        # Behind the wing's outer side: a low link, and the end pavilion with the mural on its front.
        p.append(part(s.box(side * 82, side * 97, -29, 12), 0, 11.0))
        p.append(part(s.box(side * 95, side * 140, -34, 33), 0, 18.0))
    # The podium in front of the central block, behind the stair terrace and the sculpture.
    p.append(part(s.box(-40, 40, -9, 16), 0, 13.0))
    # The central block, its front corners cut, and the drum with its saucer on the roof.
    p.append(part(s.ring([(-30, 15.5), (30, 15.5), (35, 20), (35, 47), (20, 47), (20, 57.5), (-20, 57.5), (-20, 47), (-34, 47), (-34, 20)]), 0, centre))
    p.append(part(s.circle(0, 35, 13), centre, 54.0))
    p.append(part(s.circle(0, 35, 16.5), 54.0, 58.0))
    p.append(part(s.circle(0, 35, 11), 58.0, 60.0))
    # Behind: the theatre and its stage tower, a bridge, and the block at the back.
    p.append(part(s.ring([(-43, 57), (41, 57), (41, 109), (35, 109), (35, 139), (31, 143), (-30, 143), (-34, 139), (-35, 111), (-43, 111)]), 0, 28.0))
    p.append(part(s.box(-19, 24, 94, 123), 28.0, 45.0))
    p.append(part(s.box(-1.5, 5, 143, 166), 5.0, 15.0))
    p.append(part(s.ring([(-25, 167), (25, 165), (30, 169), (31, 206), (27, 210), (-23, 212), (-28, 207), (-30, 172)]), 0, 29.0))
    # The ground the palace covers, as OpenStreetMap outlines it, in this frame.
    outline = [(-140, -33), (-140, -27), (-138, -27), (-138, 30), (-140, 30), (-140, 35), (-95, 35), (-95, 30), (-96, 30), (-96, 14),
               (-83, 14), (-79, 20), (-74, 25), (-69, 30), (-63, 34), (-56, 37), (-49, 40), (-42, 41), (-33, 41), (-33, 48),
               (-19, 48), (-19, 58), (-44, 58), (-43, 76), (-43, 90), (-42, 111), (-35, 111), (-34, 140), (-30, 144), (-1, 144),
               (-1, 166), (-25, 167), (-30, 172), (-28, 207), (-23, 212), (27, 210), (31, 206), (30, 169), (25, 165), (5, 166),
               (4, 143), (32, 143), (35, 139), (35, 109), (42, 109), (40, 56), (21, 57), (21, 47), (36, 46), (36, 40),
               (43, 40), (50, 38), (57, 36), (63, 32), (69, 28), (75, 23), (79, 17), (83, 11), (96, 11), (96, 27),
               (95, 27), (95, 32), (140, 32), (140, 27), (138, 27), (138, -31), (140, -31), (140, -36), (95, -36), (95, -31),
               (85, -31), (82, -39), (78, -45), (70, -55), (67, -52), (65, -55), (62, -54), (58, -50), (58, -49), (61, -46),
               (58, -43), (62, -40), (66, -34), (68, -31), (40, -22), (41, -19), (42, -17), (41, -14), (40, -12), (37, -10),
               (35, -10), (-33, -8), (-36, -9), (-38, -10), (-40, -12), (-41, -15), (-40, -17), (-39, -20), (-70, -28), (-68, -32),
               (-62, -41), (-65, -44), (-62, -47), (-62, -48), (-66, -52), (-68, -53), (-71, -49), (-74, -51), (-81, -42), (-85, -36),
               (-88, -27), (-95, -27), (-95, -33)]
    # Its mark: the front from the square, a tower at each end, the central block and its drum.
    mark = ['....###....',
            '#..#####..#',
            '##.#####.##',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the square on Kwangbok Street: the camera looks south-east into the arms.
    return {'o': [s.ring(outline)], 'p': p, 'v': 149, 'g': mark}
