"""ICA San Diego, Encinitas campus (formerly the Lux Art Institute): the Artist Pavilion on the hill (Renzo Zecchetto
Architects) and the Education Pavilion by the road, where the pin stands.

Both plans are read off Esri's aerial picture, good to about 0.3 m. The Artist Pavilion's shape comes from Architect Magazine
(which names the architect), a drone photograph from the south-east in Ranch & Coast and six Flickr photographs of both long
sides; the Education Pavilion's from its builder's photograph of the entrance (Dempsey Construction). No height is
published. They are scaled from people and doors in the photographs, good to about half a metre: canopy and main roof
5.7 m, light towers 8.6 m, living room 3.6 m; Education Pavilion eaves 3.3 m, entrance block 4.6 m. Its ridge (5.9 m) is
an estimate from the roof's low pitch. The hill is drawn level at the Artist Pavilion's entrance, so the lower storey that
shows on the downhill side is left out. The two stand about 130 m apart, as they do. The Balboa Park gallery, closed in
2026, is not drawn. Points are metres east and south of each picture's middle.
"""


def draw(h):
    a = h.site(90, 33.02784, -117.25758)       # the Artist Pavilion's picture: 0.05 m a point
    b = h.site(90, 33.027404, -117.256145)     # the Education Pavilion's: 0.044 m a point
    p = []

    def A(pts):
        return a.ring([((x - 500) * 0.05, (y - 500) * 0.05) for x, y in pts])

    def B(pts):
        return b.ring([((x - 500) * 0.044, (y - 500) * 0.044) for x, y in pts])

    # ARTIST PAVILION. The main volume, studio and gallery.
    p.append(h.part(A([(462, 383), (533, 305), (632, 208), (662, 176), (688, 167), (704, 226), (672, 262), (712, 310), (690, 385),
                       (525, 558), (455, 495), (512, 428)]), 0, 5.7))
    # The white room at the north-east end, a little lower, standing out from the wall.
    p.append(h.part(A([(672, 262), (728, 207), (803, 280), (733, 372), (712, 362), (690, 385)]), 0.3, 5.4))
    # Four light towers of board-marked concrete.
    for q in ([(513, 327), (533, 304), (584, 353), (566, 375)], [(548, 296), (572, 266), (630, 298), (612, 320)],
              [(590, 248), (620, 219), (668, 268), (643, 290)], [(632, 208), (662, 176), (688, 167), (703, 235), (672, 242)]):
        p.append(h.part(A(q), 5.7, 8.6))
    # The lower roofs along the uphill side, stepping down to the entrance.
    p.append(h.part(A([(370, 480), (462, 383), (512, 428), (412, 512)]), 0, 4.7))
    p.append(h.part(A([(325, 512), (370, 480), (412, 512), (300, 612), (288, 578), (340, 533)]), 0, 3.6))
    # The canopy that runs on from the main roof and folds down at its end.
    p.append(h.part(A([(288, 641), (455, 495), (525, 558), (360, 718)]), 5.2, 5.7))
    p.append(h.part(A([(288, 641), (296, 634), (368, 710), (360, 718)]), 2.2, 5.2))
    # The curved wall under it.
    p.append(h.part(A([(455, 495), (380, 560), (346, 596), (336, 618), (338, 642), (350, 664), (370, 682), (396, 690), (525, 558)]), 0, 3.4))
    # The living room, a white box with a long window, on a recessed base.
    p.append(h.part(A([(525, 560), (548, 595), (425, 722), (396, 692)]), 0, 0.8))
    p.append(h.part(A([(525, 560), (560, 605), (430, 736), (390, 692)]), 0.8, 3.6))
    # The skylight on the main roof.
    p.append(h.part(A([(493, 470), (528, 433), (543, 449), (510, 485)]), 5.7, 6.1))

    # EDUCATION PAVILION. A metal roof with a ridge from north to south, its ends hipped under a small gable.
    def slope(pts, eave, top, down):
        p.append([[B(pts)], 0, top, round(top - eave, 2), 'skillion', down, 0])

    slope([(158, 140), (265, 232), (408, 232), (408, 815), (250, 815), (158, 905)], 3.3, 5.9, 270)
    slope([(655, 140), (560, 232), (408, 232), (408, 815), (565, 815), (655, 905)], 3.3, 5.9, 90)
    slope([(158, 140), (655, 140), (560, 232), (265, 232)], 3.3, 4.3, 0)
    slope([(158, 905), (655, 905), (565, 815), (250, 815)], 3.3, 4.3, 180)
    # The timber block at its entrance and the flat canopy beside it.
    p.append(h.part(B([(645, 405), (686, 405), (686, 490), (645, 490)]), 0, 4.6))
    p.append(h.part(B([(655, 490), (690, 490), (690, 690), (655, 690)]), 3.0, 3.3))
    o = [A([(288, 641), (300, 612), (288, 578), (325, 512), (662, 176), (688, 167), (704, 226), (728, 207), (803, 280), (733, 372), (712, 365),
            (525, 558), (560, 605), (430, 736), (390, 692), (360, 718)]),
         B([(158, 140), (655, 140), (655, 405), (686, 405), (690, 690), (655, 690), (655, 905), (158, 905)])]
    # Its mark: the canopy folded down at one end, the towers behind.
    mark = ['......#.#.#',
            '......#.#.#',
            '###########',
            '##.....####',
            '##.....####',
            '##.########',
            '...#...####',
            '...########']
    # Seen from the south, up the hill, with the folded canopy on the left.
    return {'o': o, 'p': p, 'v': 340, 'g': mark}
