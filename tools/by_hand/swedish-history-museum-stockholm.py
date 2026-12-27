"""Historiska museet, the Swedish History Museum, Narvavagen, Stockholm (Bengt Romare and Georg Scherman, second in a
competition of 1930, design developed to 1940; opened 1943).

Four plain ranges of yellow render, like a fortress, round one long courtyard, 94.5 by 54.7 m. The entrance front, a
nearly blank wall with a bronze door, faces Narvavagen to the east-southeast. A square tower with a pyramid roof stands
at the northwest end of the Linnegatan side. A low arcade with a terrace on its roof runs along that side of the court.

Sources: OpenStreetMap relation 93398 and its nine parts: the plan, and heights that the photographs bear out (ranges
19.5 m with a 2.5 m roof, tower 30 m with a 4.5 m roof, arcade 7.5 m); Flickr photographs 6741530343 and 6741529147 (the
entrance front) and 55215977909 (the courtyard, arcade and tower); an aerial view (Esri World Imagery). Against people
at the entrance the wall measures about 17.5 m to the eaves. Architects and dates: historiska.se, aviewoncities.com.
Changed from OpenStreetMap: each range has its own two roof slopes, meeting at the corners. Estimated: the entrance
steps and exactly where the door stands in its front.

The old barracks to the south, joined to it, hold offices (and once the coin cabinet) and are not drawn.

`along` runs from the tower corner down the Linnegatan side to the entrance front (bearing 111.9); `out` runs
south-southwest across the courtyard.
"""


def draw(h):
    D = 111.9
    s = h.site(D, 59.3352331, 18.0895556)     # the tower corner
    part = h.part

    def slope(pts, down):
        q = part(s.ring(pts), 0, 19.5, 2.5, 'skillion')
        q[5] = down % 360
        return q

    A, B = 94.5, 54.7
    c0, c1, c2, c3 = 11.5, 83.3, 11.6, 40.4       # the courtyard's walls
    r0, r1, r2, r3 = 5.75, 88.9, 5.8, 47.5        # the ridges
    p = [
        slope([(0, 0), (A, 0), (r1, r2), (r0, r2)], D - 90), slope([(r0, r2), (r1, r2), (c1, c2), (c0, c2)], D + 90),
        slope([(A, 0), (A, B), (r1, r3), (r1, r2)], D), slope([(r1, r2), (r1, r3), (c1, c3), (c1, c2)], D + 180),
        slope([(A, B), (0, B), (r0, r3), (r1, r3)], D + 90), slope([(r1, r3), (r0, r3), (c0, c3), (c1, c3)], D - 90),
        slope([(0, B), (0, 0), (r0, r2), (r0, r3)], D + 180), slope([(r0, r3), (r0, r2), (c0, c2), (c0, c3)], D),
        # The tower, with its pyramid and the gilt ball.
        part(s.box(0, 11.4, 0, 11.7), 0, 30.0, 4.5, 'pyramidal'),
        part(s.circle(5.7, 5.85, 0.6, 10), 29.4, 31.0),
        # The arcade with the terrace, and the stair down from it at the tower end.
        part(s.box(c0, c1, c2, 15.9), 0, 7.5),
        part(s.box(11.5, 17.9, 15.9, 20.1), 0, 7.5),
    ]
    q = part(s.box(17.9, 26.4, 15.9, 20.1), 0, 7.5, 7.0, 'skillion')
    q[5] = D
    p.append(q)
    # The entrance steps and the stone frame of the bronze door.
    p.append(part(s.box(A, A + 5, 15, 27), 0, 1.4))
    p.append(part(s.box(A, A + 0.6, 19, 22.5), 1.4, 6.4))
    outline = s.box(0, A, 0, B)
    # Its mark: the blank wall with its few tall windows and the door, the tower behind.
    mark = ['.........#.',
            '........###',
            '.......####',
            '.......####',
            '###########',
            '#.##.##.###',
            '#.##.##.###',
            '###########',
            '#####.#####',
            '#####.#####']
    # From Narvavagen, a little south of square on, so that the courtyard opens and the tower stands behind.
    return {'o': [outline], 'p': p, 'v': 305, 'g': mark}
