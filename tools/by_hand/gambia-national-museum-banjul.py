"""Gambia National Museum, Independence Drive, Banjul, in the former Bathurst Club.

A single-storey plastered house under green metal roofs: a wide gable with a lean-to porch and a tiled stair facing the
garden, a cross wing behind it, a low lean-to on the north-east side and a long low wing running to the street.
Seen: the entrance gable (my-gambia.com, Flickr), the doorway (mainlymuseums.com) and Esri World Imagery from above.
OpenStreetMap puts the museum's name on the big shed behind it, about 40 m north-east; the photographs show it is this
green-roofed house, so the outline here is measured on the imagery.
Measured: the plan, except the porch and the garden end of the gable, which trees hide.
Estimated: heights, scaled from the front door: gable ridge 8 m, eaves 4.4 m; the cross wing and street wing are guesses.
The long green-roofed building beside it in the same yard is left out: nothing seen says it holds the museum.
`along` runs from the entrance gable to the back (south-east), `out` towards the street (south-west).
"""


def draw(h):
    s = h.site(125, 13.4556, -16.5759)
    p = []

    def box(a0, a1, o0, o1, z0, z1, roof=0, shape='', fall=None):
        p.append([[s.box(a0, a1, o0, o1)], z0, z1, roof, shape, fall, 0])

    box(-12.6, 3.5, -7.2, 3.8, 0, 8, 3.6, 'gabled')              # the entrance house, its gable to the garden
    box(1.2, 10.5, -9.7, 4.8, 0, 7.4, 3, 'hipped')               # the cross wing
    box(-5.3, 1.2, -10.6, -7.2, 0, 4.2, .9, 'skillion', 35)      # the lean-to on the yard side
    box(3.2, 9.6, 4.8, 19.5, 0, 4.6, 1.3, 'gabled')              # the wing to the street
    # The porch: a raised floor, the stair between its side walls, thin posts and a sloping roof.
    box(-13.8, -12.6, -6.8, 3.4, 0, 1)
    for i in range(4):
        box(-15.2 + .35 * i, -13.8, -4.2, 1.2, round(.25 * i, 2), round(.25 * (i + 1), 2))
    for o in (-4.6, 1.2):
        box(-15.2, -12.6, o, o + .4, 0, 1.5)
    for o in (-7, -3.6, .4, 4.2):
        box(-15.7, -15.5, o, o + .2, 0, 3.6)
    box(-16, -12.6, -7.4, 4.8, 3.6, 4.5, .8, 'skillion', 305)
    outline = s.ring([(-16, -7.4), (-5.3, -7.4), (-5.3, -10.6), (1.2, -10.6), (1.2, -9.7), (10.5, -9.7), (10.5, 4.8), (9.6, 4.8),
                      (9.6, 19.5), (3.2, 19.5), (3.2, 4.8), (-16, 4.8)])
    # The gable with its two slatted vents, the porch roof on posts, the door and the stair.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..##.#.##..',
            '.###.#.###.',
            '###########',
            '#.#.....#.#',
            '#.#.##..#.#',
            '#.#.##..#.#',
            '#.#######.#']
    return {'o': [outline], 'p': p, 'v': 138, 'g': mark}
