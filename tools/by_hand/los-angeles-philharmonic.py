"""Walt Disney Concert Hall, home of the Los Angeles Philharmonic, 111 South Grand Avenue (Frank Gehry, designed from
1988, built 1999 to 2003 over a garage finished in 1996).

The hall fills the block between Grand Avenue, 1st Street, Hope Street and 2nd Street. OpenStreetMap outlines the whole
block well (garden and podium included) but stands all of it at one height, 36.7 m, so the outline is kept and the
massing is drawn here. Sources: two aerial photographs by Carol M. Highsmith from the south-east (Library of Congress,
on Wikimedia Commons, LCCN2013633215 and LCCN2013633216), the USGS orthophoto on Commons ("WD_Concert_Hall_USGS.jpg"),
current Esri satellite imagery laid over the mapped outline, and street views from Grand Avenue (Commons:
"Walt_Disney_Concert_Hall,_LA,_CA,_jjron_22.03.2012.jpg", "LAtrip.jpg", "WaltDisneyConcertHall.jpeg", and the view from
City Hall). Published: the auditorium inside, about 195 by 119 ft (59 by 36 m) and 51 ft (15.5 m) from stage to
ceiling (LA Phil fact sheet); the tallest point, 36.7 m (the height tagged in OpenStreetMap). Estimated
from the photographs and imagery: the auditorium box, about 68 by 43 m outside and turned some 35 degrees off the street
grid, its roof at about 34 m; the stainless-steel sails that wrap it on the Grand Avenue side (30, 36.7 and 34 m,
flaring outwards as they rise), the sails either side of the main entrance at 1st and Grand (22 to 33 m), the long low
sails over the cafe on Grand Avenue (12 to 22 m), the limestone office wing on 2nd Street (17 m), the block on the
garden side (20 m), and the garden podium (6 m). `along` runs north-east up Grand Avenue towards 1st Street; `out`
runs south-east, towards Grand Avenue (the main front). Metres from the pin, which sits on the auditorium.
"""
import math


def draw(h):
    s = h.site(38)                       # along = north-east along Grand Avenue, out = south-east towards it
    part = h.part
    p = []
    block = [list(c) for c in BLOCK]

    # The podium the garden stands on: the whole mapped block, low.
    p.append(part(block, 0, 6))

    # The auditorium box, turned off the grid: corners read from the imagery.
    A, B, C, D = (-18, -31), (38, 8), (12, 42), (-44, 3)
    p.append(part(s.ring([A, B, C, D]), 0, 34.0, 3.0, 'hipped'))

    def sail(P, Q, t0, t1, off, bulge, thick, top, tip, lean=3.0):
        """A steel sail against the auditorium's face P-Q, from t0 to t1 of its length: a curved slab bulging out by
        `bulge`, leaning out by `lean` in its upper part, rising to a point at its `tip` end (0 or 1)."""
        fa, fo = Q[0] - P[0], Q[1] - P[1]
        n = math.hypot(fa, fo)
        ua, uo = fa / n, fo / n
        na, no = uo, -ua                 # square to the face, outwards
        x0 = (P[0] + ua * n * t0 + na * off, P[1] + uo * n * t0 + no * off)
        x1 = (P[0] + ua * n * t1 + na * off, P[1] + uo * n * t1 + no * off)
        c = n * (t1 - t0)
        R = (c * c / 4 + bulge * bulge) / (2 * bulge)
        m = ((x0[0] + x1[0]) / 2 - na * (R - bulge), (x0[1] + x1[1]) / 2 - no * (R - bulge))
        d0 = math.degrees(math.atan2(x0[1] - m[1], x0[0] - m[0]))
        d1 = math.degrees(math.atan2(x1[1] - m[1], x1[0] - m[0]))
        if d1 < d0:
            d0, d1 = d1, d0
        if d1 - d0 > 180:
            d0, d1 = d1, d0 + 360
        lo, hi = top * 0.5, top - 7
        p.append(part(s.arc(m[0], m[1], R - thick, R, d0, d1, 12), 0, lo))
        p.append(part(s.arc(m[0], m[1], R - thick, R + lean, d0, d1, 12), lo, hi))
        # the point: the end third, nearer the end where the sail rises (which end of the arc is which)
        e0 = math.degrees(math.atan2(x0[1] - m[1], x0[0] - m[0]))
        first = abs(((e0 - d0) + 180) % 360 - 180) < 1e-6
        near0 = (tip == 0) == first
        k = (d1 - d0) * 0.42
        a0, a1 = (d0, d0 + k) if near0 else (d1 - k, d1)
        p.append(part(s.arc(m[0], m[1], R - thick, R + lean * 1.3, a0, a1, 6), hi, top))

    # The auditorium's faces run clockwise: A-B faces the garden (NNW), B-C the entrance plaza (ESE),
    # C-D Grand Avenue (SSE), D-A 2nd Street (WSW).
    # The three tall sails on the Grand Avenue side, the tallest in the middle.
    sail(C, D, -0.08, 0.34, 2, 4, 4.5, 34.0, 0, 4)
    sail(C, D, 0.30, 0.72, 4, 5, 5, 36.7, 0, 5)
    sail(C, D, 0.68, 1.06, 2, 4, 4.5, 30.0, 1, 4)
    # The sails over the lobby, facing the entrance plaza at 1st and Grand, and the one on the 2nd Street end.
    sail(B, C, 0.45, 1.02, 3, 4, 5, 33.0, 1, 4)
    sail(B, C, -0.05, 0.48, 5, 4, 5, 31.0, 0, 4)
    sail(D, A, -0.02, 0.6, 2, 4, 4.5, 29.0, 0, 4)

    # The big shell on the 1st Street side of the plaza, and the smaller one on its Grand Avenue side.
    shell = [(55, -5), (63, -7), (69, -2), (71, 8), (71, 20), (68, 28), (62, 26), (57, 18), (54, 8)]
    p.append(part(s.ring(shell), 0, 15))
    p.append(part(s.ring([(a + (0.8 if a < 63 else -0.5), o) for a, o in shell]), 15, 25))
    p.append(part(s.ring([(36, 30), (44, 31), (51, 37), (52, 44), (44, 46), (36, 44)]), 0, 22))

    # The long sails over the cafe along Grand Avenue: a front strip, a taller one behind it, and the low one by 2nd Street.
    p.append(part(s.ring([(-22, 40), (-5, 44), (12, 46), (32, 45), (33, 38), (12, 39), (-5, 37), (-22, 33)]), 0, 16))
    p.append(part(s.ring([(-24, 30), (-6, 34), (10, 36), (10, 30), (-6, 28), (-24, 24)]), 0, 22))
    p.append(part(s.ring([(-50, 38), (-38, 43), (-24, 45), (-23, 38), (-36, 35), (-48, 31)]), 0, 12))
    # A small rounded shell behind it, above the stairs to the garden.
    p.append(part(s.circle(-37, 23, 8, 18), 0, 14, 4, 'round'))

    # The limestone wing along 2nd Street (offices and the REDCAT theatre), and the stone block by the garden stairs.
    p.append(part(s.box(-70, -55, -44, 30), 0, 17))
    p.append(part(s.box(-55, -48, 27, 40), 0, 11))

    # The garden side: the block with a rounded end, the low steel tangle at the north corner, and the
    # Children's Amphitheatre's curved roof in the garden.
    p.append(part(s.ring([(30, -14), (30, -40), (14, -42)] + [(10 - 6 * c, -36 + 13 * k) for c, k in ((0.0, 0.0), (0.5, 0.25), (0.8, 0.6), (0.9, 1.0))] + [(10, -14)]), 0, 20))
    p.append(part(s.ring([(44, -36), (56, -36), (60, -26), (58, -16), (48, -14), (43, -24)]), 0, 13))
    p.append(part(s.circle(-38, -18, 8, 18), 0, 11, 4, 'dome'))

    # Its mark: the steel petals over the low front, as from Grand Avenue.
    mark = ['......#....',
            '.....##..#.',
            '.#..###.##.',
            '.##.###.##.',
            '.##########',
            '###########',
            '###########']
    # Seen from across Grand Avenue near 2nd Street, the camera looks north-west at the main front.
    return {'o': [block], 'p': p, 'v': 315, 'g': mark}


