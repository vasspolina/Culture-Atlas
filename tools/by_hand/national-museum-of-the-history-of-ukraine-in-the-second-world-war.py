"""National Museum of the History of Ukraine in the Second World War, Kyiv: the museum in the hill and the pedestal under the
Motherland Monument (statue Yevgeny Vuchetich, completed after his death in 1974 by Vasyl Borodai; plans 1978, built
1979 to 1981, opened 9 May 1981; the Soviet arms on the shield replaced by the tryzub in August 2023).

The museum is the monument's base: its halls lie in a round stepped hill on the Dnipro slope, and its fluted pedestal
carries the steel statue. Published: overall height 102 m to the sword's tip, statue 62 m (so the pedestal top at 40 m),
sword 16 m long, shield 13 by 8 m (Wikipedia). OpenStreetMap maps the complex in 3D (120 parts): the hill's terraces at
7.5 m and 13 m, the pedestal's ten fins to 26.5 m and its tapering upper drum to 40 m, and the statue. Its rings and
heights for the hill and pedestal are kept here, written as compass bearing and distance from the pedestal's axis
(50.426542 N, 30.563063 E); the hill's sloping sides, mapped as some fifty skillion slices, are stepped instead. The
statue is redrawn from photographs (aerial view from the north-east with the flag, Commons; view from the Lavra side):
a robe that narrows from about 11 m at its foot to 9 m at the shoulders, head at 76 to 81 m, the right arm raised to
the south-east with the sword from 86 to 102 m about 10 m from the axis, the left arm raised to the north-west with the
shield, 8 m wide, about 80 to 91 m (OpenStreetMap sets the hands 14 m out; the photographs show a narrower V).
The robe widths, arm positions and shield heights are estimates; the 40 m and 102 m are published.

The statue faces north-east, towards the Dnipro. Frame `s` has `along` north and `out` east (polar rings use it); frame
`f` has `along` running the way she faces (bearing 50) and `out` to her right, towards the sword.
"""
import math

C = (50.4265421, 30.5630628)   # the pedestal's axis

# (bearing from the axis, metres), from OpenStreetMap
OUTLINE = [(36.4, 75.0), (30.1, 56.5), (26.5, 54.9), (23.3, 55.1), (6.7, 69.9), (356.7, 64.7), (345.6, 66.5),
           (336.1, 66.0), (326.7, 66.5), (326.6, 62.0), (323.0, 61.7), (323.0, 64.0), (310.2, 64.1), (302.3, 64.4),
           (291.4, 64.1), (283.0, 63.9), (274.7, 63.6), (267.6, 63.4), (260.8, 63.5), (255.1, 63.2), (254.7, 65.9),
           (243.9, 64.8), (235.4, 62.9), (221.9, 60.4), (207.4, 58.2), (194.2, 56.7), (180.1, 55.7), (167.9, 55.7),
           (152.6, 56.0), (139.8, 55.8), (126.4, 57.8), (114.8, 59.8), (106.8, 61.0), (97.0, 63.2), (86.5, 69.4),
           (80.4, 80.0)]
# the entrance block on the north-east, beside the plaza
BLOCK = [(41.1, 73.4), (34.9, 49.5), (71.0, 49.1), (65.2, 73.1)]
# the walled terrace on the west
WEST = [(356.7, 64.7), (355.3, 58.1), (351.9, 53.0), (347.6, 49.0), (330.2, 48.0), (317.4, 47.5), (305.2, 47.5),
        (293.0, 47.3), (284.7, 47.3), (265.7, 46.7), (256.9, 47.0), (255.1, 63.2), (260.8, 63.5), (267.6, 63.4),
        (274.7, 63.6), (283.0, 63.9), (291.4, 64.1), (302.3, 64.4), (310.2, 64.1), (323.0, 64.0), (323.0, 61.7),
        (326.6, 62.0), (326.7, 66.5), (336.1, 66.0), (345.6, 66.5)]
# the ring terrace at 7.5 m round the hill's upper slope
TERRACE = [(256.9, 47.0), (265.7, 46.7), (284.7, 47.3), (293.0, 47.3), (305.2, 47.5), (317.4, 47.5), (330.2, 48.0),
           (347.6, 49.0), (351.9, 53.0), (355.3, 58.1), (356.7, 64.7), (6.7, 69.9), (23.3, 55.1), (26.5, 54.9),
           (30.1, 56.5), (36.4, 54.1), (34.9, 49.5), (30.7, 50.0), (27.5, 49.4), (21.0, 47.8), (6.5, 45.3),
           (355.4, 44.4), (344.0, 43.1), (328.0, 42.5), (315.0, 42.9), (300.2, 42.7), (290.1, 42.7), (277.8, 42.5),
           (267.3, 42.4), (257.3, 42.2), (245.8, 41.6), (232.0, 41.3), (218.8, 41.3), (205.0, 41.9), (193.1, 41.7),
           (180.7, 41.5), (166.4, 41.9), (153.9, 42.0), (140.6, 41.5), (126.6, 42.0), (114.9, 42.9), (101.7, 44.3),
           (89.5, 45.8), (75.6, 48.6), (71.0, 49.1), (69.4, 53.7), (75.0, 55.4), (79.1, 52.7), (95.4, 48.8),
           (106.1, 47.7), (115.4, 46.7), (125.9, 46.2), (139.2, 45.9), (152.8, 46.1), (167.5, 46.8), (180.8, 46.2),
           (195.3, 46.7), (206.5, 46.1), (221.9, 45.9), (235.2, 46.2), (246.9, 46.2)]
