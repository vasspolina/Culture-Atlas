"""Brunei Museum, Kota Batu (built from 1968, opened in 1972): two long two-storey wings spread from an entrance with a tall stair tower whose top turns up
at its corners, and a third wing behind.

The plan is read off Esri World Imagery to about a metre; OpenStreetMap's outline (way 438282545) has the same three
wings but lies up to 10 m off for the one behind and leaves out the tower and the porch. The front comes from two
photographs on Flickr, one from each side of the entrance. Estimated: all heights, scaled from the porch (about 3.2 m
clear) and from the tower against the wings (wings 11.8 m, tower 17.4, its corners 19); the wing behind, seen only from
above, is given the height of the others, and the low service blocks beside it 4 to 5 m.

`along` runs with the west wing (bearing 74), `out` runs away from the road, to the back; both from a point between the
wings.
"""


def draw(h):
    s = h.site(74, 4.88522, 114.96876)
    at = s.at(7, -17.6)
    e = h.site(50.5, at[1], at[0])      # the east wing's own frame, from its front corner by the entrance
    p = []

    def add(f, a0, a1, o0, o1, z0, z1, roof=0, shape=''):
        p.append(h.part(f.box(a0, a1, o0, o1), z0, z1, roof, shape))

    # The two front wings: walls set back under a ledge and a deep parapet, curved piers along the lower floor.
    for f, a0, a1, o0, o1, n in ((s, -53.5, -15.5, -15.3, 2.3, 7), (e, 0, 40.5, 0, 16.2, 7)):
        add(f, a0 + .6, a1 - .6, o0 + 1.6, o1 - .8, 0, 9.4)
        add(f, a0, a1, o0 + .3, o1 - .3, 5.2, 6)
        add(f, a0 + .3, a1 - .3, o0 + .8, o1 - .5, 6.8, 9)
        add(f, a0, a1, o0, o1, 9.4, 11.4)
        add(f, a0 + .6, a1 - .6, o0 + .6, o1 - .6, 11.4, 12, .6, 'gabled')
        for k in range(n):
            a = a0 + 1 + (a1 - a0 - 2.6) * k / (n - 1)
            add(f, a, a + .6, o0 + .1, o0 + 1.7, 0, 1.6)
            add(f, a, a + .6, o0 + .8, o0 + 1.7, 1.6, 5.2)
    # The wing behind.
    back = [(-15, -8.6), (7.4, -12.2), (13, 22.4), (-8.6, 27)]
    p.append(h.part(s.ring(back), 0, 11.6))
    # The entrance between the wings, with its own parapet, and the porch in front.
    p.append(h.part(s.ring([(-15.5, -14.6), (7, -16), (7.4, -12.2), (-15, -8.6)]), 0, 9.4))
    p.append(h.part(s.ring([(-15.8, -15.3), (7, -17.4), (7.6, -11.6), (-15, -8.4)]), 9.4, 11.4))
    p.append(h.part(s.ring([(-15.4, -14.9), (4, -16.4), (4, -15), (-15.4, -14)]), 5.2, 6))
    add(s, -16.3, -5.4, -24, -14.5, 3.4, 4.6)
    add(s, -15.2, -6.4, -23, -14.5, 4.6, 5)
    for a in (-14, -8.6):
        for o in (-22.2, -17.4):
            add(s, a, a + 1.4, o, o + 1, 0, 3.4)
    # The tower: side walls, a slotted front with fins between them, and a top that sags in the middle.
    add(s, -.9, 4, -25.4, -14.8, 0, 16.8)
    for a in (-.9, 3.4):
        add(s, a, a + .6, -26.8, -25.4, 0, 16.8)
    for a in (.5, 1.5, 2.5):
        add(s, a, a + .3, -26.4, -25.4, 4.2, 16.2)
    add(s, -1.1, 4.2, -26.8, -14.6, 16.8, 17.4)
    for o0, o1, z in ((-26.9, -23.6, 17.9), (-26.9, -25.2, 18.4), (-17.4, -14.4, 17.9), (-15.8, -14.4, 18.4)):
        add(s, -1.1, 4.2, o0, o1, 17.4, z)
    for a in (-1.4, 3.5):
        add(s, a, a + 1, -27.3, -26, 17.4, 19)
        add(s, a, a + 1, -15.4, -14, 17.4, 19)
    # The low service blocks at the back of the west wing.
    add(s, -49, -25, 5.6, 14, 0, 4.5)
    add(s, -21.6, -12.4, 2, 10.6, 0, 5)
    outline = [s.ring([(-53.5, -15.3), (-16.3, -15.3), (-16.3, -24), (-5.4, -24), (-5.4, -16), (-1, -16.4), (-1, -26.8), (4, -26.8),
                       (4, -17), (7, -17.6)] + [s.of(e.at(*q)) for q in ((40.5, 0), (40.5, 16.2), (3, 16.2))]
                      + [(8.8, -3.5), (13, 22.4), (-8.6, 27), (-12.6, 2.3), (-53.5, 2.3)])]
    # The front: the tower with its turned-up corners between two long low wings, the porch beside it.
    mark = ['....#.#....',
            '....###....',
            '....#.#....',
            '....#.#....',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#####',
            '#.#.#.#.#.#',
            '###########']
    return {'o': outline, 'p': p, 'v': 145, 'g': mark}
