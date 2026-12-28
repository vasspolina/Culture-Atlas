"""Museu Nacional Grao Vasco, Viseu: the Paco dos Tres Escaloes, the granite block beside the cathedral.

A plain three-storey granite house with a straight wall top on the cathedral square, ranges round a small court, and a long wing running
east behind the cathedral cloister. The low dark metal roofs barely show above the walls.
Plan: OpenStreetMap's outline and court; it agrees with a camera fitted to a photograph from the square. Roof lines are off the aerial (Esri).
Height: wall top 12.5 m, from that photograph (12 m) and from a square-on view of the front against its 26 m (12.6 m).
Estimated: roofs 1.2 m above the walls; the east wing is taken at the same height, seen only from above. The ground falls about 1.5 m or more
along the west and north sides and is drawn level. Left out: the two corner obelisks, the gargoyles, the frame of the door, the cathedral.
`along` runs south-east with the front (bearing 118), `out` runs south-west to the square, from the pin the drawing was measured from.
"""


def draw(h):
    s = h.site(118, 40.66015278, -7.91102778)
    p = []
    E, R = 12.5, 13.7
    ALONG, ACROSS = 118, 208

    def wing(a0, a1, o0, o1, way):
        p.append(h.part(s.box(a0, a1, o0, o1), 0, E))
        q = h.part(s.box(a0 + .7, a1 - .7, o0 + .7, o1 - .7), E - .4, R, 1.6, 'hipped')
        q[5] = way
        p.append(q)

    out = [(-10.2, 14.1), (-10.4, -17.7), (51, -18), (59.3, -10.3), (59.4, -1.6), (37.4, -2.1), (37.1, -6), (20.8, -5.9), (21.2, 14)]
    # The front on the square and the west side
    wing(-10.2, 21.2, 8.3, 14.1, ACROSS)
    wing(-10.4, -3.5, -17.7, 14.1, ALONG)
    # Between the court and the cloister garden
    wing(5.9, 20.9, -17.7, 14, ALONG)
    # The long north range and its east end
    wing(-10.4, 50.5, -17.9, -5.9, ACROSS)
    p.append(h.part(s.ring([(37.4, -12), (50.5, -17.9), (59.3, -10.3), (59.4, -1.6), (37.4, -2.1)]), 0, E))
    p.append(h.part(s.box(38, 58.5, -10, -2.4), E - .4, R, 1.6, 'hipped'))

    court = s.box(-3.5, 5.9, -5.9, 8.3)
    # The straight front: three rows of windows, the door left of the middle.
    mark = ['###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#..##.#.#',
            '###..####.#',
            '###..####.#']
    return {'o': [s.ring(out), court], 'p': p, 'v': 62, 'g': mark}
