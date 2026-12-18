"""Castello Sforzesco, Milan (Galeazzo II Visconti's castle of Porta Giovia, 1358 to 1370; rebuilt by Francesco Sforza
from 1450, with Filarete on the gate tower; restored and largely rebuilt by Luca Beltrami, 1893 to 1905, who raised
the Torre del Filarete again, 1900 to 1905, after the gunpowder explosion of 1521).

OpenStreetMap maps the castle as one multipolygon (relation 1918) with its five courts as holes, and its towers as
separate parts with heights tagged as approximate. No height is given for the whole. Here the mapped outline and
courts are kept as `o`, and the volumes are stood on it from the positions OpenStreetMap gives: the Piazza d'Armi
(the big front court), the Rocchetta and the Corte Ducale behind it, the Torre di Bona di Savoia between them, the two
round torrioni at the front corners, the square Torre Castellana and Torre Falconiera at the back corners, and the
Torre del Filarete in the middle of the front.
Sources: it.wikipedia (castle about 200 m a side, Filarete tower 70 m, the tower's stages: a square base under a
crenellated, corbelled top, a narrower clock stage, a bell stage with an arch on each side, an octagonal lantern
under a small dome; the Rocchetta five storeys around its court), and photographs on Wikimedia Commons: the front
from the Piazza Castello fountain, the tower from the Piazza d'Armi, the Torrione di Santo Spirito from inside, a
drone view from the park side and two views from the Torre Branca.
Published: the 70 m of the Filarete tower; the plan, from OpenStreetMap. Estimated from the photographs: the tower's
stages (base 34 m under a low roof to 35, clock stage to 52, bell stage to 60, lantern to 65.5,
dome to 70), the front walls with their
covered wall walk (about 20 m), the torrioni (drum to 31 m, crenellated gallery to 33, low cone to 37, lantern
to 40; OpenStreetMap tags 35 and 40), the Torre di Bona (40 m, as tagged), the back palaces (eaves 22 m, roofs to
about 26), and the back corner towers (eaves 25 m, roofs to 30). The moat is not drawn: heights are from the street.
`along` runs north-east along the front, from the centre of the Torrione di Santo Spirito (along 0) to the
Torrione del Carmine (along 186); `out` runs south-east, out of the front towards the Piazza Castello, so the
castle lies at negative out, with its back wall, on the Parco Sempione, at out = -186.
"""

OUTLINE = (
    [[[9.180474,45.469774],[9.180486,45.469765],[9.180354,45.469679],[9.180234,45.469601],[9.180222,45.469609],
    [9.180188,45.469587],[9.180039,45.469488],[9.179587,45.469194],[9.179564,45.469179],[9.179575,45.469168],
    [9.17959,45.469144],[9.179593,45.469114],[9.17959,45.469099],[9.179582,45.469084],[9.179568,45.469068],
    [9.179551,45.469055],[9.179512,45.469039],[9.179469,45.469033],[9.179442,45.469035],[9.179416,45.469041],
    [9.179396,45.469048],[9.179379,45.469059],[9.17936,45.469074],[9.179348,45.469092],[9.179342,45.469109],
    [9.179341,45.469127],[9.179345,45.469144],[9.179353,45.469159],[9.179377,45.469183],[9.179356,45.4692],
    [9.179047,45.469436],[9.178665,45.469726],[9.178477,45.469867],[9.178019,45.470211],[9.177988,45.470191],
    [9.177778,45.47035],[9.178003,45.470497],[9.178034,45.470473],[9.178514,45.470788],[9.178694,45.470906],
    [9.178716,45.47092],[9.178737,45.470934],[9.178845,45.471004],[9.17891,45.471046],[9.179402,45.471367],
    [9.179375,45.471388],[9.179596,45.471534],[9.179733,45.47143],[9.179925,45.471555],[9.18002,45.471483],
    [9.179797,45.471337],[9.180208,45.471024],[9.180751,45.470611],[9.18077,45.470596],[9.180786,45.470584],
    [9.181104,45.470341],[9.181121,45.470327],[9.181151,45.47034],[9.18119,45.470348],[9.181237,45.470346],
    [9.181259,45.470341],[9.181279,45.470333],[9.181298,45.470322],[9.181314,45.47031],[9.181328,45.470292],
    [9.181336,45.470273],[9.181339,45.470254],[9.181336,45.470235],[9.181327,45.470216],[9.181313,45.4702],
    [9.181297,45.470187],[9.18128,45.470177],[9.181246,45.470166],[9.18121,45.470162],[9.181179,45.470163],[9.18115,
    45.47017],[9.181113,45.470188],[9.181095,45.470175],[9.180491,45.469785],[9.180474,45.469774]],[[9.179223,
    45.470594],[9.179801,45.470965],[9.179576,45.471139],[9.179162,45.470867],[9.179013,45.470769],[9.178997,
    45.470781],[9.178928,45.470832],[9.178877,45.470799],[9.178688,45.470675],[9.178881,45.470527],[9.179033,
    45.470414],[9.179099,45.470365],[9.179111,45.470356],[9.179133,45.47037],[9.179141,45.470383],[9.179213,
    45.470431],[9.179158,45.47047],[9.179241,45.470527],[9.17927,45.470546],[9.179215,45.470588],[9.179223,
    45.470594]],[[9.180991,45.470349],[9.180867,45.470268],[9.180898,45.470245],[9.180333,45.46988],[9.180316,
    45.469893],[9.180185,45.469808],[9.180064,45.469728],[9.180081,45.469716],[9.179479,45.469326],[9.179198,
    45.469538],[9.179175,45.469555],[9.178889,45.469771],[9.178801,45.469837],[9.178706,45.469774],[9.178535,
    45.469903],[9.178609,45.469951],[9.17885,45.470109],[9.178874,45.470124],[9.178895,45.470139],[9.179077,
    45.470257],[9.179091,45.470266],[9.179106,45.470255],[9.179203,45.470318],[9.179165,45.470346],[9.179179,
    45.470355],[9.179257,45.470407],[9.179354,45.470336],[9.179413,45.470377],[9.179431,45.47039],[9.179449,
    45.470403],[9.179476,45.470423],[9.179386,45.470491],[9.18015,45.47099],[9.180657,45.470601],[9.18063,
    45.470583],[9.180687,45.47054],[9.18071,45.470524],[9.180736,45.47054],[9.180991,45.470349]],[[9.178955,
    45.471015],[9.179053,45.470942],[9.179003,45.47091],[9.178906,45.470982],[9.178955,45.471015]],[[9.178799,
    45.470913],[9.178852,45.470873],[9.178896,45.47084],[9.178858,45.470814],[9.178667,45.47069],[9.178653,
    45.470701],[9.178639,45.470693],[9.178556,45.470756],[9.17868,45.470837],[9.178704,45.470821],[9.178736,
    45.470842],[9.178716,45.470858],[9.17876,45.470887],[9.178799,45.470913]],[[9.178926,45.470321],[9.178907,
    45.470334],[9.178758,45.470447],[9.178619,45.470551],[9.178292,45.470337],[9.178598,45.470106],[9.178756,
    45.47021],[9.178926,45.470321]]]
)


