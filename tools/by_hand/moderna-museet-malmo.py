"""Moderna Museet Malmö, Ola Billgrens plats 2–4: the electricity works of 1900–01 by John Smedberg (Rooseum from 1988
to 2006), with Tham & Videgård's extension of 2009, a perforated orange-red steel box at the north end of the front.

Sources: OpenStreetMap's way 35724417 ("Moderna Museet", old name Rooseum), a block of 50.5 by 26.4 m whose long west
side faces the square, Ola Billgrens plats; the architects' plans, cross-section, long sections and front elevation and
Åke E:son Lindman's photographs as Dezeen published them (2010); the café node, Kafé Sisko, which falls in the box's
ground floor. Published: the turbine hall's height of almost 11 m inside and the 2,650 m² floor area. Every other
height is an estimate scaled from the drawings by the mapped length: the box about 13 m, the turbine hall's walls about
12.4 m under a shallow gabled roof, the four corner turrets about 14 m with pointed caps to 15.6 m, the low front range
with arched windows about 7.9 m, the round corner turret at its south end about 11 m. From the plans: the front range
and the box about 10 m deep, the hall 16 m; the box 12.2 m along the front.

`along` runs up the west front from its south corner to its north corner (bearing 347.5); `out` runs east from the
front into the block.
"""

OUTLINE = [[13.0092749, 55.6048284], [13.0094496, 55.6043857], [13.0096437, 55.6044095], [13.0098067, 55.6044294],
           [13.0098585, 55.6044358], [13.0096885, 55.604879], [13.0092749, 55.6048284]]


def draw(h):
    s = h.site(347.5, 55.6043857, 13.0094496)   # the south corner of the front
    part = h.part
    L, W, F = 50.5, 26.4, 10.0                   # length, depth, depth of the front range and the box
    box = 12.2                                   # the extension's length along the front
    p = []
    # The turbine hall: the whole length behind the front, a shallow gabled roof behind a crenellated parapet.
    p.append(part(s.box(0, L, F, W), 0, 12.4))
    p.append(part(s.box(0.5, L - 0.5, F + 0.5, W - 0.5), 12.4, 13.3, 0.9, 'gabled'))
    # The four turrets at the hall's corners, with pointed caps.
    for a0, o0 in ((0, F), (L - 2.2, F), (0, W - 2.2), (L - 2.2, W - 2.2)):
        p.append(part(s.box(a0, a0 + 2.2, o0, o0 + 2.2), 0, 15.6, 1.6, 'pyramidal'))
    # The low front range on the square, from the south corner to the box.
    p.append(part(s.box(0, L - box, 0, F), 0, 7.9))
    # The round turret at its south corner.
    p.append(part(s.circle(1.3, 1.3, 1.3, 16), 0, 11.0, 1.4, 'onion'))
    # Tham & Videgård's box, its glazed ground floor behind the perforated skin.
    p.append(part(s.box(L - box, L, 0, F), 0, 13.0))
    # Its mark: the front from the square, the orange box on the left, the hall's parapet and turret above the range.
    mark = ['..........#',
            '####.....##',
            '####.#.#.##',
            '###########',
            '###########',
            '###########',
            '####.#.#.##',
            '####.#.#.##',
            '###########']
    # Seen from Ola Billgrens plats: the camera looks east, a little south, at the box and the front range.
    return {'o': [OUTLINE], 'p': p, 'v': 95, 'g': mark}
