"""Museum of Russian Impressionism, Leningradsky prospekt 15 bld. 11, Moscow (John McAslan + Partners, 2013-2016).

A round raw-materials store of the former Bolshevik factory, remodelled in concrete and wrapped in perforated anodised
aluminium: a drum of three gallery floors over a basement, crossed at the top by a long box (the fourth, office floor)
that runs out past the drum at both ends, at one end as a cantilever with a glazed end (the window at the top of the
grand stair), at the other down to the ground as a solid block. Sources: McAslan's project page and photographs
(the end of the cantilever over the entrance; the drum against the box from the far side), the Commons photograph
"20260324_Museum_of_Russian_Impressionism_building_(86900).jpg", and OpenStreetMap's outline (way 160527076), whose
circle (21.7 m across) and two square ends give the drum and where the box runs. Published: three gallery floors plus
an office floor. Estimated from the photographs: the drum 16 m high, the box from 9.5 m to 19.5 m, 6.9 m wide (as
the outline's ends), and that the north-west end is the cantilever and the south-east end reaches the ground.
`along` runs with the box from the cantilever (north-west) to the solid end (south-east); `out` runs square to it;
the frame stands at the drum's middle.
"""


def draw(h):
    ring = [(37.5700855, 55.7805095), (37.5701864, 55.7804612), (37.5702256, 55.7804718), (37.5702792, 55.7804759),
            (37.5703324, 55.7804705), (37.57038, 55.7804561), (37.5704174, 55.7804342), (37.5704409, 55.7804068),
            (37.5704482, 55.7803767), (37.5704386, 55.7803468), (37.5704343, 55.7803423), (37.5704896, 55.7803158),
            (37.570457, 55.7802942), (37.5704182, 55.7802685), (37.5703617, 55.7802957), (37.5703253, 55.7802858),
            (37.5702718, 55.7802817), (37.5702186, 55.7802871), (37.570171, 55.7803014), (37.5701336, 55.7803234),
            (37.5701101, 55.7803508), (37.5701028, 55.7803809), (37.5701124, 55.7804108), (37.5701152, 55.7804138),
            (37.5700139, 55.7804624)]
    s = h.site(130.4, 55.7803788, 37.5702755)
    part = h.part
    pts = [s.of(list(p)) for p in ring]
    # The box's ends, from the outline's square ends: its farthest corners along, and its width out.
    a0 = min(a for a, o in pts)
    a1 = max(a for a, o in pts)
    w = 3.45
    p = []
    # The drum, its top edge a little set in under the box.
    p.append(part(s.circle(0, 0, 10.85, 48), 0, 16.0))
    # The solid south-east end: the box carried down to the ground beside the drum.
    p.append(part(s.box(8.0, a1, -w, w), 0, 9.5))
    # The box across the top, from the cantilever's glazed end to the solid end.
    p.append(part(s.box(a0, a1, -w, w), 9.5, 19.5))
    o = [[round(x, 7), round(y, 7)] for x, y in ring]
    mark = ['...........',
            '#########..',
            '#########..',
            '#########..',
            '....######.',
            '...#######.',
            '...#######.',
            '...#######.',
            '...#######.',
            '...#######.',
            '...#######.']
    # Seen as in the photographs of the entrance side: the camera looks east, the cantilever to the left of the drum.
    return {'o': [o + [o[0]]], 'p': p, 'v': 95, 'g': mark}
