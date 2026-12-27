"""Walcott Place, 17 Chaussee Road, Castries: the childhood home of Derek and Roderick Walcott, rebuilt and opened as a museum on 24 January 2016 (The Voice).

Measured: the plan of the house (12 x 6 m), from OpenStreetMap and the roof in Esri World Imagery, which also shows the small roof of
the porch at the west end. From photographs (The Voice, 2016; St Lucia Star, 2017), of the south side and the west end: the two-pitched
roof with four dormers, the gabled entrance porch, the low veranda round the west end. Estimated: heights, from the doors: eaves 4.1 m,
ridge 7.3 m. The dormers on the north side are seen only from above. Left out: the timber pergola and the stage in the yard.
`along` runs east along the house (bearing 100.6) from its north-west corner, `out` runs south to the yard.
"""


def draw(h):
    s = h.site(100.6, 14.0074854, -60.987781)
    b = s.box
    p = []

    def add(ring, base, top, roof=0, shape=''):
        p.append(h.part(ring, base, top, roof, shape))

    A0, A1, O0, O1 = -.4, 11.6, .5, 6.5
    m = (O0 + O1) / 2
    add(b(A0, A1, O0, O1), 0, .8)
    add(b(A0 + .05, A1 - .05, O0 + .05, O1 - .05), .8, 3.9)
    # The roof: steep below, shallow above, straight at the ends.
    add(b(A0 - .3, A1 + .3, O0 - .5, O1 + .5), 3.9, 4.15)
    for i in range(6):
        w = 3.3 - i * .18
        add(b(A0 - .2, A1 + .2, m - w, m + w), 4.15 + i * .36, 4.51 + i * .36)
    add(b(A0 - .3, A1 + .3, m - 2.45, m + 2.45), 6.31, 7.3, .95, 'gabled')
    for a in (A0 - .2, A1 + .2):
        add(s.circle(a, m, .09, 6), 7.2, 8.0)
    for i in range(4):
        a = 1.5 + i * 2.75
        for o0, o1 in ((m, O1 - .05), (O0 + .05, m)):
            add(b(a - .62, a + .62, o0, o1), 4.4, 6.1)
            add(b(a - .82, a + .82, o0 - (.2 if o1 == m else 0), o1 + (.2 if o0 == m else 0)), 6.1, 6.65, .5, 'gabled')
    # Entrance porch on the yard: posts, rail, gable.
    add(b(1.6, 4.4, O1, 8.4), 0, .75)
    for i in range(3):
        add(b(1.9, 4.1, 8.4, 9.3 - i * .3), 0, .2 * (i + 1))
    for a in (1.7, 4.3):
        add(b(a - .08, a + .08, 8.2, 8.36), .75, 3.2)
        add(b(a - .05, a + .05, O1, 8.2), 1.45, 1.6)
    add(b(1.3, 4.7, 4.9, 8.7), 3.2, 4.8, 1.5, 'gabled')
    # Veranda at the west end: a room beside the house, the open porch beyond it with its own gable.
    add(b(-5.0, A0, 1.2, 5.6), 0, .75)
    add(b(-2.2, A0, 1.3, 5.4), .75, 3.1)
    add(b(-2.9, A0, .9, 5.9), 3.1, 4.3, 1.1, 'hipped')
    for a in (-4.9, -2.9):
        for o in (1.3, 5.5):
            add(b(a - .08, a + .08, o - .08, o + .08), .75, 3.1)
    add(b(-4.9, -2.3, 5.42, 5.52), .85, 1.65)
    add(b(-4.95, -4.85, 1.3, 5.5), .85, 1.65)
    add(b(-5.3, -2.5, .9, 6.0), 3.1, 4.5, 1.3, 'gabled')
    # Its mark: the two-pitched roof with dormers, a small gable below.
    mark = ['..########.',
            '.##########',
            '.#.##.##.##',
            '##.##.##.##',
            '###########',
            '..#########',
            '.###..#..##',
            '#####.#..##',
            '.#.#..#####',
            '.#.#.######']
    return {'o': [b(A0, A1, O0, O1), b(-5.0, A0, 1.2, 5.6), b(1.6, 4.4, O1, 8.4)], 'p': p, 'v': 38, 'g': mark}
