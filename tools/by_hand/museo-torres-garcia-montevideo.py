"""Museo Torres Garcia, Peatonal Sarandi 683, Ciudad Vieja, Montevideo.

A narrow white Art Nouveau front beside the glass front and cupola of the Edificio Pablo Ferrando: a dark shop floor,
then three storeys of windows on a many-sided bay between two tall slim shafts, a loggia of small arches set back above,
and a deep cornice. Built for the Broqua y Scholberg store, made over for the museum in 1991 (EcuRed); English Wikipedia
counts seven floors. Behind the cornice, set back past a terrace, stands an attic under a sheet roof.

Measured: the plan, from OpenStreetMap (way 1486171265) and Uruguay's national orthophoto (IDEuy, 0.06 m a pixel).
Estimated: every height, scaled in a level photograph of the two fronts by the mapped width of the neighbour: shop 5.5 m,
bay parapet 17.6 m, cornice 21.7 m, attic 25 m. The parts behind the attic are seen only from above; their heights are
guesses.
Seen: the bay from below, the whole front small and from the left, the attic over the cornice from down the street, the
orthophoto. The neighbours are left out.

`along` runs east up Sarandi from the south-west corner, `back` runs away from the street; the sides slant a little west.
"""


def draw(h):
    lat, lon = h.pin
    s = h.site(87.9, lat - 2.7 / 111320, lon - 5.5 / 91290)
    p = []

    def slab(pts, base, top, roof=0, shape='', fall=None):
        p.append([[s.ring([(a - .045 * b, -b) for a, b in pts])], base, top, roof, shape, fall, 0])

    def box(a0, a1, b0, b1, base, top, *r):
        slab([(a0, b0), (a1, b0), (a1, b1), (a0, b1)], base, top, *r)

    def bay(grow, base, top):
        slab([(1.8 - grow, 0), (3.9 - grow / 2, -.9 - grow), (6.8 + grow / 2, -.9 - grow), (8.9 + grow, 0)], base, top)

    # Shop floor and its canopy, then the body up to the loggia floor.
    box(0, 10.7, 0, 25.5, 0, 16.6)
    box(0, 10.7, -.7, 0, 4.9, 5.4)
    # The bay: three storeys of glass between sills, and its parapet.
    for z in (5.4, 8.9, 12.4):
        bay(0, z, z + .9)
        bay(-.12, z + .9, z + 3.1)
        bay(0, z + 3.1, z + 3.5)
    bay(.15, 15.9, 16.2)
    bay(0, 16.2, 17.4)
    # The two slim shafts.
    for a in (.7, 9.4):
        box(a, a + .6, -.45, 0, 5.8, 16)
        box(a - .1, a + .7, -.55, 0, 16, 16.8)
    # The loggia: back wall set in, piers between five openings, the head, the cornice.
    box(0, 10.7, 1.6, 21, 16.6, 20.4)
    for i in range(6):
        a = i * 2.02
        box(a, a + .6, 0, 1.6, 16.6, 19.6)
    box(0, 10.7, 0, 1.6, 19.6, 20.4)
    box(-.1, 10.8, -.9, 3.6, 20.4, 21)
    box(-.1, 10.8, -1.1, .2, 21, 21.7)
    # The attic behind its terrace, its sheet roof falling east.
    box(.2, 10.5, 3.6, 20, 20.4, 25, 1.2, 'skillion', 90)
    box(.4, 7.5, 21, 25.5, 16.6, 19.5)
    outline = s.ring([(a - .045 * b, -b) for a, b in ((0, 0), (10.7, 0), (10.7, 25.5), (0, 25.5))])
    # The front: cornice, five small arches, the bay's three rows between the shafts, the dark shop.
    mark = ['###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.###.#.#',
            '#.#######.#',
            '#.#.###.#.#',
            '#.#.###.#.#',
            '###########',
            '#...#.#...#',
            '#...#.#...#']
    return {'o': [outline], 'p': p, 'v': 338, 'g': mark}
