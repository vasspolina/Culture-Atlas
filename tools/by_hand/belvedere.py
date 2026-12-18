"""Upper Belvedere, Vienna (Johann Lucas von Hildebrandt, 1717 to 1723, for Prince Eugene of Savoy).

OpenStreetMap maps the palace well in plan: fifteen parts, the three-storey middle, the two-storey wings, the four
octagonal corner pavilions and the porch on the pool side, and the outline (about 122 m long, 35 m deep) is kept as it
is. But every part except the pavilions has a flat top, so the roofline that the palace is known for, rising and
falling like a row of tents, was missing. Here the mapped rings are kept and each is given its wall height and its
copper roof. No heights are published; all are measured from photographs of the south front across the pool
(Wikimedia Commons, three views), scaled by the mapped length of the front: wings 13.5 m to the cornice and 16.5 m to
the ridge, the three-storey blocks 21.5 m and 25.5 m, the middle 27.5 m, the corner pavilions 14.5 m with domes to
20 m, the porch 13 m with its gable to 17 m. The low links between the pavilions at the two ends (7 m) and the height
of the garden front's middle are as mapped or assumed, not seen. `along` runs east-north-east with the long fronts;
`out` runs south-south-east, to the pool; the garden and the Lower Belvedere lie at negative `out`.
"""


def draw(h):
    m = h.mapped
    P = m['p']
    p = []

    def take(i, top, roof=0, shape='', across=0):
        p.append([P[i][0], 0, top, roof, shape, None, across])
    # The two-storey wings, under low hipped roofs.
    take(9, 16.5, 3.0, 'hipped')
    take(10, 16.5, 3.0, 'hipped')
    # The three-storey blocks either side of the middle, under taller roofs.
    take(12, 25.5, 4.0, 'mansard')
    take(13, 25.5, 4.0, 'mansard')
    # The middle: the garden front's canted pavilion (the Marble Hall) under the highest roof, and its neck to the south.
    take(11, 27.5, 6.0, 'mansard')
    take(6, 25.0, 3.5, 'hipped')
    # The porch on the pool side, three arches under a curved gable.
    take(14, 17.0, 4.0, 'gabled', 1)
    # The four octagonal corner pavilions and their domes.
    for i in (2, 3, 4, 5):
        take(i, 20.0, 5.5, 'dome')
    # The low links between the pavilions at each end, and the steps beside them.
    take(7, 7.0)
    take(8, 7.0)
    take(0, 4.0)
    take(1, 4.0)
    # Its mark: the south front, domes at the ends, the roofs stepping up to the middle.
    mark = ['.....#.....',
            '..#######..',
            '..#######..',
            '.#.#####.#.',
            '###########',
            '#.#.###.#.#',
            '###########']
    # Seen across the pool, looking north-north-west at the south front.
    return {'o': m['o'], 'p': p, 'v': 352, 'g': mark}
