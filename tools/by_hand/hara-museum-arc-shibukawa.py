"""Hara Museum ARC, 2855-1 Kanai, Shibukawa, Gunma, in the Ikaho Green Bokujo (Arata Isozaki; opened 1988, with the
Kankai-an gallery, store and curators' office added in 2008 by Arata Isozaki & Associates with Kajima Design, per
Shinkenchiku 2008:09).

Black weatherboarded pavilions on a lawn. Gallery A is the large pyramid roof with a glazed peak in the middle; the
two long wings splayed west from the entrance, like stables, are Galleries B and C (which is which was not checked),
under low vaults with a raised roof light along each. Two more large pyramid roofs stand north (all slate) and south
(glazed peak) of Gallery A, two small ones behind the wings (the southern one is the shop), and a small pointed roof
over the west entrance. East of Gallery A is a court open to the sky with a shallow pool, then the long vaulted block
with a lower flat-roofed veranda along its east side. Kankai-an stands at the north-east corner: a square pavilion
turned on its corner, carried out over a smaller concrete foot, under a pyramid roof with a glazed peak.

Plan: the GSI aerial photograph (seamlessphoto, zoom 18, about 0.48 m a pixel), good to a metre or so. OpenStreetMap
maps no building, only a point (node 1420709010).
Photographs: from the air on the west (Kogure Shinya, Tokyo Art Beat); the west front (Ginza); the south approach and
the pool court (Bijutsu Techo, 2021); Kankai-an and the east side from the south-east (ART iT).
No heights are published that I could find. The heights are estimates, worked out by fitting the west aerial, the west
front and the east view to the plan together: wing walls 4.9 m, the three large peaks 12.5, 11 and 11 m, the long
vault 7.7 m, Kankai-an 12 m; good to about a metre, Kankai-an less so. The ground is taken as level, though it falls
a little to the east. Still guessed: the flat roofs between the pavilions (4.5 m), the passage to Kankai-an, and the
exact size of its foot. Its glazed peak is flatter than the slate below; one even slope is drawn.

Position: the plan laid over the GSI aerial at the pin's own coordinates (December 2026) falls on the building; the
pin is by the tip of the south-west wing. An earlier version stood 29 m too far west and 48 m too far south.

Positions are given as pixels of a 4x enlargement of the photograph (`px(x, y)`, 0.12 m each) and turned into a frame
at the pin with bearing 90: `along` runs east, `out` runs south.
"""

PIN_X, PIN_Y = 206.0, 633.6   # the pin, in the enlargement's pixels
M = 0.12                      # metres a pixel of the enlargement


def px(x, y):
    return ((x - PIN_X) * M, (y - PIN_Y) * M)


def draw(h):
    s = h.site(90)
    part = h.part
    R = lambda pts: s.ring([px(x, y) for x, y in pts])
    p = []
    # The long vaulted block on the east, and the flat-roofed veranda along its east side.
    p.append(part(R([(498, 105), (598, 100), (646, 585), (546, 592)]), 0, 7.7, 1.6, 'round'))
    p.append(part(R([(598, 100), (628, 97), (638, 185), (686, 604), (648, 606)]), 0, 4.6))
    # The north-west and south-west wings, low vaults with a raised roof light along each.
    p.append(part(R([(82, 145), (148, 112), (268, 318), (205, 352)]), 0, 6.2, 1.3, 'round'))
    p.append(part(R([(218, 420), (280, 445), (208, 668), (144, 642)]), 0, 6.2, 1.3, 'round'))
    p.append(part(R([(125, 161), (134, 156), (208, 278), (199, 283)]), 5.8, 6.8))
    p.append(part(R([(230, 484), (239, 487), (191, 625), (182, 622)]), 5.8, 6.8))
    # The flat roofs between the pavilions, round the open pool court.
    p.append(part(R([(300, 262), (500, 255), (510, 290), (450, 292), (455, 412), (522, 410), (525, 450), (400, 505),
                     (345, 508), (330, 450), (290, 430), (285, 330)]), 0, 4.5))
    p.append(part(R([(460, 195), (505, 193), (510, 262), (462, 264)]), 0, 4.5))
    # The west entrance between the wings, under its small pointed roof.
    p.append(part(R([(212, 350), (275, 318), (290, 430), (218, 422)]), 0, 6.2, 1.5, 'pyramidal'))
    # The three large pyramid roofs: north, Gallery A in the middle, south.
    p.append(part(R([(350, 155), (458, 150), (462, 262), (352, 266)]), 0, 11.0, 5.5, 'pyramidal'))
    p.append(part(R([(318, 300), (440, 298), (442, 420), (320, 424)]), 0, 12.5, 7.4, 'pyramidal'))
    p.append(part(R([(400, 452), (497, 448), (502, 552), (402, 556)]), 0, 11.0, 5.7, 'pyramidal'))
    # The two small ones behind the wings.
    p.append(part(R([(258, 240), (318, 238), (320, 300), (260, 302)]), 0, 6.8, 2.8, 'pyramidal'))
    p.append(part(R([(272, 450), (342, 445), (347, 508), (275, 512)]), 0, 6.8, 2.8, 'pyramidal'))
    # Kankai-an (2008): the passage to it, its concrete foot, and the square body carried out over the foot.
    p.append(part(R([(610, 99), (662, 95), (665, 140), (634, 142)]), 0, 4.5))
    kankai = [(735, 50), (770, 132), (690, 178), (650, 98)]
    cx, cy = 711, 114
    p.append(part(R([(cx + (x - cx) * 0.6, cy + (y - cy) * 0.6) for x, y in kankai]), 0, 1.6))
    p.append(part(R(kankai), 1.6, 12.0, 4.7, 'pyramidal'))
    main = R([(82, 145), (148, 112), (240, 270), (258, 240), (350, 235), (350, 155), (458, 150), (460, 195), (503, 193),
              (498, 105), (598, 100), (628, 97), (638, 185), (686, 604), (546, 592), (525, 410), (497, 448), (502, 552),
              (402, 556), (400, 505), (275, 512), (272, 470), (208, 668), (144, 642), (218, 420), (205, 352)])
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
    # Its best-known side is the west: the camera looks east over the lawn at the two wings and the pyramids.
    return {'o': [main, R(kankai)], 'p': p, 'v': 90, 'g': mark}
