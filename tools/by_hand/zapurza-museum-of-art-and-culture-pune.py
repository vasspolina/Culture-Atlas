"""Zapurza Museum of Art and Culture, Kudje, by Khadakwasla lake (Shirish Beri with Dilip Joshi, 2022).

From Esri's aerial picture, which gives each roof, its ridge and the lakeside amphitheatre, and the museum's own
photographs: the entrance from the drive (a flat concrete roof between stone walls, a room with a rising roof to its left,
two tiled roofs behind), the gabled galleries with one long slope and one short, and the amphitheatre with two of the
galleries above it. Nothing is mapped in OpenStreetMap. The plan is read off the aerial, good to about 1 m. No height
is published: the entrance roof (3.8 m) is scaled from the entrance photograph, the galleries (6 to 9 m, two storeys
where the ground falls) are estimates. The ground falls to the lake and is drawn level here. Points are metres east and
north of the middle of the galleries. Left out, because no source says they are the museum's: the house by the road to the
north, the cottages to the south and the long roof on the shore.
"""


def draw(h):
    s = h.site(90, 18.41718, 73.73725)
    M = 0.15

    def P(pts):    # points of the aerial picture, 0.15 m each, from its middle
        return s.ring([((x - 500) * M, (y - 500) * M) for x, y in pts])

    p = []

    def flat(pts, base, top):
        p.append(h.part(P(pts), base, top))

    def slope(pts, eave, top, down):
        """A lean-to roof on walls: `down` is the bearing it falls along."""
        p.append([[P(pts)], 0, top, round(top - eave, 2), 'skillion', down, 0])

    # The entrance: a flat roof over stone rooms, open in the middle.
    flat([(414, 238), (500, 248), (506, 335), (478, 352), (470, 400), (445, 395), (435, 345), (410, 340)], 2.6, 3.8)
    flat([(418, 246), (442, 249), (440, 342), (414, 338)], 0, 2.6)
    flat([(474, 250), (498, 252), (502, 332), (474, 345)], 0, 2.6)
    # The rounded room beside it, its roof rising to the east.
    slope([(508, 236), (540, 229), (570, 228), (598, 235), (612, 250), (613, 280), (600, 303), (560, 328), (512, 340)], 3.4, 5.8, 270)
    # The galleries: long slope to the north, short one to the south.
    slope([(400, 340), (435, 345), (463, 488), (387, 492)], 3.4, 7.2, 356)
    slope([(387, 492), (463, 488), (470, 518), (385, 522)], 5.8, 7.2, 176)
    slope([(480, 352), (512, 350), (566, 453), (478, 480)], 3.4, 7.2, 345)
    slope([(478, 480), (566, 453), (578, 466), (572, 480), (482, 508)], 5.8, 7.2, 165)
    slope([(340, 545), (435, 560), (427, 662), (353, 655)], 4.2, 8.0, 5)
    slope([(353, 655), (427, 662), (415, 704), (356, 699)], 6.2, 8.0, 185)
    slope([(420, 698), (545, 655), (580, 745), (462, 776)], 4.6, 9.0, 346)
    slope([(462, 776), (580, 745), (568, 815), (485, 838)], 6.4, 9.0, 166)
    # Two galleries turned towards the lake, falling to the south-east.
    slope([(540, 512), (610, 470), (622, 478), (570, 520)], 5.8, 7.0, 330)
    slope([(570, 520), (622, 478), (676, 512), (668, 602), (640, 588)], 4.4, 7.0, 142)
    slope([(498, 562), (548, 530), (562, 541), (522, 572)], 5.8, 7.0, 330)
    slope([(522, 572), (562, 541), (645, 610), (592, 672)], 4.4, 7.0, 142)
    # The lower roofs between and behind them.
    slope([(447, 580), (482, 574), (518, 625), (518, 664), (448, 688)], 4.6, 5.8, 0)
    flat([(470, 842), (578, 818), (570, 850), (556, 880), (496, 882)], 0, 3.4)
    # The amphitheatre: rows that step down towards the lake, and its stage.
    west = [(765, 650), (728, 700), (712, 760), (706, 830), (715, 895)]
    east = [(838, 712), (815, 745), (803, 790), (800, 850), (792, 905)]
    n = 6
    for k in range(n):
        a = [(w[0] + (e[0] - w[0]) * k / n, w[1] + (e[1] - w[1]) * k / n) for w, e in zip(west, east)]
        b = [(w[0] + (e[0] - w[0]) * (k + 1) / n, w[1] + (e[1] - w[1]) * (k + 1) / n) for w, e in zip(west, east)]
        flat(a + b[::-1], 0, round(3.0 - 0.45 * k, 2))
    flat([(850, 735), (880, 728), (906, 736), (896, 800), (882, 858), (838, 852), (838, 790)], 0, 0.9)
    o = [P([(414, 238), (500, 246), (570, 228), (613, 250), (613, 280), (560, 328), (520, 352), (566, 453), (622, 474), (676, 512),
            (668, 602), (645, 610), (592, 672), (552, 670), (580, 745), (568, 815), (556, 880), (496, 882), (462, 780), (430, 712),
            (356, 699), (340, 545), (385, 522), (400, 340)]),
         P(west + east[::-1])]
    # Its mark: two gables, one long slope and one short, over the entrance's flat roof.
    mark = ['.......##..',
            '..##..####.',
            '.#########.',
            '###########',
            '##.######.#',
            '###########',
            '.#..#.#..#.',
            '.#..#.#..#.']
    # Seen from the lake side above the amphitheatre: the camera looks north-west.
    return {'o': o, 'p': p, 'v': 300, 'g': mark}
