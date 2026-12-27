"""Fort Jesus, Mombasa (Portuguese, 1593-1596): the whole fort, with the museum in the long red-roofed barracks inside it.

From Flickr photographs (the sea side, the round tower from the football pitch below, the wall by the gate, a landward
bastion in the moat, the court) and Esri World Imagery for everything inside. The outline is OpenStreetMap's; it fits the
imagery. Published: walls about 15 m, 18 m with what the Omanis added. Measured off the pitch photograph against a goal:
about 17 m from the pitch to the parapet, the outwork's wall about 7 m. The page has no slopes, so the coral ridge the
fort stands on is drawn as part of its walls: the parapet is set at one level, 15.5 m, the court at 9.5 m. In truth the
road at the gate lies much nearer the court than the pitch does. The court's level, the bastions' platforms and the roofs
inside are estimates. Points are (north, east) of the middle of the fort, in metres.
"""
import math

OUTLINE = [(-0.8, -72.1), (-12.4, -56.9), (-3.4, -58.3), (-1.0, -51.7), (-38.1, -36.6), (-40.3, -42.3), (-30.1, -47.3),
           (-31.0, -50.4), (-64.0, -49.2), (-62.7, -37.1), (-59.4, -37.1), (-46.1, -6.8), (-36.7, -9.3), (-21.1, 32.0),
           (-37.1, 39.3), (-40.9, 58.3), (0.1, 52.7), (12.2, 81.5), (35.0, 73.4), (39.2, 64.7), (37.8, 61.4), (30.5, 46.2),
           (35.8, 43.9), (33.8, 38.7), (64.3, 12.0), (42.1, -11.0), (39.7, -8.9), (40.6, -4.2), (38.3, -3.7), (31.8, -2.0),
           (18.4, -34.0), (30.5, -39.2), (11.5, -82.2), (3.9, -76.8)]
COURT, WALK, TOP, LOW = 9.5, 12.5, 15.5, 7.0


def draw(h):
    s = h.site(0, -4.06265, 39.67972)
    p = []

    def add(pts, z0, z1, roof=0, shape=''):
        p.append(h.part(s.ring(pts), z0, z1, roof, shape))

    def wall(a, b, thick, z1, z0=0):
        """A wall along the outline from a to b, its thickness inwards (the outline runs anticlockwise)."""
        dn, de = b[0] - a[0], b[1] - a[1]
        k = thick / math.hypot(dn, de)
        i = (de * k, -dn * k)
        add([a, b, (b[0] + i[0], b[1] + i[1]), (a[0] + i[0], a[1] + i[1])], z0, z1)

    v = OUTLINE
    # The seaward projection's block stands inside the outline; beyond it the outwork is a low wall round a lower yard.
    block = [(30.5, 46.2), (35.5, 56.0), (10.0, 64.0), (2.5, 52.4)]
    body = v[:17] + [block[2], block[1]] + v[21:]
    add(body, 0, COURT)
    add([block[2], v[17], v[18], v[19], v[20], block[1]], 0, 2.5)
    for a, b in ((block[2], v[17]), (v[17], v[18]), (v[18], v[19]), (v[19], v[20]), (v[20], block[1])):
        wall(a, b, 1.8, LOW)
    # The bastions' platforms and the walks behind the curtain walls.
    add([v[23], v[24], v[25], v[26], (44, 2), (28, 33)], COURT, WALK)
    add([v[14], v[15], v[16], (-4, 43), (-21, 33)], COURT, WALK)
    add(block, COURT, WALK)
    add([v[31], v[32], v[33], v[0], v[1], v[2], v[3], (14, -47)], COURT, 11)
    wall(v[3], v[4], 5.5, WALK, COURT)
    wall(v[29], v[30], 4.5, WALK, COURT)
    # The parapets, all round.
    for i in range(16):
        if i not in (9,):
            wall(v[i], v[i + 1], 1.6, TOP)
    wall(v[16], block[2], 1.6, TOP)
    wall(block[2], block[1], 1.6, 16.5)
    wall(block[1], v[21], 1.6, TOP)
    for i in list(range(22, 34)):
        if i not in (22, 26, 27):
            wall(v[i], v[(i + 1) % 34], 1.6, TOP)
    # The round tower between the projection and the long wall, and the sentry boxes on the corners.
    p.append(h.part(s.circle(33.4, 43.4, 4.6, 20), 0, 16.3))
    for n, e in ((34.4, 54.6), (-11.6, -56.4), (22.3, -21.9), (-39.6, 57)):
        p.append(h.part(s.circle(n, e, 1.4, 8), COURT, 17.2))
        p.append(h.part(s.circle(n, e, 1.5, 8), 17.2, 19, 1.7, 'cone'))
    # The gate in the re-entrant beside the northern bastion, and the houses over it.
    add([(38.3, -3.7), (43.5, 6), (37, 10), (31.8, -2)], 0, 15, 1.8, 'hipped')
    add([(35, 0.5), (38, 10), (32, 13), (29, 2)], COURT, 14, 1.6, 'gabled')
    add([(27, -10.5), (31, -1), (26.6, 1), (22.5, -8.5)], COURT, 13, 1.5, 'gabled')
    # The museum: the barracks along the south wall, a long gabled roof with buttresses to the court.
    add([(-36.2, -11.0), (-18.8, 32.0), (-8.6, 27.5), (-25.8, -14.0)], COURT, 16, 3, 'gabled')
    for i in range(7):
        t = i / 6
        n, e = -25.0 + 16.2 * t, -12.6 + 38.8 * t
        add([(n, e - .5), (n, e + .5), (n + 2, e - .4), (n + 2, e - 1.4)], COURT, 12)
    # The other roofs: two huts and a roofless house in the south-west bastion, a house in the west one, a shed to the east.
    add([(-54.0, -27.4), (-47.5, -30.4), (-41.0, -16.5), (-47.6, -13.6)], COURT, 14.5, 2.2, 'gabled')
    add([(-51, -49.5), (-51, -44.5), (-37, -45), (-37, -49.8)], COURT, 13.5, 1.8, 'gabled')
    for a in ([(-61.5, -47.6), (-61.5, -39.6), (-60.3, -39.6), (-60.3, -47.6)], [(-53.4, -47.6), (-53.4, -39.6), (-52.2, -39.6), (-52.2, -47.6)],
              [(-61.5, -40.6), (-61.5, -39.4), (-52.2, -39.4), (-52.2, -40.6)]):
        add(a, COURT, 14)
    add([(11.8, -78.8), (17.6, -65), (10, -61.8), (4.3, -75.5)], 11, 15)
    add([(15, 37.5), (15, 41.5), (2, 46.5), (1, 42)], COURT, 13.5, 1.6, 'gabled')
    # Rooms on the projection's platform.
    add([(31, 48.5), (31.5, 52), (15.5, 57.5), (14.5, 52)], WALK, 14.6)
    # The cistern in the court.
    add([(5, -37), (7.5, -30), (-1.5, -27), (-4, -34)], COURT, 10.7)
    # From the pitch: the sentry box, the projection, the round tower, the long wall over the outwork's arch.
    mark = ['.#.........',
            '###...#####',
            '#.#########',
            '###.###.###',
            '###########',
            '###########',
            '###########',
            '...########',
            '#..........',
            '##.########',
            '#..########']
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 190, 'g': mark}
