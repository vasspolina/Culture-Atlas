"""National War Museum, Fort St Elmo, Valletta: the upper fort, which the museum fills. A star of high stone ramparts holds a parade ground sunk behind
them, with arcaded barracks on two sides, St Anne's chapel over the entrance side, and at the north a cavalier whose top slopes down to the sea.

Plan: the Maltese government's building outlines (read from EUBUCCO) for the houses, the ramparts from the Esri aerial and from two air pictures: a view of
a photogrammetric model of the fort (fab.com) from the south-east and a photograph (alamy 2GN8X71) from the north-west.
Heights are above the road at the foot of the entrance side. The cameras of both pictures were worked out from the roofs on the plan. The first gave
17.2 and 17.3 m for the two rear barracks with no height put in, where the government's set has 17.2 and 17.5; the second fitted the same roofs to
within 5 pixels. Read in this way: parade 5.8, entrance rampart 10.9, barracks on the parade 13.1 and 13.6, chapel 17, cavalier 17 falling to 8 m.
Estimated: the west and south platforms, 13.8 m, from the foot of the houses on them (13.6 to 14.7), and the north-west one, 12.5 m; rampart
corners there to about 3 m. The town side and the ditch lie at other levels than the road, which the drawing does not show.
Left out: the lower fort by the sea with its casemates, Abercrombie's bastion, the houses in the ditch, the guardroom and ticket hut on the
road, the lookout and kiosks on the cavalier, parapets and sentry boxes.

`along` runs east, `out` south, from a point in the parade ground.
"""


def draw(h):
    s = h.site(90, 35.9021, 14.5185)
    r, part = s.ring, h.part
    nw, w, tip, ne, se, sw = (-17, -37), (-29, 26), (-64, 69), (83.4, 5.1), (67, -23.5), (36.4, -24)
    cw, ntip, nee, bend = (12, -48), (49, -83), (65, -80), (67.9, -50)
    gate, stip = (38, 53), (25.5, 111)
    floor = [(-9.5, -7.3), (-12, -13), (-10, -23), (-4, -24), (2.6, -37.7), (6, -36), cw, sw, se, (68, 0), (58.5, 4), (54.4, 18.4), (34.6, 38.2), (30, 46), (22.4, 48.7), (-13.3, 34.7)]
    slope = part(r([cw, (66.7, -27.5), bend, nee, ntip]), 8, 16.6, 8.4, 'skillion')
    slope[5] = 17
    p = [part(r(floor), 0, 5.8),
         # ramparts and platforms
         part(r([gate, ne, se, (64, -21.5), (67, 0), (58.5, 4), (54.4, 18.4), (34.6, 38.2), (30, 46), (22.4, 48.7), (22.9, 60), (38.5, 66)]), 0, 10.9),
         part(r([(-13.3, 34.7), (22.4, 48.7), (22.9, 60), (38.5, 66), (38, 76), (35, 93), stip, (3, 71), (10, 63), (4, 57.5), (-8, 55.5), (-14, 50), (-17, 56), (-22, 61), tip, w, (-22.6, -8), (-10.4, -8), (-9.6, 25.7)]), 0, 13.8),
         part(r([nw, cw, (6, -36), (2.6, -37.7), (-4, -24), (-10, -23), (-12, -13), (-10.4, -8), (-22.6, -8)]), 0, 12.5),
         # the cavalier
         part(r([cw, (66.7, -27.5), bend, nee, ntip]), 0, 8), slope,
         part(r([cw, sw, se, (66.7, -27.5)]), 0, 16.6),
         # barracks and houses round the parade
         part(r([(5.5, -21.3), (57.8, 0), (53.4, 11.1), (1.7, -10.2)]), 5.8, 13.6),
         part(r([(-9.5, -7.3), (.2, -5.8), (-2.7, 19.3), (30.7, 33.4), (28, 41.6), (-9.6, 25.7)]), 5.8, 13.1),
         part(r([(-9.6, 25.7), (25.3, 40.5), (22.4, 48.7), (-13.3, 34.7)]), 5.8, 17.3),
         part(r([(-11.9, 38.7), (22.9, 53.2), (20.5, 59.5), (-14.3, 45)]), 13.8, 17.2),
         part(r([(2.6, -37.7), (6, -35.3), (.7, -22.7), (-4.1, -24.2)]), 5.8, 13),
         part(r([(-9.9, -22.7), (-2.2, -20.8), (-3.7, -11.6), (-11.9, -12.6)]), 5.8, 11.9),
         part(r([(-20.1, -20.8), (-12.8, -19.8), (-15.3, .5), (-18.2, 21.3), (-24.9, 20.3), (-22.5, 0)]), 12.5, 16.6),
         part(r([(23.9, 65.8), (30.7, 64.8), (26.8, 93.4), (20, 92.4)]), 13.8, 18.5), part(r([(29.7, 71.6), (36.5, 72.6), (33.6, 91.4), (27, 90.4)]), 13.8, 16.8),
         # chapel over the entrance side, with lower houses to left and right
         part(r([(52.6, 37.4), (59.7, 29.6), (49.3, 20.5), (42, 29)]), 5.8, 17), part(r([(44.6, 45.9), (52.6, 37.4), (42, 29), (34.8, 38.4)]), 5.8, 15.5),
         part(r([(59.7, 29.6), (63, 26.4), (54.4, 18.4), (51, 22)]), 5.8, 15.5)]
    o = [nw, cw, ntip, nee, bend, se, ne, gate, (38, 76), (35, 93), stip, (3, 71), (10, 63), (4, 57.5), (-8, 55.5), (-14, 50), (-17, 56), (-22, 61), tip, w]
    return {'o': [r(o)], 'p': p, 'v': 305,
            'g': ['....###....',
                  '....#.#....',
                  '..#####.###',
                  '..#...#####',
                  '###########',
                  '###########',
                  '#####.#####',
                  '####...####',
                  '####...####']}
