"""Altes Stadttheater, Eichstaett: the bishop's tithe barn (Huttenstadel) built from 1545 to plans by the episcopal builder Erhard
Reich, a theatre since 1938, rebuilt from 1985 and opened in 1988 as the town's house for culture, meetings and cinema.

One long four-storey block between two plain gables, under a steep tiled roof that flares at the eaves. A polygonal stair
turret stands in the middle of the west side; on the east side a narrow glazed stair hall of the rebuilding leans on the wall.

Measured: outline and roof lines (Bavaria's open 20 cm surface model and the aerial of the same survey): 64.7 m long, 16.7 m
deep, eaves 11.6 m, ridge 24.7, turret 16.4, glass hall 7.0 falling to 5.8. Seen in photographs: both gables, the east side,
the glass hall. Estimated: the turret's plan and the slope of its roof (seen only from above), the glass hall's depth.
The ground is about 1.5 m higher on the west side; heights are from the east. Left out: the three ventilator boxes on the ridge
and the small canopy at the south gable.

`along` runs north-north-east with the ridge (bearing 15.5), `out` runs east-south-east to Leonrodplatz.
"""


def draw(h):
    B = 15.5
    s = h.site(B, 48.891016, 11.184002)
    b, r, part = s.box, s.ring, h.part

    def lean(pts, base, low, top, fall):
        q = part(r(pts), base, top, top - low, 'skillion')
        q[5] = round(fall % 360, 1)
        return q

    a0, a1 = -38.5, 26.2
    p = [part(b(a0, a1, -11.6, 5.1), 0, 11.6),                                                # the walls
         lean([(a0, -11.9), (a1, -11.9), (a1, -9.45), (a0, -9.45)], 11.6, 11.6, 14.3, B - 90),   # the flared eaves
         lean([(a0, 5.2), (a1, 5.2), (a1, 2.75), (a0, 2.75)], 11.6, 11.6, 14.3, B + 90),
         part(b(a0, a1, -9.45, 2.75), 11.6, 24.7, 10.4, 'gabled'),                               # the steep roof
         part(r([(-6.8, -11), (-6.8, -12.6), (-5.7, -13.9), (-3.9, -13.9), (-2.8, -12.6), (-2.8, -11)]), 0, 15.0),     # the turret
         lean([(-6.8, -9.4), (-6.8, -12.6), (-5.7, -13.9), (-3.9, -13.9), (-2.8, -12.6), (-2.8, -9.4)], 15.0, 15.0, 16.4, B - 90),
         lean([(2, 5.1), (21, 5.1), (21, 7.6), (2, 7.6)], 0, 5.8, 7.0, B)]                       # the glass stair hall
    o = [r([(a0, -11.6), (-6.8, -11.6), (-6.8, -12.6), (-5.7, -13.9), (-3.9, -13.9), (-2.8, -12.6), (-2.8, -11.6), (a1, -11.6), (a1, 5.1),
            (21, 5.1), (21, 7.6), (2, 7.6), (2, 5.1), (a0, 5.1)])]
    # Its mark: the tall plain gable with rows of small windows.
    mark = ['.....#.....',
            '....###....',
            '....#.#....',
            '...#####...',
            '...#####...',
            '..##.#.##..',
            '..#######..',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.']
    # From the square, with the south gable and the long east side.
    return {'o': o, 'p': p, 'v': 335, 'g': mark}