# the grass slope from the terrace down to the ground, south and east: its foot (outline) and its head (terrace edge)
FOOT = [(80.4, 80.0), (86.5, 69.4), (97.0, 63.2), (106.8, 61.0), (114.8, 59.8), (126.4, 57.8), (139.8, 55.8),
        (152.6, 56.0), (167.9, 55.7), (180.1, 55.7), (194.2, 56.7), (207.4, 58.2), (221.9, 60.4), (235.4, 62.9),
        (243.9, 64.8), (254.7, 65.9)]
HEAD = [(254.7, 46.6), (246.9, 46.2), (235.2, 46.2), (221.9, 45.9), (206.5, 46.1), (195.3, 46.7), (180.8, 46.2),
        (167.5, 46.8), (152.8, 46.1), (139.2, 45.9), (125.9, 46.2), (115.4, 46.7), (106.1, 47.7), (95.4, 48.8),
        (80.4, 52.0)]


def draw(h):
    s = h.site(0, *C)
    f = h.site(50, *C)
    part = h.part

    def polar(pts):
        return s.ring([(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a, r in pts])

    def around(r, n=36):
        return s.circle(0, 0, r, n)

    def slice_(a0, a1, r0, r1):
        return polar([(a0, r0), (a1, r0), (a1, r1), (a0, r1)])

    def oval(a, o, ra, ro, n=16):
        return f.ring([(a + ra * math.cos(2 * math.pi * i / n), o + ro * math.sin(2 * math.pi * i / n)) for i in range(n)])

    p = []
    # The hill: the entrance block, the west terrace and the ring terrace at 7.5 m.
    for ring in (BLOCK, WEST, TERRACE):
        p.append(part(polar(ring), 0, 7.5))
    # The grass slope on the south and east, in two steps from 7.5 m down to the ground.
    foot = dict(FOOT)
    mid = [(a, r + (foot.get(a, foot[min(foot, key=lambda b: abs(b - a))]) - r) * 0.5) for a, r in HEAD]
    p.append(part(polar(FOOT + HEAD), 0, 2.5))
    p.append(part(polar(list(reversed(mid)) + HEAD), 0, 5.0))
    # The upper hill: the round top at 13 m (r 33 m), and a step for its slope down to the terrace (r 42 m).
    p.append(part(around(37.5), 0, 10.2))
    p.append(part(around(33.0), 0, 13.0))
    # The pedestal: a core drum to 26.5 m and ten fins sloping from 26.5 m at r 15 m to 13 m at r 19 m.
    p.append(part(around(15.0), 0, 26.5))
    for i in range(10):
        a = 36 * i
        p.append([[slice_(a - 5.5, a + 5.5, 14.5, 19.0)], 0, 26.5, 13.5, 'skillion', a, 0])
    # Its upper drum, a cone from r 15.5 m at 26.5 m to r 8 m at 40 m, in twenty slices; the plinth to 42 m.
    for i in range(20):
        a0 = 18 * i
        p.append([[slice_(a0, a0 + 18, 8.0, 15.5)], 26.5, 40.0, 13.5, 'skillion', a0 + 9, 0])
    p.append(part(around(8.4, 24), 0, 40.0))
    p.append(part(around(5.8, 24), 40.0, 42.0))
    # The statue: robe, torso, neck and head.
    p.append(part(oval(0, 0, 4.6, 5.6), 42.0, 56.0))
    p.append(part(oval(0, 0, 4.0, 5.0), 56.0, 66.0))
    p.append(part(oval(0, 0, 3.4, 4.6), 66.0, 73.5))
    p.append(part(oval(0, 0, 1.6, 1.6, 12), 73.5, 76.5))
    p.append(part(oval(0.3, 0, 2.2, 2.0, 16), 76.0, 81.0, 2.5, 'dome'))
    # The right arm raised to the south-east, and the sword, 16 m, its tip at 102 m.
    for o0, z0 in ((3.5, 71.5), (5.3, 75.5), (7.0, 79.5), (8.6, 83.5)):
        p.append(part(f.box(-1.0, 1.0, o0, o0 + 3.0), z0, z0 + 5.0))
    p.append(part(f.box(-0.5, 0.5, 10.1, 11.1), 86.0, 102.0, 1.5, 'pyramidal'))
    # The left arm raised to the north-west, and the shield, 13 by 8 m, held up beside the head.
    for o0, z0 in ((-6.3, 72.0), (-7.8, 76.0)):
        p.append(part(f.box(-1.0, 1.0, o0, o0 + 3.0), z0, z0 + 5.0))
    p.append(part(f.ring([(-0.8, -5.5), (0.8, -5.5), (0.8, -13.0), (-0.8, -13.0)]), 80.0, 91.0))
    # Her mark: the figure with sword and shield raised, on the fluted pedestal.
    mark = ['#.......##.',
            '.#......##.',
            '..#.#..#...',
            '...###.....',
            '....#......',
            '....#......',
            '...###.....',
            '...###.....',
            '..#####....',
            '..#.#.#....',
            '.#######...']
    # Seen from the north-east, from the plaza below, looking at her face: v = 230.
    return {'o': [polar(OUTLINE)], 'p': p, 'v': 230, 'g': mark}
