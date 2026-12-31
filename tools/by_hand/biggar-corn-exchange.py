"""Biggar Corn Exchange, opened in 1861, by David MacGibbon in the Scottish baronial manner; a cinema from the 1930s to 1965,
since then a theatre, reopened after repairs in 2010.

A two-storey front range on the High Street with crow-stepped gables at both ends and a smaller stepped gable over the door,
a square clock tower at its right-hand corner under a tall slated spire, and the plain hall with a pitched roof behind.
Measured: the plan (OpenStreetMap, moved up to 1 m to the survey) and the heights (Scottish Government open lidar, phase 3,
1 m cells, above the street in front, 217.3 m above sea): hall eaves 5.6 and ridge 10.2, front eaves 9.2 and ridge 11.7,
door gable 11.6, foot of the spire 13.5, its top 19.6.
Seen: the front from both sides and head on, the west side (Biggar Museum Trust, Cinema Treasures and others).
Read off the photographs: the tower's wider clock stage, the size of the steps, the terrace and its stair.
Estimated: the terrace's depth (from the survey, coarse). The hall's back is known from above only.
Left out: chimney, clock gablets, spire windows, ironwork, benches. The basement below street level on the side is not shown.

`along` runs west with the front, to the right as one looks at it; `out` runs north towards the High Street; metres.
"""


def draw(h):
    s = h.site(250, 55.6244, -3.52165)

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', falls=None):
        q = h.part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[5] = falls
        return q

    p = [
        # The hall behind, its ridge square to the street.
        box(-4.7, 7.7, -12.4, 2.0, 0, 10.2, 4.6, 'gabled', 250),
        # The front range, its ridge along the street.
        box(-4.6, 10.0, 1.7, 8.3, 0, 11.7, 2.5, 'gabled', 340),
        # The roof behind the gable over the door.
        box(.5, 3.1, 5.0, 8.0, 9.2, 11.1, 1.9, 'gabled', 250),
    ]
    # Crow steps: the two end gables and the gable over the door, each a stack of shorter slabs.
    for a0, a1 in ((-4.7, -4.2), (9.6, 10.1)):
        for k in range(5):
            p.append(box(a0, a1, 1.6 + .66 * k, 8.4 - .66 * k, 9.2 + .58 * k, 9.2 + .58 * (k + 1)))
    for k in range(4):
        p.append(box(.1 + .4 * k, 3.5 - .4 * k, 7.9, 8.5, 9.2 + .6 * k, 9.2 + .6 * (k + 1)))
    p += [
        # The tower, its wider clock stage and the spire.
        box(7.2, 11.0, 4.7, 8.6, 0, 12.0),
        box(6.9, 11.3, 4.4, 8.9, 12.0, 13.5),
        box(6.9, 11.3, 4.4, 8.9, 13.5, 19.6, 6.1, 'pyramidal'),
        # The terrace in front, on both sides of the steps to the door.
        box(-4.8, .7, 8.3, 10.3, 0, .9), box(2.9, 11.0, 8.6, 10.3, 0, .9),
        box(.7, 2.9, 8.3, 9.1, 0, .9), box(.7, 2.9, 9.1, 9.7, 0, .6), box(.7, 2.9, 9.7, 10.3, 0, .3),
    ]
    outline = [(-4.8, 10.3), (-4.8, -12.4), (7.7, -12.4), (7.7, 1.7), (10.1, 1.7), (10.1, 4.7), (11.0, 4.7), (11.0, 10.3)]
    mark = ['........#..',
            '........#..',
            '.......###.',
            '.......###.',
            '...#...###.',
            '#.###.#####',
            '###########',
            '#.#.#.#.###',
            '###########',
            '#.#.#.#.###',
            '#.#.#.#.###']
    # From across the High Street on the west, so that the tower, the front and the hall all show.
    return {'o': [s.ring(outline)], 'p': p, 'v': 138, 'g': mark}
