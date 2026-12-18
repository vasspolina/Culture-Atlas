"""Hubei Provincial Museum, Wuhan (Comprehensive Exhibition Hall and the two flanking halls, Chu-revival, 1999 to
2007; third-phase South Building by CITIC Design, 2015 to 2021).

The museum stands on the west shore of East Lake as a group laid on one axis that runs from the north square
south-south-east to the lake: the old main hall in the middle on a high podium, under a stepped blue-tiled hip roof in
three tiers; two pairs of square halls with double-eaved pyramidal roofs flanking the square in front of it, the
"品" plan; and behind it, joined by a bridge, the 2021 South Building, white stone blocks in the shape of inverted
trapezoids either side of a taller glass hall. OpenStreetMap maps every one of these as a footprint without heights
(North Building, South Building, the west hall with its two parts, the two east parts, the link corridors and the
bridge), and those footprints agree with the CITIC master plan and the aerial photographs, so they are kept here,
redrawn to the metre in the frame below.

Sources: the master plan, transverse and long sections, elevations and photographs of the third phase on gooood.cn
(CITIC Design; photographs by He Lian), the CITIC roof description (the new roof the inverse of the old one's
trapezoid) and Wikimedia Commons photographs: the north front from the square (湖北省博物馆之主馆建筑.jpg), the axis
from the north gate with the west hall on the right (Hubei Provincial Museum.JPG), and the square seen from the main
hall's podium (湖北省博物馆鸟瞰图.jpg). Published: the plan sizes taken from the footprints; the South Building's
68,099 m2. No height of any building is published. Estimates: the South Building's heights are scaled off its
sections (glass hall 27.5 m, stone blocks 20 m above the south square, which lies about 7 m below the ground north of
it); the old main hall's tiers are scaled off the north-front photograph (podium 7 m, colonnade eave 15.5 m, the top
hip from 26.5 m to its ridge at 37.5 m, about 27 m of flat ridge, which the long section confirms); the flanking
halls' roofs off the view from the north gate (the large ones about 23 m, the small ones about 17.5 m). The old
buildings stand at the level of the north square, the South Building at the level of the south square, so on this
flat model the old ridge stands about 4 m lower against the new hall than it does in the sections.

`along` runs with the main hall's long front, from south-west to north-east (bearing 61.8); `out` runs from the north
front back towards the lake, so the north square and the flanking halls lie at negative `out` and the South Building
at out 55 to 122. The axis of the group lies at along = 11.
"""


