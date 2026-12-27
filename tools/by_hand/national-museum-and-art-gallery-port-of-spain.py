"""National Museum and Art Gallery (the Royal Victoria Institute), Frederick Street, Port of Spain.

By D. M. Hahn, for Queen Victoria's Diamond Jubilee (Citizens for Conservation Trinidad and Tobago). Measured: the outline, from OpenStreetMap; ridges, cross gables and the porch
from Esri World Imagery (Clarity), corrected for the lean of the roofs. From photographs (GPSmyCity; Citizens for Conservation, square on;
a slide at the University of Central Florida): two gabled towers with bays, the balustraded porch between, the dormers, the lower
block at the north end. Estimated: heights, scaled on the square-on photograph from the 33 m front: eaves 8.4 m, gables 15 m.
The back has been seen only from above. Left out: the separate low buildings round the yard behind.
`along` runs north on Frederick Street, `out` runs east to the street, both from the pin.
"""


def draw(h):
    s = h.site(0)
    b = s.box
    p = []

    def add(ring, base, top, roof=0, shape=''):
        p.append(h.part(ring, base, top, roof, shape))

    # Main block, ridge north to south, and the wing behind it with two cross gables.
    add(b(-8.4, 19.6, -5.0, 8.0), 0, 12.6, 4.2, 'hipped')
    add(b(8.4, 23.8, -32.8, -5.0), 0, 12.2, 3.8, 'gabled')
    for o in (-23.2, -9.8):
        add(b(14.5, 24.2, o - 3.4, o + 3.4), 8.4, 11.8, 3.4, 'gabled')
        add(b(23.9, 24.3, o - 3.4, o + 3.4), 0, 9.6)
        add(b(23.9, 24.3, o - 2.0, o + 2.0), 9.6, 11.2)
        add(b(23.9, 24.3, o - 0.9, o + 0.9), 11.2, 12.4)
    add(b(-8.4, 8.4, -9.8, -5.0), 0, 4.6)                           # low gallery on the yard
    # The two towers of the front.
    for a0, a1 in ((-8.4, -1.6), (12.2, 19.4)):
        m, w = (a0 + a1) / 2, (a1 - a0) / 2
        add(b(a0, a1, -5.0, 9.0), 0, 8.4)
        add(b(a0 - .25, a1 + .25, 0, 9.25), 8.4, 8.9)
        add(b(a0 + .3, a1 - .3, -4.6, 8.7), 8.9, 13.2, 4.2, 'gabled')
        for q0, q1, z0, z1 in ((w, w, 8.9, 11.0), (w * .76, w * .76, 11.0, 11.9), (w * .6, w * .6, 11.9, 13.1), (w * .42, w * .42, 13.1, 14.2)):
            add(b(m - q0, m + q1, 8.6, 9.05), z0, z1)               # the curved gable, in steps
        add(b(m - 1.75, m + 1.75, 8.45, 9.25), 14.0, 14.3)
        add(b(m - 1.1, m + 1.1, 8.6, 9.05), 14.3, 15.0)
        add(s.circle(m, 8.8, .28, 8), 15.0, 16.1, 1.1, 'cone')
        for a in (a0 + .3, a1 - .3):
            add(b(a - .35, a + .35, 8.5, 9.2), 8.9, 11.9, 0.9, 'pyramidal')
        add(s.ring([(m - 2.7, 9.0), (m - 1.9, 10.0), (m + 1.9, 10.0), (m + 2.7, 9.0)]), 0, 8.4)     # bay
    # Between them: the porch with its balustrade, the name in a small gable, two dormers.
    porch = [(-1.6, 8.0), (-1.6, 9.0), (-.3, 10.3), (10.9, 10.3), (12.2, 9.0), (12.2, 8.0)]
    add(s.ring(porch), 0, 4.3)
    add(s.ring(porch[1:5] + [(12.0, 8.8), (10.8, 10.05), (-.2, 10.05), (-1.4, 8.8)]), 4.3, 5.2)
    add(b(3.6, 7.0, 7.6, 8.1), 8.4, 9.9)
    add(b(4.2, 6.4, 7.6, 8.1), 9.9, 10.7)
    for a in (3.7, 6.9):
        add(b(a - .25, a + .25, 7.55, 8.15), 8.4, 10.8, .8, 'pyramidal')
    for a in (1.1, 9.5):
        add(b(a - .95, a + .95, 4.2, 6.9), 9.0, 11.6, 1.1, 'gabled')
    # The lower block at the north end, with the carriage arch.
    add(b(19.4, 24.2, -5.0, 7.6), 0, 7.9)
    add(b(19.4, 24.4, 7.2, 7.9), 7.9, 8.6)
    add(b(20.2, 23.6, 7.6, 9.2), 0, 4.2)
    ring = [(23.7, -33.0), (24.4, 7.9), (19.4, 9.0), (18.5, 10.0), (12.2, 9.0), (10.9, 10.3), (-.3, 10.3), (-1.6, 9.0), (-7.0, 10.0), (-8.4, 9.0),
            (-8.5, -9.8), (8.4, -9.8), (8.4, -32.8)]
    # Its mark: two curved gables, the long roof between them, the door in the middle.
    mark = ['.#.......#.',
            '###.....###',
            '###..#..###',
            '###########',
            '#.#######.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#######.#',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': [s.ring(ring)], 'p': p, 'v': 285, 'g': mark}