def draw(h):
    s = h.site(47, 45.469120, 9.179458)
    part = h.part
    p = []

    def block(a0, a1, o0, o1, top, roof=0, shape='', base=0):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The front, between the torrioni: the curtain wall with the wings behind it and the covered wall walk on top.
    block(12, 82.5, -15, 1, 20, 4, 'gabled')
    block(105.9, 175, -15, 1, 20, 4, 'gabled')
    # The south-west flank (the Ospedale Spagnolo, with the Pieta Rondanini) and the narrow north-east one.
    block(0.5, 17, -112, -11, 19, 5, 'gabled')
    block(181, 187, -112, -11, 19, 2, 'gabled')
    # The Rocchetta, around its court (along 26 to 61, out -126 to -161): five storeys.
    block(0.5, 26, -165, -112, 23, 4, 'hipped')
    block(61, 74, -186, -112, 23, 4, 'hipped')
    block(26, 61, -126, -112, 23, 4, 'gabled')
    block(21.5, 61, -186, -161, 23, 4, 'gabled')
    # The Corte Ducale (court along 74 to 160, out -120 to -168), open to the Piazza d'Armi behind a low wall.
    block(74, 160, -120, -115, 9)
    block(74, 167.5, -186, -168, 22, 4, 'gabled')
    block(160, 187, -162.5, -112, 22, 4, 'gabled')
    # The square towers at the back corners: Castellana (west) and Falconiera (north), and the Ponticella beside it.
    block(-2.6, 21.5, -189.6, -165.4, 30, 5, 'pyramidal')
    block(167.5, 191.2, -189.2, -162.5, 30, 5, 'pyramidal')
    block(191, 211.5, -173.3, -162.4, 11, 3, 'gabled')
    # The Torre di Bona di Savoia, between the Piazza d'Armi, the Rocchetta and the Corte Ducale.
    block(64.6, 77.8, -120.4, -109.7, 40, 4, 'pyramidal')
    # The two round torrioni at the front corners: drum, corbelled gallery, low roof, lantern.
    for a, o in ((0.6, 0.4), s.of([9.181223, 45.470256])):
        p.append(part(s.circle(a, o, 12.3, 32), 0, 31))
        p.append(part(s.circle(a, o, 12.9, 32), 31, 37, 4, 'cone'))
        p.append(part(s.circle(a, o, 1.6, 12), 37, 40, 1.5, 'dome'))
    # The Torre del Filarete: square base, clock stage, bell stage, octagonal lantern under a small dome.
    a, o = 94.2, -7.6
    block(82.5, 105.9, -16.1, 0.9, 34)
    block(a - 9.5, a + 9.5, o - 7.5, o + 7.5, 35, 1, 'hipped', 34)
    block(a - 7, a + 7, o - 5.5, o + 5.5, 52, 0, '', 35)
    block(a - 4.5, a + 4.5, o - 4.5, o + 4.5, 60, 0, '', 52)
    p.append(part(s.circle(a, o, 2.8, 8), 60, 65.5))
    p.append(part(s.circle(a, o, 2.6, 16), 65.5, 70, 4.5, 'dome'))
    # Its mark: the Filarete tower between the two torrioni, over the front wall and its gate.
    mark = ['.....#.....',
            '....###....',
            '....###....',
            '....###....',
            '...#####...',
            '#..#####..#',
            '##.#####.##',
            '##.#####.##',
            '###########',
            '###########',
            '#####.#####']
    # Seen from the Piazza Castello, looking north-west at the front.
    return {'o': OUTLINE, 'p': p, 'v': 317, 'g': mark}
