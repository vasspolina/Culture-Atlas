"""Trinity Theatre, Church Road, Tunbridge Wells: the former Holy Trinity Church, by Decimus Burton, 1827-9, Grade II*
(Historic England's list entry), an arts centre since the early 1980s.

A broad Gothic stone box under one low slate roof, with battlements along both sides and buttresses between the windows.
At the west a square tower stands half inside the front between two lower lobbies; at the east a shallow chancel bay
stands between two small low rooms.

Sources: photographs from the south, south-west and south-east and an oblique aerial from the north (stock, tourism, press,
Webb Aviation), Esri aerial, OpenStreetMap's outline (which leaves out the tower and lobbies), Environment Agency 1 m lidar.
Measured: ridge 15.8 m, sides 11.6, tower 25 to its roof, lobbies 8 to 10, east rooms 4.5, and the plan of each roof. The
lidar lies about 1.5 m west of the map here; the drawing is set between the two. Estimated: battlement height, the size
and spacing of the buttresses. The four corner spikes of the tower (about 3 m) are left out, as ornament.

Frame: h.site(95): `along` runs east, `out` south to Church Road, in metres.
"""


def draw(h):
    s = h.site(95, 51.1328, 0.262179)
    P, b = h.part, s.box

    def lean(ring, base, eave, top, faces):
        q = P(ring, base, top, round(top - eave, 2), 'skillion')
        q[5] = faces
        return q

    roof = P(b(-10.9, 16.1, -10.6, 10.6), 0, 15.8, 4.4, 'gabled')
    roof[5] = 5                                           # falls north and south
    p = [roof, P(b(16.1, 19.5, -5.7, 5.7), 0, 13.6)]
    chancel = P(b(16.1, 19.5, -5.7, 5.7), 13.6, 15.8, 2.2, 'gabled')
    chancel[5] = 5
    p.append(chancel)
    for q in (-1, 1):
        y = lambda o0, o1: sorted((q * o0, q * o1))
        p.append(P(b(-10.9, 16.1, *y(10.6, 11.2)), 0, 12.3))                               # side wall and battlement
        for i in range(6):
            a = -10.4 + i * 5.2
            p.append(P(b(a - .45, a + .45, *y(11.2, 12.1)), 0, 9.5))
        p.append(lean(b(-16.2, -10.9, *y(3, 9.6)), 0, 8.2, 10, 275))                         # west lobbies
    p += [P(b(16.1, 21, -11, -5.7), 0, 4.5), P(b(16.1, 19, 5.7, 9.6), 0, 4.5),               # low rooms at the east end
          P(b(-16.2, -10, -3.1, 3.1), 0, 24.9)]
    for a0, a1, o0, o1 in ((-16.2, -10, -3.1, -2.7), (-16.2, -10, 2.7, 3.1), (-16.2, -15.8, -2.7, 2.7), (-10.4, -10, -2.7, 2.7)):
        p.append(P(b(a0, a1, o0, o1), 24.9, 25.8))                                          # tower parapet
    for o in (-3.6, 2.4):
        p.append(P(b(-17, -15.2, o, o + 1.2), 0, 15.5))                                     # tower buttresses
    o = [(-16.2, -9.6), (-10.9, -9.6), (-10.9, -12.1), (16.1, -12.1), (16.1, -11), (21, -11), (21, -5.7), (19.5, -5.7), (19.5, 5.7), (19, 5.7), (19, 9.6), (16.1, 9.6),
         (16.1, 12.1), (-10.9, 12.1), (-10.9, 9.6), (-16.2, 9.6), (-16.2, 3.6), (-17, 3.6), (-17, -3.6), (-16.2, -3.6)]
    return {'o': [s.ring(o)], 'p': p, 'v': 48, 'g': [
        '.####......',
        '.####......',
        '.#..#......',
        '.####......',
        '.####.#.#.#',
        '.##########',
        '###########',
        '###.##.##.#',
        '#.#.##.##.#',
        '#.#.##.##.#',
        '###########']}
