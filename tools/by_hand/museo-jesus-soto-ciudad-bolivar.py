"""Museo de Arte Moderno Jesus Soto, Ciudad Bolivar: plain white boxes turned at angles round a garden, joined by low covered walks.

Carlos Raul Villanueva, opened 1973 (Wikipedia, jesus-soto.com). Positions are traced from the Esri satellite view (about 1 m to
the pixel here), moved 3 m north to sit with OpenStreetMap, whose outline has the same boxes. Heights are estimates: the entrance
block 11 m, scaled from its door in photographs on Wikimedia Commons and jesus-soto.com; the tall ribbed hall beside the yellow
Penetrable about 13 m, from the children standing there; covered walks 3.6 m. The other galleries were seen only from above or in part,
and stand at 6 to 8.5 m. Soto's outdoor Penetrables are left out. `along` runs east, `out` south.
"""


def draw(h):
    s = h.site(90, 8.1323, -63.5368)
    # A point of the 1000-pixel satellite picture, 0.22 m to the pixel.
    px = lambda *q: s.ring([((x - 502) * 0.22, (y - 514) * 0.22) for x, y in q])
    p = []

    def add(base, top, *q):
        p.append(h.part(px(*q), base, top))

    # The entrance block: the corner by the door is cut back below and carries the long window above.
    add(0, 11.0, (440, 335), (479, 397), (499, 412), (432, 422), (390, 362))
    add(4.2, 11.0, (440, 335), (450, 329), (503, 409), (499, 412), (479, 397))
    add(0, 4.2, (478, 372), (503, 409), (499, 412), (479, 397), (470, 384))
    # The galleries on the north-west: a long one, then three stepping round.
    add(0, 7.0, (324, 384), (362, 414), (290, 506), (232, 490))
    add(0, 8.5, (198, 362), (270, 432), (225, 480), (148, 408))
    add(0, 8.0, (138, 404), (212, 472), (182, 518), (100, 456))
    add(0, 7.5, (68, 474), (180, 530), (158, 580), (44, 520))
    # South-west and in the garden.
    add(0, 7.0, (190, 590), (345, 634), (330, 690), (175, 640))
    add(0, 7.5, (310, 545), (370, 548), (367, 618), (305, 608))
    # The south wing and the block beside it.
    add(0, 8.0, (408, 654), (464, 682), (446, 742), (394, 846), (334, 814))
    add(0, 6.0, (490, 634), (562, 666), (546, 722), (470, 698))
    add(0, 5.0, (452, 582), (502, 580), (472, 646), (462, 682), (408, 654))
    # East: the tall hall with the lower strip along its side, and two smaller rooms.
    add(0, 13.0, (628, 408), (718, 434), (680, 592), (606, 572))
    add(0, 10.0, (612, 402), (628, 408), (606, 572), (596, 568))
    add(0, 6.5, (522, 384), (582, 400), (566, 462), (508, 446))
    add(0, 5.0, (500, 524), (545, 524), (562, 576), (600, 580), (600, 600), (478, 596), (486, 576))
    # Covered walks between them.
    add(0, 3.6, (345, 402), (412, 392), (450, 424), (352, 432))
    add(0, 3.6, (212, 472), (290, 506), (304, 545), (304, 612), (290, 608), (288, 552), (225, 508), (182, 518))
    add(0, 3.6, (158, 566), (200, 594), (184, 622), (140, 586))
    add(0, 3.6, (345, 618), (442, 648), (408, 668), (338, 650))
    add(0, 3.6, (500, 448), (606, 472), (602, 488), (496, 466))
    outline = [px((450, 329), (503, 409), (450, 424), (362, 430), (290, 506), (304, 545), (310, 545), (370, 548), (369, 624), (430, 640), (486, 576),
                  (500, 524), (545, 524), (562, 576), (596, 568), (602, 488), (496, 466), (522, 384), (582, 400), (572, 464), (600, 470), (612, 402),
                  (718, 434), (680, 592), (600, 600), (490, 634), (562, 666), (546, 722), (464, 690), (446, 742), (394, 846), (334, 814), (400, 668),
                  (338, 650), (330, 690), (175, 640), (158, 580), (44, 520), (68, 474), (110, 495), (100, 456), (138, 404), (160, 408), (198, 362),
                  (270, 432), (324, 384), (412, 392), (390, 362))]
    # Its mark: the white entrance block, the dark window wrapped round its corner and the door under it.
    mark = ['.......#...',
            '....######.',
            '###########',
            '###########',
            '#####....##',
            '###########',
            '###########',
            '#####..####',
            '#####..####']
    # From the forecourt: the entrance faces north-east.
    return {'o': outline, 'p': p, 'v': 215, 'g': mark}