def draw(h):
    s = h.site(61.8, 30.563674, 114.359839)
    part = h.part
    AX = 11.0
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The footprints as OpenStreetMap maps them, in the frame.
    north = s.ring([(-62, -11), (-37, -11), (-37, -27), (58, -27), (58, -10), (83, -10), (83, 40), (-62, 40)])
    south = s.ring([(-62, 55), (84, 56), (83, 122), (-62, 121)])
    bridge = s.ring([(-3, 40), (25, 40), (25, 55), (-3, 55)])
    west = s.ring([(-74, -125), (-74, -77), (-66, -77), (-66, -70), (-68, -70), (-68, -35), (-32, -35), (-32, -69),
                   (-35, -69), (-35, -77), (-27, -77), (-27, -93), (-20, -93), (-20, -109), (-27, -109), (-27, -124)])
    east_big = s.ring([(50, -124), (50, -109), (47, -109), (47, -94), (50, -94), (50, -78), (97, -78), (97, -124)])
    east_small = s.ring([(56, -70), (56, -36), (91, -35), (91, -70)])
    link_w = s.ring([(-45, -35), (-45, -30), (-42, -30), (-42, -11), (-50, -11), (-50, -21), (-54, -21), (-54, -22),
                     (-76, -22), (-76, -29), (-73, -29), (-73, -75), (-66, -75), (-66, -71), (-69, -71), (-69, -29),
                     (-54, -28), (-54, -35)])
    link_e = s.ring([(70, -36), (70, -31), (65, -31), (65, -10), (73, -10), (73, -21), (77, -21), (77, -36)])

    # The old main hall. Its podium covers the whole mapped footprint, the front stairs included.
    p.append([[north], 0, 7.0, 0, '', None, 0])
    # The colonnade storey under the lowest roof: the full width, and the centre brought forward.
    box(-60, 81, -9, 38, 7.0, 19.0, 3.5, 'hipped')
    box(AX - 45, AX + 45, -24, 38, 7.0, 19.0, 3.5, 'hipped')
    # The second tier: the two end wings under their own hips, and the centre's middle roof.
    box(-60, -30, -6, 36, 19.0, 27.0, 5.0, 'hipped')
    box(52, 81, -6, 36, 19.0, 27.0, 5.0, 'hipped')
    box(AX - 43, AX + 43, -20, 36, 19.0, 26.5, 3.0, 'hipped')
    # The great top hip, about 70 m by 44 m at the eave, with a flat ridge some 27 m long and its end blocks.
    box(AX - 35, AX + 35, -14, 30, 26.5, 37.5, 10.0, 'hipped')
    box(AX - 14, AX + 14, 7, 9, 37.5, 38.5)
    for a in (AX - 14, AX + 12):
        box(a, a + 2, 6, 10, 37.5, 39.5)

    # The flanking halls, mirrored about the axis: a large square hall (47 m) and a small one (35 m) on each side,
    # each with a skirt roof and a pyramidal upper roof.
    def hall(a0, a1, o0, o1, wall, skirt, top, inset):
        box(a0 + 1, a1 - 1, o0 + 1, o1 - 1, 0, wall)
        box(a0, a1, o0, o1, wall, wall + skirt, skirt, 'hipped')
        box(a0 + inset, a1 - inset, o0 + inset, o1 - inset, wall + skirt, top, top - wall - skirt - 1.5, 'pyramidal')
    hall(-74, -27, -125, -77, 10.0, 3.0, 23.0, 7.0)
    hall(50, 97, -124, -78, 10.0, 3.0, 23.0, 7.0)
    hall(-68, -32, -70, -35, 8.0, 2.5, 17.5, 6.0)
    hall(56, 91, -70, -36, 8.0, 2.5, 17.5, 6.0)
    # The large halls' entrance porches, facing each other across the square.
    box(-27, -20, -109, -93, 0, 8.0)
    box(47, 50, -109, -94, 0, 8.0)
    # The low corridors that join the flanking halls to the main hall.
    p.append([[link_w], 0, 6.0, 0, '', None, 0])
    p.append([[link_e], 0, 6.0, 0, '', None, 0])

    # The bridge to the South Building.
    p.append([[bridge], 0, 12.0, 0, '', None, 0])
    # The South Building (2021): a glass hall on the axis, 27.5 m, its top storey leaning out ...
    box(AX - 32, AX + 32, 58, 119, 0, 20.0)
    box(AX - 34, AX + 34, 57, 120, 20.0, 27.5)
    # ... and either side a white stone block, two inverted trapezoids stacked over a recessed glass ground floor,
    # each widening upwards and outwards to 20 m.
    for a_in, a_out in ((-22, -62), (44, 84)):
        k = 1 if a_out > a_in else -1
        def side(inset, base, top):
            a = sorted((a_in, a_out - k * inset))
            box(a[0], a[1], 55 + inset, 122 - inset, base, top)
        side(3.5, 0, 6.5)
        side(2.0, 6.5, 10.0)
        side(0.3, 10.0, 13.0)
        side(3.0, 13.0, 16.5)
        side(0.3, 16.5, 20.0)

    return {
        'o': [north, south, bridge, west, east_big, east_small, link_w, link_e],
        'p': p,
        # From the north square, looking south-south-east up the axis to the main hall's front.
        'v': 152,
        'g': [
            '....###....',
            '..#######..',
            '.#########.',
            '..#.#.#.#..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '.#.#.#.#.#.',
            '###########',
            '####...####',
        ],
    }
