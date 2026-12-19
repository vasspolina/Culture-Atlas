"""Shakespeare's Globe, 21 New Globe Walk, Bankside (Theo Crosby of Pentagram, with Buro Happold and McCurdy & Co; opened
June 1997), a reconstruction of the open-air playhouse of 1599.

From the photographs on its Wikipedia article (the yard and stage, "Shakespeare's Globe Theatre - panoramio (1).jpg";
the interior panorama; the scale model in the foyer, "Shakespeare's Globe-London-2.jpg") and OpenStreetMap's detailed
mapping of the theatre (assets/buildings/shakespeare-s-globe.json before this file): a twenty-sided ring of three-tier
galleries under a thatched roof round an open yard; the stage on the south-west side, thrust to about the middle of the
yard under two great columns and a shingled lean-to, with the thatched gable of the "heavens" rising above the ring; two
stair turrets outside, to the north and the east-south-east.
Published: twenty sides, about 100 ft (30.5 m) across the points of the outer wall, the yard about 70 ft (21.3 m) across,
the stage about 5 ft (1.5 m) high. From OpenStreetMap: the place and turn of the polygon (its corners at bearings 3.8 +
18k degrees, the roof edge 16.1 m and 9.85 m from the middle), the stage front, the columns, the turrets (6.3 m wide,
out to 20.5 m). Estimated: the galleries' eaves at 10 m and the thatch ridge at 14 m (as OpenStreetMap maps them), the
heavens' ridge at 15 m, the lean-to at 7.4 to 8.2 m, the turrets' ridges at 13.9 m.
`along` runs from the middle of the yard away from the stage, toward the north-east (bearing 48.8); `out` runs square to
it, toward the south-east. The stage lies at along < 0; the polygon's faces are centred at multiples of 18 degrees from
`along`.
"""
import math


def draw(h):
    s = h.site(48.8, 51.508103, -0.09712)
    part = h.part
    p = []

    def turned(q, across=None, direction=None):
        if across is not None:
            q[6] = across
        if direction is not None:
            q[5] = direction
        return q

    # The galleries: a twenty-sided ring, three tiers to the eaves at 10 m, the yard open in the middle (two faces a part).
    for i in range(10):
        a0 = 9 + 36 * i
        p.append(part(s.arc(0, 0, 10.6, 15.25, a0, a0 + 36, n=2), 0, 10.0))
    # The thatch: one bay a face, from the yard's edge out over the outer wall, ridged round the ring.
    for j in range(20):
        a0 = 9 + 18 * j
        p.append(turned(part(s.arc(0, 0, 9.85, 16.1, a0, a0 + 18, n=1), 10.0, 14.0, 4.0, 'gabled'), across=1))
    # The stage, thrust from the south-west galleries to about the middle of the yard.
    p.append(part(s.box(-11.0, 0.5, -7.0, 7.0), 0, 1.5))
    # The two great columns that carry the heavens.
    for o in (-4.5, 4.5):
        p.append(part(s.circle(-2.2, o, 0.45, 12), 1.5, 7.4))
    # The shingled lean-to over the stage, falling toward the yard, and the thatched gable of the heavens above it.
    p.append(turned(part(s.box(-9.0, -1.4, -8.0, 8.0), 7.4, 8.2, 0.8, 'skillion'), direction=48.8))
    p.append(turned(part(s.box(-12.5, -4.0, -5.25, 5.25), 8.2, 15.0, 4.8, 'gabled'), across=1))
    # The two stair turrets outside, each with its hipped roof running into the ring.
    turrets = (54, 306)
    for t in turrets:
        r = h.site(48.8 + t, 51.508103, -0.09712)
        p.append(part(r.box(14.5, 20.5, -3.15, 3.15), 0, 10.0))
        p.append(part(r.box(13.5, 20.5, -3.15, 3.15), 10.0, 13.9, 3.9, 'hipped'))

    # The ground it covers: the outer roof edge with the turrets, less the open yard in front of the stage.
    def polar(rad, deg):
        return (rad * math.cos(math.radians(deg)), rad * math.sin(math.radians(deg)))

    def turn(pt, deg):
        a, o = pt
        c, d = math.cos(math.radians(deg)), math.sin(math.radians(deg))
        return (a * c - o * d, a * d + o * c)

    outer = []
    for j in range(20):
        th = 9 + 18 * j
        outer.append(polar(16.1, th))
        for t in turrets:
            if t == th + 9:
                outer += [turn(q, t) for q in ((15.9, -3.15), (20.5, -3.15), (20.5, 3.15), (15.9, 3.15))]
    yard = [polar(9.85, 9 + 18 * j) for j in range(7)]
    yard += [(-6.9, 7.0), (0.5, 7.0), (0.5, -7.0), (-6.9, -7.0)]
    yard += [polar(9.85, 243 + 18 * j) for j in range(7)]
    o = [s.ring(outer), s.ring(yard)]

    # Its mark: the thatched ring seen from above the river, the heavens' gable in the yard, a turret in front.
    mark = ['..#######..',
            '.###.#.###.',
            '##..###..##',
            '##.......##',
            '.#########.',
            '#....#....#',
            '#...###...#',
            '#...###...#',
            '##..###..##',
            '.#########.']
    # From Bankside by the river: the camera looks south-south-west over the north turret and the yard to the stage.
    return {'o': o, 'p': p, 'v': 200, 'g': mark}
