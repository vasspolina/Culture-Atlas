"""Hara Museum ARC, 2855-1 Kanai, Shibukawa, Gunma, in the Ikaho Green Bokujo (Arata Isozaki; opened 1988, with the
Kankai-an gallery, store and curators' office added in 2008 by Arata Isozaki & Associates with Kajima Design, per
Shinkenchiku 2008:09).

OpenStreetMap maps no building here, only a point named ハラミュージアムアーク (node 1420709010), 50 m north-east of
the pin. The plan is taken from the GSI aerial photograph (seamlessphoto, zoom 18, about 0.48 m a pixel): a cluster of
black timber pavilions on a lawn. The long Gallery A runs north-south on the east, about 12 m wide and 58 m long under
a barrel roof, with a lower flat-roofed strip along its east side. Two narrower barrel-roofed wings, about 9 m wide and
30 m long, splay out to the north-west and south-west. Between them a flat-roofed core carries three large pyramid
roofs (one with a glazed lantern at its peak), two small ones and a glazed roof light. The 2008 Kankai-an stands
apart at the north-east corner under its own pyramid roof. No photograph from the ground could be fetched (Wikimedia
Commons search was refusing requests), so the views drawn are from the air only.

No heights are published that I could find. All heights are estimates for one-storey timber galleries: the core's
flat roofs 6 m, the pyramid peaks 11 to 12 m, the side wings' vaults 7 m, Gallery A's vault 9 m, Kankai-an 8 m.
Plan dimensions are measured on the photograph and good to a metre or so.

Positions are given as pixels of a 4x enlargement of the photograph (`px(x, y)`, 0.12 m each) and turned into a frame
at the pin with bearing 90: `along` runs east, `out` runs south.
"""

PIN_X, PIN_Y = (281.1 - 170) * 4, (468.7 - 410) * 4   # the pin, in the enlargement's pixels
M = 0.12                                              # metres a pixel of the enlargement


def px(x, y):
    return ((x - PIN_X) * M, (y - PIN_Y) * M)


def draw(h):
    s = h.site(90)
    part = h.part
    R = lambda pts: s.ring([px(x, y) for x, y in pts])
    p = []
    # Gallery A: the long barrel vault on the east, and the flat strip along its east side.
    p.append(part(R([(498, 105), (598, 100), (646, 585), (546, 592)]), 0, 9.0, 3.5, 'round'))
    p.append(part(R([(598, 96), (652, 94), (692, 606), (646, 606)]), 0, 4.2))
    # The north-west and south-west wings, barrel vaults with a roof light along each.
    p.append(part(R([(82, 145), (148, 112), (268, 318), (205, 352)]), 0, 7.0, 2.6, 'round'))
    p.append(part(R([(218, 420), (280, 445), (208, 668), (144, 642)]), 0, 7.0, 2.6, 'round'))
    # The flat-roofed core between them, and the joint where the two wings meet it.
    p.append(part(R([(300, 150), (498, 128), (520, 550), (340, 562), (300, 520)]), 0, 6.0))
    p.append(part(R([(205, 330), (300, 300), (330, 450), (270, 480), (215, 420)]), 0, 6.0))
    # The three big pyramid roofs on the core (the middle one with its lantern), and two small ones.
    p.append(part(R([(312, 152), (458, 145), (462, 262), (318, 268)]), 0, 12.0, 6.0, 'pyramidal'))
    p.append(part(R([(300, 300), (440, 298), (442, 420), (304, 424)]), 0, 11.5, 5.5, 'pyramidal'))
    p.append(part(R([(392, 448), (500, 445), (502, 556), (396, 560)]), 0, 11.0, 5.0, 'pyramidal'))
    p.append(part(R([(268, 445), (330, 442), (332, 510), (270, 512)]), 0, 9.0, 3.0, 'pyramidal'))
    p.append(part(R([(258, 240), (318, 238), (320, 300), (260, 302)]), 0, 9.0, 3.0, 'pyramidal'))
    # The glazed roof light between the core and Gallery A.
    p.append(part(R([(450, 290), (515, 288), (520, 410), (455, 412)]), 0, 6.6))
    # Kankai-an (2008), apart at the north-east, under its own pyramid roof.
    p.append(part(R([(648, 70), (742, 48), (770, 132), (690, 178), (650, 150)]), 0, 8.0, 4.0, 'pyramidal'))
    main = R([(82, 145), (148, 112), (230, 260), (300, 150), (498, 105), (598, 96), (652, 94), (692, 606),
              (546, 592), (520, 550), (340, 562), (300, 520), (270, 512), (208, 668), (144, 642), (218, 420),
              (215, 420), (205, 352)])
    kankai = R([(648, 70), (742, 48), (770, 132), (690, 178), (650, 150)])
    # Its mark: the plan from the air, the long vault on the right, two wings splayed left, pyramids between.
    mark = ['#..........',
            '##...#.###.',
            '.##.###.#..',
            '..#####.#..',
            '...###..#..',
            '..#####.#..',
            '.##.###.#..',
            '##...#..#..',
            '#.......#..']
    # Approached from the car park and path on the south: the camera looks north at the wings' ends and Gallery A.
    return {'o': [main, kankai], 'p': p, 'v': 10, 'g': mark}
