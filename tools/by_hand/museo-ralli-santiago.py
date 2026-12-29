"""Museo Ralli, Alonso de Sotomayor 4110, Vitacura, Santiago de Chile (opened 1992, the museum's own site).

A closed, rose-plastered building of plain blocks round a court, with low tiled roofs behind the parapets; at the corner of
the two streets a broad flight of steps climbs to the tallest block, which holds the door.
Measured: the plan, the court and the roof edges, from the Esri satellite picture (tile pixels, 0.09 m each, from the
record's pin), which agrees with OpenStreetMap's outline. Seen in photographs (Wikimedia Commons, Flickr): the corner from
the southwest, the west side in part. Estimated from the door and the steps: every height. The north and east sides are
known only from above. `along` runs east, `out` runs south.
"""


def draw(h):
    s = h.site(90, -33.396800043, -70.59199935)
    q = lambda *pts: s.ring([((x - 500) * 0.09, (y - 500) * 0.09) for x, y in pts])
    part, p = h.part, []

    def slope(ring, base, top, roof, down):
        p.append([[ring], base, top, roof, 'skillion', down, 0])

    # The steps and the terrace at the corner.
    for k, z in ((0, 0.5), (9, 1.0), (18, 1.5)):
        p.append(part(q((268 + k, 537), (245 + k, 676 - k), (418, 716 - k), (432, 640), (320, 560)), 0, z))
    # Round the court: the north range, and the west and east ranges with a ridge along each.
    slope(q((358, 232), (766, 322), (752, 384), (346, 292)), 0, 6.6, 0.8, 193)
    slope(q((366, 292), (404, 301), (376, 456), (332, 446)), 0, 6.2, 0.8, 283)
    slope(q((404, 301), (460, 314), (428, 462), (376, 456)), 0, 6.2, 0.8, 103)
    slope(q((662, 368), (712, 380), (684, 516), (634, 500)), 0, 6.2, 0.8, 283)
    slope(q((712, 380), (752, 388), (727, 530), (684, 516)), 0, 6.2, 0.8, 103)
    # The hall south of the court, the highest roof, its gable end to the west.
    slope(q((314, 446), (742, 542), (734, 568), (304, 474)), 0, 9.6, 1.0, 13)
    slope(q((304, 474), (734, 568), (722, 594), (292, 516)), 0, 9.6, 1.4, 193)
    # The corner block behind the steps, with its notch, and the lower shoulder beside it.
    p.append(part(q((299, 518), (330, 525), (318, 612), (289, 598)), 0, 7.6))
    p.append(part(q((325, 524), (470, 552), (447, 655), (352, 634), (354, 624), (308, 612)), 0, 8.6))
    p.append(part(q((366, 554), (432, 568), (420, 628), (355, 612)), 8.6, 9.1))       # its square skylight
    slope(q((470, 552), (780, 606), (760, 690), (520, 636), (516, 664), (447, 655)), 0, 8.4, 0.9, 193)
    # The low wing with the museum's name, and the parapeted rooms along the south street.
    slope(q((427, 652), (513, 668), (505, 704), (420, 690)), 0, 5.8, 0.8, 193)
    p.append(part(q((420, 690), (505, 704), (497, 754), (412, 736)), 0, 5.0))
    p.append(part(q((513, 640), (640, 670), (627, 728), (502, 700)), 0, 5.0))
    p.append(part(q((640, 670), (762, 694), (750, 756), (627, 728)), 0, 4.4))
    # The flat-roofed strip along the east side.
    p.append(part(q((752, 436), (826, 452), (786, 606), (722, 590)), 0, 3.6))
    mark = ['.....#####.',
            '.##..######',
            '####.######',
            '####.######',
            '####.######',
            '####.###.##',
            '####.###.##',
            '###########',
            '.##########',
            '###########']
    o = q((358, 218), (344, 279), (367, 284), (332, 434), (311, 429), (268, 535), (245, 676), (412, 716), (412, 736),
          (497, 754), (505, 700), (750, 756), (762, 694), (786, 606), (826, 452), (750, 435), (770, 313))
    return {'o': [o], 'p': p, 'v': 35, 'g': mark}
