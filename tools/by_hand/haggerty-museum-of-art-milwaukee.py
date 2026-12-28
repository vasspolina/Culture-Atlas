"""Patrick and Beatrice Haggerty Museum of Art, Marquette University, Milwaukee, opened in November 1984. Begun by O'Neil Ford
and finished under David Kahler (Ford, Powell & Carson with Kahler Slater; Marquette Today, 2026).

A long brick box with a steep metal roof down its middle, like a square bar set on edge. On both long sides the wall is cut into
gable-like teeth: between them three metal valleys fall outward and widen towards the middle roof.

Measured, from the USGS laser scan of 2017 (USGS_LPC_WI_SEWRPC_2017_LAS_2019), in metres above the lawn at the south-west corner
(the entrance terrace on the west is 1.7 higher, the service yard on the south-east 5 lower): ridge 14.2, its foot 10.2, parapet
of the north part 10.4 and roof behind it 9.9, tops of the teeth 10.2, valleys 6.4 at the wall and 9.9 at the middle roof, their
spacing (8 m), the service block on the south 3.4. Outline from OpenStreetMap (way 33408061), which the aerial confirms.
The number of steps is estimated. Left out: the glass of the roof's square ends, which reaches down into the end walls, windows, letters, spouts, roof domes,
garden walls and sculpture. Seen in photographs: all sides but the east, which the scan shows to be the same as the west.

`along` runs east (bearing 90), `out` runs south.
"""


def draw(h):
    s = h.site(90, 43.036921, -87.92778)
    part, box = h.part, s.box
    W, E, N, S = -12.2, 8.9, -26.2, 7.8
    w, e = -5.6, 2.4           # feet of the middle roof
    top, low, inner = 10.2, 6.4, 9.9

    def lean(pts, lo, hi, down):
        q = part(s.ring(pts), 0, hi, round(hi - lo, 2), 'skillion')
        q[5] = down
        return q

    p = [part(box(w, e, N, S), 0, 14.2, 4, 'gabled')]
    valleys = (-12.6, -4.6, 3.4)
    r = 3.5                    # half the width of a valley at the middle roof
    for wall, foot, down in ((W, w, 270), (E, e, 90)):
        a, b = min(wall, foot), max(wall, foot)
        # The north part, flat behind a parapet.
        t = .4
        p.append(part(box(a, b, N, -17.4), 0, inner))
        x = (wall, wall + t) if wall < foot else (wall - t, wall)
        p.append(part(box(*x, N, -17.4), inner, 10.4))
        p.append(part(box(a, b, N, N + t), inner, 10.4))
        p.append(part(box(a, b, -17.4, valleys[0] - r), 0, 10.4))
        # The flat tops of the teeth, then the three slopes of each valley.
        for o0, o1 in ((valleys[0] + r, valleys[1] - r), (valleys[1] + r, valleys[2] - r), (valleys[2] + r, S)):
            p.append(part(box(a, b, o0, o1), 0, top if o1 < S else 10.4))
        for v in valleys:
            p.append(lean([(wall, v), (foot, v - r), (wall, v - r)], low, top, 180))
            p.append(lean([(wall, v), (foot, v + r), (wall, v + r)], low, top, 0))
            p.append(lean([(wall, v), (foot, v - r), (foot, v + r)], low, inner, down))
    p.append(part(box(-5.5, 2.1, 15.1, 23.2), 0, 3.4))        # service block
    # The entrance terrace and the steps up to it from the west.
    p.append(part(s.ring([(-19.3, -18), (W, -18), (W, -9), (-15.4, -9), (-15.4, -1.4), (-19.3, -1.4)]), 0, 1.65))
    p.append(part(box(-22.4, -19.3, -4.4, -1.4), 0, 1.65))
    p.append(part(box(-23.8, -22.4, -4.4, -1.4), 0, 1.1))
    p.append(part(box(-25.2, -23.8, -4.4, -1.4), 0, .55))
    # The end wall with the roof set on its corner, and the teeth.
    mark = ['.....#.....',
            '....#.#....',
            '...#...#...',
            '####...####',
            '#...#.#...#',
            '#....#....#',
            '#.........#',
            '#.........#',
            '###########']
    return {'o': [box(W, E, N, S), box(-5.5, 2.1, 15.1, 23.2)], 'p': p, 'v': 55, 'g': mark}
