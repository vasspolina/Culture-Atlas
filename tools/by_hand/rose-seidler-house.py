"""Rose Seidler House, 71 Clissold Road, Wahroonga (Harry Seidler, 1948-50).

From four photographs on Wikimedia Commons ("Eastern side of Rose Seidler House August 2026.jpg", "Rose Seidler House
viewed from the east August 2026.jpg", "RoseSeidlerHouse.jpg", and Max Dupain's view for the 1951 Sulman Medal,
"RoseSeidlerHouseSulmanPrize.jpg"), the house's Wikipedia article (the ground floor raised on the north and east, a
stone-walled double garage under it, the ramp and sun deck on the north side) and OpenStreetMap's footprint (way
570787191), which outlines the upper floor, about 15 m by 12-13 m, and the ramp as a strip along its north side. The
aerial view under the trees shows the white ramp along that side. The upper floor is a flat-roofed timber box over a
sandstone base and thin steel posts; the sun deck is cut into it on the north, framed by the roof edge; the ramp runs
down from the deck eastward beside the north wall. Heights are estimated from the east photograph: the box about 3.8 m
deep, its underside about 2.4 m above the drive. The deck's exact extent, the chimney's place and the post positions
are estimates. `along` runs east (bearing 83) along the south wall; `out` runs south; the north wall is at out -5.6
(west part) and -4.2 (east part), the south wall at 7.8, the west wall at along -7.3, the east wall at 7.7.
"""


def draw(h):
    s = h.site(83, -33.709725, 151.141885)
    part = h.part
    p = []
    lo, hi = 2.4, 6.2                     # the box's underside and roof
    # The upper floor: bedroom wing to the west, playroom band behind the deck, living wing to the east.
    p.append(part(s.box(-7.3, -5.0, -5.6, 7.8), lo, hi))
    p.append(part(s.box(-5.0, 0.5, -1.3, 7.8), lo, hi))
    p.append(part(s.box(0.5, 7.7, -4.2, 7.8), lo, hi))
    # The sun deck: its floor, the railing on the north and the roof edge that frames it.
    p.append(part(s.box(-5.0, 0.5, -5.6, -1.3), lo, lo + 0.4))
    p.append(part(s.box(-5.0, 0.5, -5.6, -5.45), lo + 0.4, lo + 1.4))
    p.append(part(s.box(-5.0, 0.5, -5.6, -5.0), hi - 0.45, hi))
    # The fireplace chimney above the living room.
    p.append(part(s.box(0.6, 1.5, 1.6, 2.5), hi, hi + 0.8))
    # Beneath: the sandstone garage and retaining walls to the south-west, the entrance core in the middle of the
    # east side, the caretaker's flat at the west end of the recreation area; the north-east corner stands open.
    p.append(part(s.box(-7.3, 3.5, 2.2, 7.8), 0, lo))
    p.append(part(s.box(2.6, 6.6, -0.6, 2.2), 0, lo))
    p.append(part(s.box(-7.3, -3.0, -5.0, 2.2), 0, lo))
    for a, o in ((7.3, 7.4), (7.3, -1.2), (7.3, -3.9), (0.3, -5.3), (-4.8, -5.3)):
        p.append(part(s.box(a - 0.1, a + 0.1, o - 0.1, o + 0.1), 0, lo))
    # The ramp: a walled white trough from the deck down to the lawn, on thin posts, in ten steps and a landing.
    p.append(part(s.box(-2.8, -1.2, -7.1, -5.6), lo + 0.1, lo + 1.4))
    n, a0, a1, z0, z1 = 10, -1.2, 10.8, lo + 0.4, 0.2
    for i in range(n):
        za = z0 + (z1 - z0) * (i + 0.5) / n
        p.append(part(s.box(a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n, -7.1, -5.8), max(za - 0.3, 0), za + 1.0))
    p.append(part(s.box(4.0, 4.2, -6.6, -6.4), 0, 1.2))
    # The ground it covers, as OpenStreetMap outlines it: the upper floor and the ramp.
    o = [[151.1419781, -33.7097859], [151.1418171, -33.7098023], [151.1417996, -33.7096832], [151.1418477, -33.7096783],
         [151.1418458, -33.709665], [151.1419914, -33.7096502], [151.141993, -33.7096612], [151.1418645, -33.7096743],
         [151.1418666, -33.7096885], [151.1419623, -33.7096788], [151.1419781, -33.7097859]]
    # Its mark: the white box floating over its stone base and posts, the ramp running down to the right.
    mark = ['########...',
            '#......#...',
            '#......#...',
            '########...',
            '####.#.##..',
            '####.#..##.',
            '####.#...##']
    # Seen as in Dupain's photograph, from the north-east: the east front and the ramp along the north side.
    return {'o': [o], 'p': p, 'v': 235, 'g': mark}
