"""Forum am Schlosspark, Ludwigsburg (Stuttgarter Straße 33): theatre and concert hall, opened in 1988. A glazed
foyer swings in an S around two halls, with the dark rounded stage tower behind.

`along` runs north, `out` runs east, towards the square. Zero is the square in front (the ground to the south lies 3.4 m
higher, so the south wing shows less of its height there than it does here).

Measured: the state's 1 m laser survey and true aerial (LGL Baden-Wuerttemberg), every roof taken as an absolute level
less the one level of the square; all the roofs are flat. Foyer 8.3, 10.05 and 11.75 m, small hall 12.9 m, large hall
18.25 m, stage tower 26.4 m with a low box to 26.95 m. Outline: OpenStreetMap, checked against the survey.
Read from photographs (visit.ludwigsburg.de, rps.baden-wuerttemberg.de, forum.ludwigsburg.de): the rounding of the tower
and the open passage under the north end (3.5 m high). Estimated: how deep that passage runs (7 m)."""


def draw(h):
    s = h.site(0, 48.89269, 9.19522)
    def P(pts, top, base=0):
        return h.part(s.ring(pts), base, top)
    front = [(48.5, -26.5), (44.0, -25.3), (39.7, -23.6), (35.5, -21.2), (31.6, -18.2), (28.4, -15.3), (25.7, -12.2), (21.7, -5.6), (18.9, 0.3),
             (17.5, 8.0), (15.7, 14.7), (13.8, 19.3), (11.2, 23.4), (6.3, 29.3), (-0.5, 34.6), (-5.3, 36.9), (-10.4, 38.7), (-14.0, 39.7),
             (-18.2, 40.8), (-26.4, 44.6), (-33.2, 49.0), (-40.1, 54.3), (-43.3, 58.1), (-45.5, 61.5)]
    k = [front.index(q) for q in ((39.7, -23.6), (18.9, 0.3), (-14.0, 39.7))]
    small = [(10, 0.3), (11, -4), (13, -9), (15.5, -14), (18, -18.5), (21.5, -22.5), (24.5, -26), (25, -34.2)]      # small hall's curved wall
    inner = [(9.3, 0.3), (7.7, 7), (4.3, 14), (0, 18.5), (-5, 22.7), (-10, 25.6), (-14, 27.2)]                     # back of the middle roof
    large = [(-16.4, 29), (-20, 29.6), (-25, 31), (-30, 33.5), (-35, 37), (-40, 40.7), (-45, 44.5), (-49, 47.8), (-55.5, 48)]
    p = [
        P([(41.5, -35.1)] + [(41.5, -24.3)] + front[k[0]:k[1] + 1] + small, 8.3),                                   # north foyer
        P([(41.5, -35.1), (48.5, -35.2), (48.5, -26.5), (44, -25.3), (41.5, -24.3)], 8.3, 3.5),                     # its end, over the passage
        P([(47.1, -35.2), (48.5, -35.2), (48.5, -33.8), (47.1, -33.8)], 3.5),
        P([(47.1, -27.5), (48.5, -27.9), (48.5, -26.5), (47.1, -26.1)], 3.5),
        P(front[k[1]:k[2] + 1] + inner[::-1], 10.05),                                                              # middle foyer
        P(inner + [(-16.4, 27.2), (-16.4, 0.3)], 8.25),                                                            # low roof behind it
        P([(-14, 29)] + front[k[2]:] + [(-55.3, 61.5)] + large[::-1], 11.75),                                      # south foyer
        P([(-14, 27.2), (-14, 29), (-16.4, 29), (-16.4, 27.2)], 11.75),
        P([(13.6, 19.6), (13.5, 24), (12.3, 31), (9.5, 35), (5.5, 38), (1, 40.5), (-5, 41), (-9.5, 38.4), (-5.3, 36.9), (-0.5, 34.6),
           (6.3, 29.3), (11.2, 23.4)], 3.55),                                                                      # the terrace on the square
        P([(-10.5, 0.3), (-10.5, -33.8)] + [(25, -34.2)] + small[::-1][1:], 12.9),                                 # small hall
        P([(-64, -32.8), (-10.5, -33.8), (-10.5, 0.3), (-25, 0.3), (-25, -12.5), (-50, -12.5), (-50, -21), (-64, -21)], 15.2),
        P([(-64, -21), (-50, -21), (-50, -12.5), (-64, -12.5)], 13.2),
        P([(-63.5, -12.5), (-60.5, -12.5), (-60.5, 1.8), (-63.2, 1.8)], 11.95),
        P([(-60.5, -12.5), (-49, -12.5), (-25, -15), (-19.7, -15), (-19.7, -9), (-16.4, -9)] + large + [(-55.7, 1.8), (-60.5, 1.8)], 18.25),   # large hall
    ]
    tower = [(-49.3, -20.8), (-23, -20.8), (-23, 5.8), (-49.3, 5.8)]
    mid, rim = s.inset(tower, 1.2), s.inset(tower, 4.4)                         # its rounded sides, as two slopes
    p += [P(tower, 21.6, 15.2), P(mid, 24.4, 21.6), P(rim, 26.4, 24.4)]
    for lower, upper, z, t in ((tower, mid, 21.6, 24.4), (mid, rim, 24.4, 26.4)):
        for i in range(4):
            j = (i + 1) % 4
            p.append(s.slope((lower[i], lower[j]), (upper[i], upper[j]), z, t))
    p.append(P([(-41, -12.5), (-32.5, -12.5), (-32.5, -4), (-41, -4)], 26.95, 26.4))
    o = s.ring([(-64, -32.8), (48.5, -35.2)] + front + [(-55.3, 61.5), (-55.8, 1.8), (-63.2, 1.8)])
    return {'o': [o], 'p': p, 'v': 250,
            'g': ['...........',
                  '..####.....',
                  '..####.....',
                  '#######....',
                  '#######....',
                  '#########..',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########']}
