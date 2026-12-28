"""Nature in Art, Twigworth: Wallsworth Hall, a brick country house of about 1753 with stone dressings, enlarged in the
19th century, when it got its top floor, dormers and the clock tower off its centre (the listing text; Wikipedia).

The entrance front has nine windows in threes: the middle three stand forward and a storey higher, with round windows and a
balustrade; the wings have a balustrade, a slate mansard and one gabled dormer each. The small square tower rises behind, right of
the middle. Lower wings stand round the back.

Measured: the outline (OpenStreetMap way 249805731) and roof levels (Environment Agency 1 m lidar, moved 3.6 m north-east to
fit the outline), above the forecourt. Scaled from a photograph of the front, checked against the lidar: the middle
part, dormers, porch and the tower (about 20.6 m to the top of its cap). Estimated: the bay on the left side, seen in one
photograph. The back is known only from above. Finials and chimney stacks are left out.

`along` runs from the back towards the entrance front (bearing 120), `out` towards the left end of that front.
"""


def draw(h):
    s = h.site(120, 51.905426, -2.232298)
    part, box = h.part, s.box
    p = []

    def block(a0, a1, o0, o1, top, base=0, roof=0, shape=''):
        p.append(part(box(a0, a1, o0, o1), base, top, roof, shape))

    def rail(a0, a1, o0, o1, base, top):
        p.append([[box(a0, a1, o0, o1), box(a0 + .4, a1 - .4, o0 + .4, o1 - .4)], base, top, 0, '', None, 0])

    # The two wings of the front: walls, cornice, balustrade, mansard, dormer.
    for a0, o0, o1, d in ((7.6, -4.2, 3.4, .4), (.8, 12.1, 20.7, 15.3)):
        block(a0, 18.4, o0, o1, 9.2)
        rail(a0, 18.4, o0, o1, 9.2, 10.3)
        block(a0 + .7, 17.7, o0 + .7, o1 - .7, 12.6, 9.2, 3, 'mansard')
        block(15.2, 18.2, d - 1, d + 1, 12.7, 9.2, .9, 'gabled')
    p.append(part(s.ring([(7.4, -4.4), (18.7, -4.4), (18.7, 20.9), (.6, 20.9), (.6, 12.1), (7.4, 3.4)]), 8.8, 9.2))
    # The middle, forward and higher, and the roof running back from it.
    block(1.2, 19, 3.4, 12.1, 12.3)
    p.append(part(box(9, 19.3, 3.1, 12.4), 11.9, 12.3))
    rail(9.4, 19, 3.4, 12.1, 12.3, 13.3)
    # The porch: four columns, their beam and a pediment.
    for o in (6.5, 8.9):
        for a in (19.5, 20.5):
            p.append(part(s.circle(a, o, .25, 8), 0, 3.5))
    block(19, 20.9, 6.1, 9.3, 4, 3.5)
    block(19, 20.9, 6.1, 9.3, 4.8, 4, .8, 'gabled')
    p[-1][6] = 1    # the pediment faces the forecourt
    # The tower and its cap.
    block(8.2, 10.8, 2.7, 5.3, 17.3)
    block(7.9, 11.1, 2.4, 5.6, 17.8, 17.3)
    block(8.1, 10.9, 2.6, 5.4, 20.6, 17.8, 2.8, 'pyramidal')
    # The bay on the left side.
    block(10.5, 16, 20.7, 21.7, 9.2)
    # The back: low infill, the long gabled wing, the link, the second wing with its lean-tos.
    block(2.5, 7.6, -4.1, 3.4, 3.4)
    block(-5.9, 0, -4.1, 7, 7.9, 0, 1.6, 'gabled')
    block(0, 1.2, 3.4, 20.6, 6.9)
    block(-5.7, 0, 7, 13.4, 3.9)
    block(-5.9, 0, 13.4, 20.8, 8, 0, 1.6, 'gabled')
    block(-10.1, -5.9, 14, 21, 3.7)
    block(-6.1, 1.7, 20.8, 25.5, 3.7)

    outline = s.ring([(-5.9, -4.1), (18.4, -4.2), (18.4, 3.4), (20.9, 3.4), (20.9, 12.1), (18.4, 12.1), (18.4, 20.7), (1.7, 20.7), (1.8, 25.5), (-6.1, 25.6), (-6.2, 21), (-10.1, 21), (-10.1, 14), (-5.7, 14)])
    # The entrance front: the tower right of the middle, the raised middle, dormers, windows in threes, the door.
    mark = ['.......#...',
            '......###..',
            '......###..',
            '...#####...',
            '.#.#####.#.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#']
    # From the lawn, a little to the left of the entrance front.
    return {'o': [outline], 'p': p, 'v': 322, 'g': mark}
