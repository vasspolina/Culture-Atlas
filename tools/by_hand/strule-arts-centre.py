"""Strule Arts Centre, Omagh: theatre, gallery and cafe on a bank between Townhall Square and the River Strule.

On the river a rough stone base carries a tall glazed hall under a thin, wide flat roof, a long glazed box hung on its front, and a lower glazed
cafe to the west with a terrace on it. Four saw-tooth roof lights stand on the hall; the auditorium rises behind; lower ranges close the west and
south sides, and a canopy turns the corner at the entrance on the square.
Plan: off the aerials (Esri, five dates). OpenStreetMap draws the block about 6 m too far west and 3 m too far north, while its bridge and weir
agree with the aerials, so the walls follow the aerials: about 41 m by 38 m.
Heights are estimated from a square-on photograph of the river front, scaled by the hall's width on the aerial: base 3.9 m, box and cafe 8.5 m,
hall roof 12.2 m. They are counted from the walk along the river; the square on the entrance side lies at the top of the stone base.
Guesses: the auditorium (13 m) and the west and south ranges (8.5 and 11 m), seen only from above and at the edge of photographs.
Left out: the timber louvres, the outside stairs, the metal tree in the square and the plant on the roof.
`along` runs east-south-east with the river front (bearing 114), `out` away from the river, from 54.6007 N, 7.30316 W.
"""


def draw(h):
    s = h.site(114, 54.6007, -7.30316)
    box = lambda a0, a1, o0, o1, base, top, roof=0, shape='': h.part(s.box(a0, a1, o0, o1), base, top, roof, shape)

    def falls(q, bearing):
        q[5] = bearing
        return q

    p = [box(-26.5, 13.2, -19, 17.5, 0, 3.9)]
    # The hall and its wide roof, with the saw-tooth lights
    p += [box(-6.8, 12.6, -19, 15.8, 3.9, 11.5), box(-7.6, 14.5, -20.5, 17, 11.5, 12.2)]
    p += [falls(box(a, a + 3.9, -12, 7, 12.2, 13.4, 1.2, 'skillion'), 114) for a in (-7, -3.1, .8, 4.7)]
    # The glazed box hung on the river front, and the cafe with the terrace on its roof
    p += [box(-9.8, 5.4, -20.6, -19, 3.7, 8.5), box(-24.5, -6.8, -18.4, -13, 3.9, 8), box(-26.3, -6.8, -20.2, -13, 8, 8.6)]
    # The auditorium, the west and south ranges and the low strip of plant between them
    p += [box(-18.5, -8.4, -12.5, 6.8, 3.9, 13), box(-26.5, -6.8, -13, 17.5, 3.9, 8.5)]
    p.append(falls(box(-22, -6.8, 11, 18.5, 3.9, 11, 1.2, 'skillion'), 204))
    # The canopy round the entrance corner
    p.append(box(7.5, 15.2, 10.5, 18.8, 7.2, 7.7))

    o = [(-26.5, -20.2), (-9.8, -20.6), (14.5, -20.5), (14.5, 10.5), (15.2, 10.5), (15.2, 18.8), (7.5, 18.8), (-22, 18.5), (-26.5, 17.5)]
    # The river front: the tall hall, the box hung on it, the cafe, the stone base.
    mark = ['..#.#.#....',
            '########...',
            '.#.#.#.#...',
            '.#.#.#.####',
            '.#.########',
            '.#.#.#.#.#.',
            '.#.########',
            '###########',
            '###########']
    return {'o': [s.ring(o)], 'p': p, 'v': 190, 'g': mark}
