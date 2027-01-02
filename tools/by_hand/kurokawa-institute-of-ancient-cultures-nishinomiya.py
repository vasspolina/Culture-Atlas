"""Kurokawa Institute of Ancient Cultures, on a terrace in the hills above Nishinomiya: one square white block of two storeys
under a wide flat roof with deep eaves, its entrance and balcony set back in the middle of the north front.

Plan: OpenStreetMap's outline, 33 m square, which is the edge of the eaves and lies midway between the roof in the aerial
pictures of Japan's mapping agency and of Esri, which lean opposite ways; both show the flat roof 2 to 2.5 m inside that edge.
No open height survey covers the city. Heights are solved from two photographs of the north front together against the plan
(museum.or.jp, nisseisan.co.jp), good to about .6 m: top of the roof 10.1 m, eaves 8.2 m, balcony 4.1 m. The same solution
gives the balcony rail 1.1 m. Zero is the forecourt, which is higher than the road.
Estimated: the depth of the set-back entrance and balcony (about 3.5 m). The low wing that stood west of the block is gone in
the newest aerial picture and is left out; so is the covered drive under the west end of the front, seen in one picture only.
`along` runs east (92 degrees), `out` runs south.
"""


def draw(h):
    s = h.site(92, 34.7625, 135.309194)
    A0, A1, O0, O1 = -14.3, 18.6, -15.5, 17.2         # the edge of the eaves
    WALL, RIM = 2.5, 2.2                              # how far inside it the walls and the raised rim stand
    EAVE, TOP = 8.2, 10.1
    w = (A0 + WALL, A1 - WALL, O0 + WALL, O1 - WALL)
    def front(depth):
        """The block with its north front cut back in the middle."""
        return s.ring([(w[0], w[2]), (-3.5, w[2]), (-3.5, w[2] + depth), (6.4, w[2] + depth), (6.4, w[2]), (w[1], w[2]), (w[1], w[3]), (w[0], w[3])])
    p = [
        h.part(front(4), 0, 3.2),
        h.part(s.box(*w), 3.2, 4.1),
        h.part(front(3), 4.1, EAVE),
        # The roof: the eaves, four low slopes, and the raised rim with the flat roof in it.
        h.part(s.box(A0, A1, O0, O1), EAVE, 8.5),
    ]
    a0, a1, o0, o1 = A0 + RIM, A1 - RIM, O0 + RIM, O1 - RIM
    for edge, line in ([(A0, O0), (A1, O0)], [(a0, o0), (a1, o0)]), ([(A1, O0), (A1, O1)], [(a1, o0), (a1, o1)]), \
                      ([(A1, O1), (A0, O1)], [(a1, o1), (a0, o1)]), ([(A0, O1), (A0, O0)], [(a0, o1), (a0, o0)]):
        p.append(s.slope(edge, line, 8.55, 9.1))
        p[-1][1] = 8.5
    p.append(h.part(s.box(a0, a1, o0, o1), 8.5, TOP))
    mark = ['...........',
            '.#########.',
            '###########',
            '.###...###.',
            '.###...###.',
            '.#########.',
            '.###...###.',
            '.###...###.']
    return {'o': [s.box(A0, A1, O0, O1)], 'p': p, 'v': 197, 'g': mark}
