"""Vietnam National Fine Arts Museum, 66 Nguyen Thai Hoc, Hanoi: three storeys under tiled roofs, with a gabled bay and a
round-fronted porch in the middle of its garden front, and a second three-storey wing along the west of the garden.

The plan is OpenStreetMap's (ways 1230610835, -36, -37) checked against Esri World Imagery, where the roofs' ridges and
hips are read. The front, the angled bay at its east end and the garden side of the west wing come from photographs on
Flickr. Estimated: all heights, scaled from the square-on front against the 11 m of the middle bay's roof (eaves 14.2 m,
gable 17.4, porch terrace 6.3); the width in depth of the porch, which the aerial picture shows and OpenStreetMap maps
about 3 m shorter; and the low range behind the main block and the narrow link to the west wing, seen only from above.

`along` runs with the garden front (bearing 102.1), `out` runs south from it to the garden; both from the record's pin.
"""


def draw(h):
    s = h.site(102.1, 21.0306897, 105.8370461)
    b, part = s.box, h.part
    p = []

    def add(ring, z0, z1, roof=0, shape='', fall=None):
        q = part(ring, z0, z1, roof, shape)
        q[5] = fall
        p.append(q)

    # The main block: the darker ground floor, its string course, two floors above, wide eaves and a hipped roof.
    add(b(-26.2, 27, -21.9, -10), 0, 13.6)
    add(b(-26.5, 27.3, -22.2, -9.7), 4.9, 5.4)
    add(b(-27, 27.8, -22.7, -9.1), 13.6, 18, 3.8, 'hipped')
    # The middle bay, its flared eaves and the gable over them.
    add(b(-3.9, 4.7, -11, -8.6), 0, 14.3)
    add(b(-5.6, 6.4, -13, -6.9), 14.3, 15)
    add(b(-4.4, 5.2, -13, -7.6), 15, 15.6)
    add(b(-3.4, 4.2, -16, -7.8), 15.2, 17.8, 2.4, 'gabled', 102.1)
    # The porch: columns, a tiled eave round a bowed front, and a terrace with a balustrade.
    def bow(w, o1, d):
        return s.ring([(.4 - w, -8.6), (.4 - w, o1 - d), (.4 - w * .8, o1 - d * .4), (.4 - w * .35, o1), (.4 + w * .35, o1),
                       (.4 + w * .8, o1 - d * .4), (.4 + w, o1 - d), (.4 + w, -8.6)])
    add(bow(4.6, .8, 3.2), 0, .8)
    for a, o in ((-4.1, -5.6), (-4.1, -2.4), (-2.2, -.2), (3, -.2), (4.9, -2.4), (4.9, -5.6)):
        add(s.circle(a, o, .5, 10), .8, 4.7)
    add(bow(4.7, .9, 3.2), 4.7, 5.3)
    add(bow(5.4, 1.6, 3.4), 5.3, 5.8)
    add(bow(4.6, .8, 3.2), 5.8, 6.3)
    add(bow(4, .1, 3), 6.3, 7.3)
    # The angled bay at the east end, a little taller than the eaves, with its own low roof.
    def corner(e):
        return s.ring([(20.1 - e, -11), (20.1 - e, -7.6 + e * .5), (21.9 - e * .5, -5.9 + e), (25.4 + e * .5, -5.9 + e),
                       (27.2 + e, -7.6 + e * .5), (27.2 + e, -11)])
    add(corner(0), 0, 13.8)
    add(corner(.8), 4.7, 5.4)
    add(corner(.7), 13.8, 14.5)
    add(corner(-.4), 14.5, 15.2)
    add(b(22, 25.4, -10.5, -7.2), 15.2, 16)
    # The west wing, hipped at the garden end.
    add(b(-33.2, -19.4, 9, 39.6), 0, 13.6)
    add(b(-33.3, -22.7, 4.6, 9), 0, 13.6)
    add(b(-33.6, -19.1, 8.8, 39.9), 4.9, 5.4)
    add(b(-34, -18.6, 5, 40.4), 13.6, 17.8, 3.6, 'hipped')
    # The narrow link between the two, and the low range behind the main block.
    add(b(-33.5, -26.2, -32.8, 4.6), 0, 8.5, 2, 'gabled', 102.1)
    add(b(-23.2, 22, -31, -21.9), 0, 5)
    outline = [s.ring([(-33.6, -32.9), (-23.2, -32.8), (-23.2, -31.2), (22, -30.7), (22.1, -21.8), (27, -21.8), (27.3, -7.6),
                       (25.4, -5.9), (21.9, -5.9), (20.1, -7.6), (20.1, -10), (5, -10), (5, -2.4), (2, .8), (-1.2, .8), (-4.2, -2.4),
                       (-4.2, -10), (-26.2, -10), (-26.2, 4.6), (-22.7, 4.6), (-22.7, 9), (-19.4, 9), (-19.4, 39.6), (-33.2, 39.6)])]
    # The front: the gable over the middle bay, three rows of windows, the round porch.
    mark = ['.....#.....',
            '...#####...',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#######.#',
            '#.#.#.#.#.#',
            '###.#.#.###']
    return {'o': outline, 'p': p, 'v': 5, 'g': mark}
