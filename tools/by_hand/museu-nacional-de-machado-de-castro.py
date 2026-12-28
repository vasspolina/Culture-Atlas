"""Museu Nacional de Machado de Castro, Coimbra: the former bishops' palace, standing on the Roman cryptoporticus.

Three white ranges round a court, closed on the west by an open two-storey loggia; the church of Sao Joao de Almedina on the east; on the
north the grey block and the glass restaurant box of the recent enlargement. All of it stands on a terrace over the lower town.
Plan: OpenStreetMap's outline and parts, checked on the aerial (Esri). Heights are worked out from two photographs whose cameras were fitted
to that plan, one from the west and one from the square on the east, good to about 1 m: above the court, eaves 9 m, grey block 17 m, church
cornice 16 m, its turrets 22 m, glass box 9.6 m. The hill falls to the west; the terrace is drawn 9 m high on every side, an estimate
from a street photograph of its west wall, so the east front stands on ground that in truth is level with the court.
A guess: the number of columns in the loggia, and the height of the narrow strip along the north street. Left out: the fountain, statues,
the stairs in the court, cross and bells.
`along` runs east-north-east (bearing 72.5), `out` runs south-south-east, from the pin the drawing was measured from.
"""

NORTH, SOUTH, EAST, WEST = 342.5, 162.5, 72.5, 252.5
B = 9      # the terrace: level of the court


def draw(h):
    s = h.site(72.5, 40.20879167, -8.42549444)
    p = []

    def block(a0, a1, o0, o1, top, low=0, roof=0, shape='', way=None):
        q = h.part(s.box(a0, a1, o0, o1), low, B + top, roof, shape)
        q[5] = way
        p.append(q)

    # The terrace under everything, and the lower one in front of the glass box
    base = [(-18.9, -12.2), (-15.1, -12.3), (-15.4, -37.5), (-17.8, -37.4), (-18.3, -58.2), (14.8, -59.6), (45.7, -60.9), (47.2, -15.4),
            (24.7, -14.7), (24.6, -.6), (21.8, -.6), (21.6, 6), (-18, 7.3)]
    p.append(h.part(s.ring(base), 0, B))
    low = [(-39.9, -28.8), (-31.6, -52.4), (-31.8, -57.7), (-18.3, -58.2), (-17.8, -37.4), (-21.2, -37.1), (-20.8, -22.6)]
    p.append(h.part(s.ring(low), 0, B - 1))
    # The glass box
    block(-31.3, -21, -57.8, -37.1, 9.6, B - 1)
    block(-21, -15.1, -55, -40, 6, B - 1)
    # The grey block in two lengths, the strip on the north street, the wall beside the church
    block(-15.1, 30, -54.2, -39.4, 17)
    block(31, 43.7, -55, -38.2, 17)
    block(-18, 44.5, -59.6, -54.6, 7)
    block(43.7, 46.3, -60.4, -38.3, 12.5)
    # The north range, its roof rising to the grey block
    block(-12, 28.4, -39.4, -31.3, 11, 0, 2.2, 'skillion', SOUTH)
    # The east range, with the gate
    block(21, 28.4, -39, -15, 11.8, 0, 2.8, 'gabled', EAST)
    block(17.5, 24.7, -15.2, -1, 11.4, 0, 2.4, 'gabled', EAST)
    block(13.5, 21, -31.3, -8, 1.4)
    # The south wing and its stub towards the court
    block(-14.6, 23, -7.2, 7, 12.4, 0, 3.2, 'hipped')
    block(-11.5, -1, -11, 0, 11.6, 0, 2.6, 'gabled', EAST)
    # The loggia: two rows of columns, gallery, roof
    for i in range(9):
        o = -36.6 + i * 3.2
        for a in (-12.4, -8):
            p.append(h.part(s.circle(a, o, .38, 8), B, B + 4.6))
            p.append(h.part(s.circle(a, o, .24, 8), B + 6.4, B + 8.4))
    p.append(h.part(s.box(-12.9, -7.5, -37.5, -10), B + 4.6, B + 5.5))
    for a in (-12.8, -8):
        p.append(h.part(s.box(a, a + .4, -37.5, -10), B + 5.5, B + 6.4))
    q = h.part(s.box(-13.3, -7, -37.8, -9.5), B + 8.4, B + 10.2, 1.4, 'gabled')
    q[5] = EAST
    p.append(q)
    # The church: nave, side chapels, front with two turrets and a gable
    block(33.5, 46.7, -38.2, -17, 16)
    block(34.3, 45.8, -37.4, -17, 20, 0, 3.2, 'gabled', EAST)
    block(28.4, 33.5, -37, -17, 8)
    block(28.6, 47.2, -18, -15.2, 16)
    for a in (28.7, 43.6):
        block(a, a + 3.5, -18.6, -15.2, 19.6)
        block(a - .2, a + 3.7, -18.8, -15, 22, B + 19.6, 2.4, 'pyramidal')
    block(33, 43, -17, -15.4, 18)
    block(35.5, 40.5, -17, -15.4, 20.5)

    o = low[:4] + [(14.8, -59.6), (45.7, -60.9), (47.2, -15.4), (24.7, -14.7), (24.6, -.6), (21.8, -.6), (21.6, 6), (-18, 7.3), (-18.9, -12.2),
                   (-15.1, -12.3), (-15.4, -37.5), (-17.8, -37.4)] + low[5:]
    # The loggia on its terrace, the grey block to its left, the wing to its right.
    mark = ['###........',
            '###........',
            '###########',
            '#.#.#.#.###',
            '#######.#.#',
            '#.#.#.#.###',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '###########']
    return {'o': [s.ring(o)], 'p': p, 'v': 45, 'g': mark}
