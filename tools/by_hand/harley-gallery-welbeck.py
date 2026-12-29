"""The Harley Gallery, Welbeck: two buildings on one yard. West, the Harley Gallery: a long stone range with three gables to the
yard, a low turned wing at its west end and a roof along its east end. East, the Portland Collection gallery (Hugh Broughton
Architects, opened 2016): a flat entrance pavilion, then a pale brick block with one barrel-vaulted roof, the Long Gallery's,
along its north side and two half vaults with north lights along its south side.

Plan of the Portland Collection: the architects' ground floor plan and section, both to scale; it agrees with the survey.
Measured: every wall, eaves and ridge, from the Environment Agency's open 1 m laser survey (first return), moved 0.7 m east and
2.5 m north to fit OpenStreetMap's outlines (ways 1554863790, 1554863791, 1373341961). Heights are above the yard (58.7 m above
sea level).
Estimated: the lean-to roof along the south side of the east range, and the exact curve of the half vaults, drawn as slopes.
Left out: the old Tan Gallop walls round the new gallery, the services yard behind it, chimneys, vents and finials, and the
shop, cafe and garden centre buildings on the same yard.

`along` runs east (bearing 83), `out` runs south into the yard, metres from h.site's point.
"""


def draw(h):
    s = h.site(83, 53.262099, -1.178536)
    part, box = h.part, s.box

    def gable(r, top, roof, bearing):                       # bearing: the way the roof falls, square to the ridge
        return [[r], 0, top, roof, 'gabled', bearing, 0]

    def slope(r, base, top):                                # falls to the south
        return [[r], base, top, round(top - base, 2), 'skillion', 173, 0]
    wing = s.ring([(-55.7, 4.7), (-36.6, .8), (-36.6, 8.5), (-54.1, 12.1)])
    p = [
        # the Harley Gallery
        gable(wing, 7, 3.8, 161.5),                                          # low west wing
        gable(box(-37.3, -30.1, -.5, 10), 9.5, 3.2, 83),                   # three gables
        gable(box(-30.1, -26.3, -.5, 9.7), 8, 1.8, 83),
        gable(box(-26.3, -17.5, -.6, 10), 9.9, 4, 83),
        gable(box(-21.9, -6.6, .3, 8), 9.7, 3.7, 173),                       # east range
        part(box(-17.5, -6.6, 8, 9.7), 0, 4.5),
        slope(box(-17.5, -6.6, 8, 9.7), 4.5, 5.4),                          # lean-to roof
        # the Portland Collection
        part(box(3.4, 17.3, -10.5, 7.6), 0, 3.9),                           # entrance pavilion
        part(box(17.9, 52.7, -9.2, 9.6), 0, 6.4),                           # galleries
        [[box(18.7, 42.4, -8.8, -1.9)], 6.4, 8.9, 2.5, 'round', 173, 0],     # Long Gallery vault
        part(box(18.7, 42.4, -6.6, -4), 8.6, 9.3),                          # its rooflight
    ]
    for a, b in ((18.7, 28.2), (33, 42.9)):                                 # half vaults, upright to the north
        p += [part(box(a, b, 4.6, 6.7), 6.4, 8.85),
              part(box(a, b, 6.7, 8), 6.4, 7.8), slope(box(a, b, 6.7, 8), 7.8, 8.85),
              slope(box(a, b, 8, 8.9), 6.4, 7.8)]
    o1 = s.ring([(-55.7, 4.7), (-37.3, .9), (-37.3, -.5), (-17.5, -.5), (-17.5, .3), (-6.6, .3), (-6.6, 9.7), (-17.5, 9.7), (-17.5, 10),
                 (-37.3, 10), (-37.3, 8.6), (-54.1, 12.1)])
    o2 = s.ring([(3.4, -10.5), (17.3, -10.5), (17.3, -9.2), (52.7, -9.2), (52.7, 9.6), (17.9, 9.6), (17.9, 7.6), (3.4, 7.6)])
    # The three gables on the yard, with the arches of the entrance.
    mark = ['..#.....#..',
            '.###...###.',
            '.###.#.###.',
            '###########',
            '###########',
            '#.###.###.#',
            '###########',
            '#.##.#.#.##',
            '#.##.#.#.##']
    return {'o': [o1, o2], 'p': p, 'v': 15, 'g': mark}
