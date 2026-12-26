"""Museo de Bellas Artes, Caracas: a low neoclassical house of galleries round a garden court, and the tall concrete extension behind it.

Both by Carlos Raul Villanueva: the first building designed in 1935, the extension with Oscar Carmona, designed 1966 and built
1972-73 (guiaccs.com). Positions are traced from the Esri satellite view; OpenStreetMap has the old building right, and the new
one a few metres out. The extension's hall is published as 21 by 21 m on four levels, which fits the picture. Heights are
estimates: the front about 9.5 m from people standing before it, the wings 8 m, the extension 22 m from its rows of floor
fixings and its shadow. Photographs seen: the entrance, the court, two corners and the garden entrance of the extension (Wikimedia
Commons, guiaccs.com, SOS Brutalism). The canopies among the trees are seen only from above. `along` runs east, `out` south.
"""


def draw(h):
    s = h.site(90, 10.5005, -66.8965)
    # A point of the 1000-pixel satellite picture, 0.2 m to the pixel.
    m = lambda x, y: ((x - 500) * 0.2, (y - 500) * 0.2)
    px = lambda *q: s.ring([m(*c) for c in q])
    p = []

    def add(ring, base, top, roof=0, shape='', face=None):
        p.append([[ring], base, top, roof, shape, face, 0])

    # The entrance: a hall behind a curved front, two pavilions, four columns under the inscription and the crest.
    add(px((204, 398), (250, 402), (280, 395), (300, 435), (292, 462), (262, 470), (257, 488), (236, 480), (208, 432)), 0, 8.8)
    add(px((180, 394), (206, 398), (208, 432), (198, 436), (175, 424)), 0, 9.0)
    add(px((219, 478), (236, 480), (258, 488), (257, 518), (224, 511)), 0, 9.0)
    add(px((197, 435), (208, 432), (236, 480), (221, 484), (212, 462)), 6.6, 9.4)
    add(px((199, 440), (203, 439), (225, 479), (221, 482), (213, 463)), 9.4, 10.4)
    for x, y in ((202, 441), (208, 451), (214, 462), (220, 474)):
        add(s.circle(*m(x, y), 0.55, 10), 0, 6.6)
    # West wing, with its lantern and the loggia on the court.
    add(px((223, 266), (268, 280), (270, 300), (246, 400), (187, 392)), 0, 8.0)
    add(px((240, 290), (266, 297), (239, 402), (212, 395)), 8.0, 10.2, 1.4, 'gabled')
    add(px((262, 322), (281, 326), (268, 388), (247, 384)), 0, 6.8)
    # North: the room on the court, and the later galleries with their lanterns and tilted roofs.
    add(px((278, 298), (341, 312), (334, 340), (262, 320)), 0, 7.6)
    add(px((244, 246), (320, 268), (308, 294), (238, 280)), 0, 7.6)
    add(px((250, 252), (308, 270), (304, 288), (246, 272)), 7.6, 9.4, 1.2, 'gabled')
    add(px((298, 178), (342, 192), (320, 268), (262, 250), (272, 214), (288, 212)), 0, 7.4)
    add(px((300, 184), (336, 194), (330, 224), (294, 212)), 7.4, 9.2, 1.2, 'gabled')
    add(px((275, 221), (308, 230), (304, 250), (271, 240)), 7.4, 9.2, 1.2, 'gabled')
    add(px((342, 192), (350, 194), (328, 304), (320, 302)), 0, 6.0)
    for i in range(3):
        x, y = 354 - i * 5.5, 195 + i * 23
        add(px((x, y), (x + 29, y + 8), (x + 16, y + 25), (x - 7, y + 19)), 0, 7.0, 1.6, 'skillion', 90)
    add(px((338, 266), (362, 272), (358, 308), (332, 302)), 0, 7.6)
    add(px((397, 195), (446, 206), (420, 300), (370, 292)), 0, 8.0)
    add(px((403, 204), (440, 211), (420, 298), (384, 291)), 8.0, 10.2, 1.4, 'gabled')
    # The curved gallery on the east of the court.
    add(px((336, 312), (365, 312), (390, 326), (406, 348), (414, 374), (417, 402), (383, 408), (380, 384), (370, 362), (354, 346), (336, 338)), 0, 7.4)
    # South wing, its lantern and loggia, and the two rooms at its east end.
    add(px((262, 470), (296, 462), (380, 484), (370, 548), (256, 518)), 0, 8.0)
    add(px((270, 470), (378, 495), (373, 516), (262, 492)), 8.0, 10.4, 1.4, 'gabled')
    add(px((298, 452), (360, 466), (356, 480), (292, 464)), 0, 6.8)
    add(px((376, 412), (408, 420), (392, 486), (358, 480)), 0, 7.6)
    add(px((402, 450), (426, 458), (402, 536), (376, 528)), 0, 8.0)
    add(px((408, 456), (424, 461), (403, 530), (390, 526)), 8.0, 10.0, 1.2, 'gabled')
    # Concrete canopies between the old building and the new.
    add(px((400, 304), (455, 312), (450, 345), (412, 338)), 3.6, 4.6)
    add(px((462, 295), (505, 268), (511, 286), (528, 285), (524, 320), (495, 350), (460, 354), (468, 328)), 3.8, 4.8)
    add(px((447, 356), (504, 370), (514, 400), (500, 398)), 3.0, 3.8)
    add(px((432, 150), (448, 153), (468, 155), (538, 160), (542, 172), (530, 204), (500, 194), (468, 182), (464, 206), (436, 200), (426, 176)), 3.6, 4.6)
    add(px((450, 134), (460, 130), (470, 134), (467, 158), (448, 154)), 0, 8.0)
    # The extension: the 21 m hall with its stair and service shafts, and the stepped wing that ties it to the ramps.
    add(px((717, 541), (775, 557), (817, 562), (790, 668), (690, 647)), 0, 22.0)
    add(px((797, 616), (818, 620), (802, 676), (786, 668)), 0, 20.0)
    add(px((813, 629), (833, 636), (820, 682), (801, 677)), 0, 21.0)
    add(px((694, 652), (737, 666), (730, 684), (684, 672)), 0, 21.0)
    add(px((640, 488), (690, 545), (648, 588), (642, 572), (620, 572), (619, 536), (634, 522), (618, 510)), 0, 21.4)
    add(px((694, 546), (706, 562), (697, 588), (675, 602), (666, 582), (652, 584)), 0, 20.4)
    add(px((605, 458), (650, 482), (713, 558), (706, 566), (640, 492)), 0, 22.6)
    add(px((533, 437), (557, 441), (605, 458), (622, 478), (638, 490), (575, 520), (515, 503)), 0, 11.0)
    add(px((522, 474), (545, 480), (539, 502), (517, 497)), 11.0, 12.6)
    add(px((475, 491), (575, 517), (566, 552), (466, 526)), 0, 4.6)
    outline = [px((180, 394), (223, 266), (244, 246), (298, 178), (446, 206), (420, 300), (456, 312), (417, 402), (428, 458), (402, 536),
                  (370, 548), (224, 511), (212, 462), (175, 424)),
               px((475, 491), (533, 437), (605, 458), (650, 482), (710, 556), (717, 541), (817, 562), (833, 636), (820, 682), (730, 684),
                  (684, 672), (700, 590), (675, 602), (620, 572), (575, 520), (566, 552), (466, 526))]
    # Its mark: the entrance, a scalloped crest over four columns between two plain pavilions.
    mark = ['...#.#.#...',
            '..#######..',
            '###########',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    # From the round Plaza de los Museos: the curved front faces west-south-west, the extension stands behind.
    return {'o': outline, 'p': p, 'v': 70, 'g': mark}
