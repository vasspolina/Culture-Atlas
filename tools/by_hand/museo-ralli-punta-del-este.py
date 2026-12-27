"""Museo Ralli, Los Arrayanes, Beverly Hills, Punta del Este.

White walls and red tile in a park: a five-sided gallery block round a brick patio, its front stepped back at the
entrance under a deep canopy with the name, a stair and a cascade of round basins running down to the road; a passage
north to a second group, a tall tiled hall, a low flat-roofed gallery with cut corners, and arcades round the sculpture
lawn. Marita Casciani and Manuel Quinteiro (named in Spanish-language guides; the museum gives over 6,000 square metres).

Measured: the whole plan, on Uruguay's national orthophoto (IDEuy, 0.1 m a pixel). OpenStreetMap has no outline here.
Estimated: heights. Main block 8.4 m, from the door and steps in the entrance photographs, and agreeing with its shadow;
tile roof over the patio to 10 m; hall 8.6 m; low gallery 3.9 m; arcades 3.2 to 4.3 m. The ground falls to the road and
is drawn level.
Seen: the entrance front twice, the low gallery and hall from the road, both patios from inside, the orthophoto.
Left out: the wing round the swimming pool to the west and the five-sided house to the south; nothing seen says they are
the museum. The walls lean in a little; they are drawn upright.

`P` turns pixels of the orthophoto (10 a metre, the pin at 750, 750) into metres: along north, out east.
"""


def draw(h):
    s = h.site(0)
    p = []

    def P(q):
        return ((750 - q[1]) / 10, (q[0] - 750) / 10)

    def ring(pts):
        return s.ring([P(q) for q in pts])

    def add(pts, base, top, roof=0, shape='', fall=None):
        p.append([[ring(pts)], base, top, roof, shape, fall, 0])

    def mix(a, b, f):
        return (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)

    # The gallery block. Outside line, foot of the tile roof, and patio edge, from the entrance round by the west.
    out = [(695, 594), (588, 582), (380, 796), (441, 1018), (752, 1056)]
    mid = [(690, 655), (607, 648), (449, 818), (488, 960), (708, 990)]
    pat = [(682, 724), (636, 722), (532, 832), (546, 893), (715, 915)]
    for i in range(4):
        add([out[i], out[i + 1], mid[i + 1], mid[i]], 0, 7.8)                      # the terrace round it
        e = .06
        add([out[i], out[i + 1], mix(out[i + 1], mid[i + 1], e), mix(out[i], mid[i], e)], 7.8, 8.4)
        for k, (f0, f1, top) in enumerate(((0, .33, 10), (.33, .66, 9.4), (.66, 1, 8.8))):   # tiles falling to the patio
            add([mix(mid[i], pat[i], f0), mix(mid[i + 1], pat[i + 1], f0), mix(mid[i + 1], pat[i + 1], f1), mix(mid[i], pat[i], f1)], 0, top)
        inn = [mix(q, (640, 820), .13) for q in pat]
        add([pat[i], pat[i + 1], inn[i + 1], inn[i]], 2.7, 3.4)                    # the patio's arcade roof
    # The south-east corner and the range of seven vaults along the front, behind a straight parapet.
    add([(712, 930), (768, 938), (752, 1056), (708, 990)], 0, 7.8)
    add([(735, 728), (800, 728), (768, 938), (715, 930)], 0, 7.8)
    add([(792, 728), (800, 728), (752, 1056), (745, 1052)], 7.8, 8.4)
    for i in range(7):
        y0, y1 = 734 + 28 * i, 760 + 28 * i
        d = 2.9 * i
        add([(738 - d, y0), (788 - d * 1.4, y0), (788 - d * 1.4, y1), (738 - d, y1)], 7.8, 8.9, 1.1, 'round')
    # The entrance: the wall set back, the canopy with the name, the floor and the stair, the pylon at its north end.
    add([(695, 594), (755, 602), (745, 728), (682, 745)], 0, 7.8)
    add([(749, 602), (757, 602), (750, 728), (742, 728)], 7.8, 8.4)
    add([(755, 632), (788, 634), (783, 722), (750, 722)], 5.7, 7)
    add([(755, 602), (770, 604), (768, 626), (754, 624)], 0, 7.4)
    for i in range(4):
        add([(755, 610), (788 + 9 * i, 612), (782 + 9 * i, 700), (750, 722)], round(.35 * (3 - i), 2), round(.35 * (4 - i), 2))
    # The cascade of basins.
    for x, y, r, top in ((905, 665, 2.3, 1.5), (951, 671, 1.4, 1.2), (991, 677, 1.5, .9), (1038, 685, 1.8, .6)):
        a, o = P((x, y))
        p.append(h.part(s.circle(a, o, r, 16), 0, top))
    # The passage north, and the small light well beside it.
    add([(770, 412), (806, 440), (668, 586), (620, 575)], 0, 3.6)
    add([(562, 545), (603, 498), (637, 526), (598, 572)], 0, 3.9)
    # The tall hall, and the wing that closes the lawn on the south-east, falling to the lawn.
    add([(405, 240), (497, 183), (752, 402), (660, 505)], 0, 8.6, 2.2, 'gabled')
    add([(700, 338), (836, 246), (868, 288), (742, 410)], 0, 7, 2, 'skillion', 322)
    # The arcades on the other sides of the lawn, tiles falling inward.
    add([(495, 130), (575, 60), (590, 100), (525, 175)], 0, 4.3, 1.1, 'skillion', 138)
    add([(575, 60), (800, 105), (770, 138), (590, 100)], 0, 4.3, 1.1, 'skillion', 191)
    add([(800, 105), (836, 246), (793, 262), (770, 138)], 0, 4.3, 1.1, 'skillion', 256)
    # The low gallery with cut corners, its parapet and roof hatch, and the lower deck behind.
    low = [(800, 440), (945, 308), (1008, 365), (1003, 412), (915, 520), (868, 517)]
    add(low, 0, 3.4)
    for i in range(6):
        a, b = low[i], low[(i + 1) % 6]
        c = (905, 425)
        add([a, b, mix(b, c, .07), mix(a, c, .07)], 3.4, 3.9)
    add([(930, 408), (955, 384), (990, 408), (962, 438)], 3.4, 4.4)
    add([(790, 392), (868, 290), (925, 288), (945, 308), (815, 425)], 0, 2.8)
    outline = ring([(588, 582), (380, 796), (441, 1018), (752, 1056), (800, 728), (755, 720), (755, 602), (668, 586), (806, 440), (868, 517), (915, 520), (1003, 412), (1008, 365), (925, 288), (868, 288), (836, 246), (800, 105), (575, 60), (495, 130), (405, 240), (660, 505), (620, 575)])
    # The entrance: tall wall left, canopy over the door, steps, and the round basin with its two balls.
    mark = ['####.......',
            '####.......',
            '###########',
            '####.....##',
            '###########',
            '####.##..##',
            '####.##..##',
            '####.######',
            '....#######',
            '.#.......#.',
            '.#########.']
    return {'o': [outline], 'p': p, 'v': 262, 'g': mark}