# The block as OpenStreetMap outlines it (way 425993488, the outer ring of the hall's multipolygon), [lon, lat].
BLOCK = [
    (-118.250769, 34.055186), (-118.249899, 34.056106), (-118.249853, 34.056074), (-118.249963, 34.055962),
    (-118.24991, 34.055931), (-118.249896, 34.055944), (-118.249842, 34.055917), (-118.249832, 34.055929),
    (-118.249828, 34.055927), (-118.249822, 34.055933), (-118.249818, 34.055931), (-118.24976, 34.055961),
    (-118.249751, 34.055981), (-118.249741, 34.05599), (-118.249704, 34.055974), (-118.249666, 34.055964),
    (-118.249674, 34.05594), (-118.249618, 34.055937), (-118.249622, 34.05589), (-118.249628, 34.05588),
    (-118.249627, 34.055855), (-118.249638, 34.055824), (-118.249662, 34.055799), (-118.24969, 34.055783),
    (-118.249733, 34.055771), (-118.249724, 34.055742), (-118.249683, 34.055739), (-118.249651, 34.055756),
    (-118.249612, 34.055785), (-118.249587, 34.055819), (-118.249579, 34.055858), (-118.249502, 34.055948),
    (-118.249371, 34.055849), (-118.249348, 34.055874), (-118.249197, 34.055777), (-118.249203, 34.055771),
    (-118.249195, 34.055765), (-118.249177, 34.05576), (-118.249158, 34.055764), (-118.249172, 34.055736),
    (-118.249199, 34.055722), (-118.249299, 34.055729), (-118.24934, 34.055718), (-118.249404, 34.05567),
    (-118.249432, 34.055697), (-118.249485, 34.055674), (-118.249492, 34.055609), (-118.249486, 34.055554),
    (-118.249389, 34.055541), (-118.249283, 34.055541), (-118.249227, 34.055575), (-118.249208, 34.055581),
    (-118.24917, 34.055573), (-118.249204, 34.055557), (-118.249246, 34.055527), (-118.249316, 34.055436),
    (-118.249255, 34.055422), (-118.249379, 34.055253), (-118.249478, 34.055162), (-118.249534, 34.055127),
    (-118.249554, 34.055088), (-118.249577, 34.055067), (-118.249599, 34.055061), (-118.24963, 34.055061),
    (-118.249672, 34.054993), (-118.249701, 34.054966), (-118.249807, 34.054878), (-118.249857, 34.054822),
    (-118.249957, 34.054885), (-118.249982, 34.054859), (-118.250128, 34.054955), (-118.250165, 34.054917),
    (-118.250017, 34.054822), (-118.250093, 34.054748), (-118.250769, 34.055186)]
