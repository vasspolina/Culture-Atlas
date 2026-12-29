"""Folk Art Center, Asheville: two long wings of sloping shingled roofs meeting at an angle, with stepped porch roofs on round columns at the entrance.

Measured: every roof plane and the plan come from the open laser survey of 2017 (NC_Phase5_Buncombe_2017), whose points are
already sorted into building, ground and trees, read in the two frames below. The south-west and west walls agree with OpenStreetMap to about
a metre; on the wooded north-east side the map's outline runs some 8 m too far and the survey is followed. Heights are above the
lawn on the south-west: both ridges 11 m, lower roofs 8.8 m, eaves 4 to 6.5 m. Photographs of the entrance show the same roofs in steps.
Estimated from photographs: the number and place of the porch columns and how far the wall behind them stands back. The equipment yard at the
south-east end is left out.

Two frames share the zero 35.5924, -82.4821, the record's pin of December 2026: `w` for the west wing, `along` running east by south
(98 degrees); `e` for the east wing, `along` running south-east (144 degrees). `out` runs to the right of each. The entrance faces north-east.
"""
import math


def draw(h):
    w, e = h.site(98, 35.5924, -82.4821), h.site(144, 35.5924, -82.4821)
    turn = {id(w): 98, id(e): 144}
    p = []
    box = lambda a0, a1, o0, o1: [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]

    def tilt(s, pts, base, low, high, da, do):
        """A roof plane, on walls down to `base`, falling from high to low towards (da, do)."""
        q = h.part(s.ring(pts), base, high, round(high - low, 2), 'skillion')
        q[5] = round((turn[id(s)] + math.degrees(math.atan2(do, da))) % 360)
        p.append(q)

    # west wing: the high roof, the lower one along its south side, the block at the west end
    tilt(w, [(-17.5, -45.3), (22.2, -45.3), (23, -58.3), (-17.5, -58.3)], 0, 5.6, 11, 0, -1)
    tilt(w, box(-17.5, -12.2, -63, -58.3), 0, 3.8, 5.6, 0, -1)
    tilt(w, box(-12.4, 22.2, -45.3, -36.7), 0, 6.1, 8.8, 0, 1)
    tilt(w, box(-25, -12.4, -45.5, -31.8), 0, 6.4, 10.9, 0, 1)
    tilt(w, box(-25, -17.5, -52.6, -45.5), 0, 6, 8.9, 0, -1)
    # where the wings meet
    tilt(w, [(22.2, -45.3), (31.5, -42.3), (33.6, -48), (35.4, -53), (33, -56), (30, -57.2), (23, -58.3)], 0, 5.6, 11, .16, -.36)
    tilt(e, [(-17.2, -47.2), (-9.8, -53.2), (-9.8, -38.8), (-12, -41)], 0, 7.2, 11, .6, .8)
    tilt(e, [(-19.3, -65), (-10.2, -69.5), (-8.6, -61), (-8.6, -53.6), (-10.8, -55), (-12, -60), (-13, -62.5), (-18.5, -62.3)], 0, 2, 7.5, -.17, -.32)
    # east wing
    tilt(e, [(-9.8, -53.2), (21.5, -53.2), (21.8, -41.5), (20, -38.5), (17.5, -31.6), (-2.2, -31.6), (-5.2, -38.8), (-9.8, -38.8)], 0, 4.1, 11, 0, 1)
    # entrance porches
    p.append(h.part(e.ring(box(-8.6, 2, -57, -53.2)), 0, 6))
    tilt(e, box(-8.6, -1, -60.2, -53.2), 5.9, 6.3, 8.8, 0, -1)
    tilt(e, box(-1, 13.7, -57, -53.2), 7, 7.4, 8.8, 0, -1)
    tilt(e, box(-8.4, 3, -64.4, -57), 2.4, 2.7, 5.5, 0, -1)
    for a, o, z in ((-7.8, -63.6, 2.4), (-2.7, -63.6, 2.4), (2.4, -63.6, 2.4), (4.5, -56.4, 7), (8.9, -56.4, 7), (13.2, -56.4, 7)):
        p.append(h.part(e.circle(a, o, .4, 10), 0, z))
    o = [w.at(*q) for q in ((-25, -52.6), (-17.5, -52.6), (-17.5, -63), (-12.2, -63), (-12.2, -58.3), (23, -58.3), (30, -57.2))]
    o += [e.at(*q) for q in ((-19.3, -65), (-10.2, -69.5), (-8.6, -64.4), (3, -64.4), (3, -57), (13.7, -57), (13.7, -53.2), (21.5, -53.2), (21.8, -41.5),
                             (20, -38.5), (17.5, -31.6), (-2.2, -31.6), (-5.2, -38.8), (-9.8, -38.8), (-12, -41))]
    o += [w.at(*q) for q in ((22.2, -36.7), (-12.4, -36.7), (-12.4, -31.8), (-25, -31.8))]
    return {'o': [o + [o[0]]], 'p': p, 'v': 212, 'g': [
        '#####......',
        '########...',
        '..#######..',
        '######..##.',
        '#########..',
        '..#######..',
        '.########..',
        '.#..#..#...',
        '.#..#..#...']}
