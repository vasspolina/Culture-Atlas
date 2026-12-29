"""Henry Moore Studios & Gardens, Perry Green: the three buildings visitors know in Henry Moore's sculpture grounds. The Sheep
Field Barn, his steel farm shed turned gallery, one bay longer and with a long lean-to since its rebuilding by DSDHA (reopened
1 April 2026); the visitor centre, a flat-roofed glass building round two old white houses with a raised wing; and Hoglands,
the gabled farmhouse where Moore lived, with the low studio beside it.

Measured: visitor centre, Hoglands and the studio, plan and heights, from the Environment Agency's open 1 m laser survey (moved
2 m east, 0.7 m north, the shift found on the mapped buildings here and at three other places that day; OpenStreetMap's outline
of the visitor centre lies about 3 m too far south-east). Of the barn the survey has the old shed, which gives its ridge and east
eave. The new roof is read off the architects' north-east elevation, scaled by the old shed; it gives the same ridge and eave.
The new plan is from a 2025-26 aerial. Each building stands on its own ground: the barn's is 71.2 m above sea level, the
visitor centre's 76.2, Hoglands' 75.1; the drawing is level.
Estimated: the eaves of Hoglands and of the white houses, the curve under the raised wing (drawn as one slope).
Left out: sculptures, chimneys, dormers, rooflights; the Aisled Barn, the small studios by the barn and the archive, whose
outsides no photograph found shows clearly or which visitors do not enter.

Two frames: `along` runs south-east in both (bearing 133.6 at the barn, 138 at the houses), `out` south-west, in metres.
"""


def draw(h):
    a, s = h.site(133.6, 51.83627, .08316), h.site(138, 51.83708, .08588)
    part, box, ring = h.part, s.box, s.ring

    def across(r, base, top, roof):                         # a gable whose ridge runs along `out`
        return [[r], base, top, roof, 'gabled', 228, 0]
    barn, lean = a.box(.7, 6.9, -18, 14.5), a.box(-16, .7, -18, 14.5)
    body = a.box(-14.2, .7, -18, 14.5)
    centre = ring([(-31.5, -5.2), (-26.3, -5.2), (-26.3, -7.8), (-20, -7.8), (-20, -13.8), (7, -13.8), (7, 7.3), (-30, 7.3)])
    wing = ring([(-26.5, 4.5), (-40.6, 13), (-44, 7.4), (-29.9, -1.1)])
    curve = ring([(-29.9, -1.1), (-44, 7.4), (-45.8, 4.4), (-31.7, -4.1)])
    studio = ring([(19.5, -38.5), (29.7, -26.5), (25.8, -23.8), (15.5, -35.8)])
    p = [
        # Sheep Field Barn: short slope to the east, long one over the lean-to, which overhangs its posts
        [[barn], 0, 6.8, 1.4, 'skillion', 133.6, 0],
        part(body, 0, 2.6),
        [[lean], 2.6, 6.8, 4.2, 'skillion', 313.6, 0],
        # visitor centre
        part(centre, 0, 3.4),
        part(box(-10.2, 2, -10.8, -2.8), 0, 8, 2.8, 'gabled'),
        part(box(-26.3, -12.3, -6.9, .2), 0, 6.7, 1.9, 'gabled'),
        part(wing, 0, 6.2),
        [[curve], 0, 6.2, 2.8, 'skillion', 17, 0],
        # Hoglands
        across(box(29, 35.3, -20, -10.5), 0, 8.4, 3.6),
        across(box(28.3, 33.7, -10.5, -2.4), 0, 6.5, 1.9),
        part(box(35.3, 45.8, -20.2, -14.4), 0, 6.2, 3, 'gabled'),
        across(box(36.6, 39.6, -14.4, -9.2), 0, 3.5, .8),
        part(studio, 0, 4.1, 1.1, 'gabled'),
    ]
    o = [a.box(-14.2, 6.9, -18, 14.5),
         ring([(-31.7, -4.1), (-26.3, -5.2), (-26.3, -7.8), (-20, -7.8), (-20, -13.8), (7, -13.8), (7, 7.3), (-30, 7.3), (-40.6, 13), (-45.8, 4.4)]),
         ring([(29, -20), (45.8, -20.2), (45.8, -14.4), (39.6, -14.4), (39.6, -9.2), (36.6, -9.2), (36.6, -14.4), (35.3, -14.4), (35.3, -10.5),
               (33.7, -10.5), (33.7, -2.4), (28.3, -2.4), (28.3, -10.5), (29, -10.5)]),
         studio]
    # The barn's entrance gable: ridge near the left, the long roof running down to the posts on the right.
    mark = ['..##.......',
            '#####......',
            '#######....',
            '#########..',
            '#..########',
            '#..#######.',
            '#..#..#.#..',
            '#..####.#..']
    return {'o': o, 'p': p, 'v': 228, 'g': mark}
