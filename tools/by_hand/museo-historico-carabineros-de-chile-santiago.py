"""Museo Histórico y Centro Cultural Carabineros de Chile, Antonio Varas 1690, Providencia, Santiago.

The white two-storey house of the old museum, long and narrow with grey hipped roofs, above two pools; and behind it the
cultural centre (Gonzalo Mardones Viviani, 2008-2010), most of it under the paving, which shows only as a glass hall under
a raking white concrete roof and some low walls. Architect and dates: World Architecture Community, project page.
Measured: the roofs, from the Esri satellite picture (tile pixels, 0.12 m each, from the tile's middle); OpenStreetMap has
the house about 5 m further east. Seen in photographs (Flickr; the architect's on worldarchitecture.org): the house's front
from the west, its yard side, the glass hall from two sides. Estimated from doors and people: every height.
Left out: the ramps and court below the ground, and the large roof at the east edge, which no photograph identifies.
The record's pin stood on the Carabineros school, 75 m to the south. `along` runs east, `out` runs south.
"""


def draw(h):
    s = h.site(90, -33.4424, -70.6118)
    q = lambda *pts: s.ring([((x - 500) * 0.12, (y - 500) * 0.12) for x, y in pts])
    part, p = h.part, []
    # The house: pavilions at the north end and in the middle, the long range between, the south wing.
    p.append(part(q((139, 284), (258, 250), (277, 322), (162, 354)), 0, 12.0, 2.6, 'hipped'))
    p.append(part(q((180, 338), (268, 314), (297, 425), (207, 449)), 0, 11.6, 2.2, 'hipped'))
    p.append(part(q((148, 452), (304, 416), (316, 474), (170, 516)), 0, 12.2, 2.6, 'hipped'))
    p.append(part(q((187, 506), (297, 482), (310, 574), (208, 602)), 0, 11.6, 2.2, 'hipped'))
    p.append(part(s.circle((152 - 500) * 0.12, (320 - 500) * 0.12, 2.3, 8), 0, 5.8, 0.9, 'pyramidal'))   # the bay window
    p.append(part(q((160, 356), (178, 351), (196, 436), (180, 441)), 0, 1.3))                             # the raised terrace
    # The narrow white strip on the yard side, and the low rooms that tie the house to the new hall.
    p.append(part(q((272, 330), (290, 326), (312, 408), (296, 413)), 0, 8.8))
    p.append(part(q((299, 520), (345, 508), (358, 572), (310, 576)), 0, 4.4))
    p.append([[q((356, 540), (470, 505), (484, 548), (366, 574))], 0, 4.2, 1.6, 'skillion', 80, 0])
    p.append(part(q((468, 494), (534, 482), (537, 500), (484, 530)), 0, 2.6))
    # The glass hall and its roof, a slab carried out past the glass; the lower white block behind it.
    p.append(part(q((630, 366), (722, 412), (684, 502), (582, 456)), 0, 5.8))
    p.append(part(q((613, 346), (737, 402), (692, 517), (566, 461)), 5.8, 7.0))
    p.append(part(q((735, 404), (778, 424), (715, 572), (596, 516), (606, 482), (692, 517)), 0, 5.6))
    p.append(part(q((778, 424), (806, 436), (745, 572), (715, 572)), 0, 4.2))
    p.append(part(q((806, 436), (860, 460), (832, 580), (766, 548)), 0, 2.6))
    # The beams over the sunken court on the south side.
    for i in range(6):
        x, y = 640 + i * 18, 542 + i * 6
        p.append(part(q((x, y), (x + 5, y + 2), (x - 15, y + 52), (x - 20, y + 50)), 0, 0.9))
    # The two pools before the house, as low basins.
    p.append(part(q((66, 328), (107, 350), (18, 515), (-22, 494)), 0, 0.6))
    p.append(part(q((124, 360), (150, 372), (193, 580), (165, 588), (38, 524)), 0, 0.6))
    mark = ['.##.....##.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    house = q((139, 284), (258, 250), (304, 416), (322, 510), (345, 508), (470, 500), (534, 482), (537, 500), (484, 548),
              (366, 574), (310, 576), (208, 602), (170, 516), (148, 452), (180, 441), (162, 354))
    hall = q((613, 346), (737, 402), (860, 460), (832, 580), (720, 575), (596, 516), (566, 461))
    return {'o': [house, hall], 'p': p, 'v': 75, 'g': mark}
