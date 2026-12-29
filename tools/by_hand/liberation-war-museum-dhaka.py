"""Liberation War Museum, Agargaon, Dhaka (Tanzim Hasan Salim and Naheed Farzana, winners of the 2009 competition; opened
April 2017).

A long concrete box carried over an open terrace, pierced by a round light well above the pool, with steel poles standing on
its roof, a trussed gallery pushed out over the entrance steps, and a taller block behind. OpenStreetMap has only a wrong
rectangle (way 478326295), so the plan is measured on Esri World Imagery, each roof moved back over its foot by the lean of
the picture; good to about 2 m. Levels are read off a photograph of the south-east corner as shares of the full height;
the full height itself (19 m for the box, 23.5 m for the block behind) is an estimate from storeys and people.
Also estimated: the poles' lengths (from the aerial view), the low northern volume, the well in the rear block.

`along` runs north-north-west with the front (bearing 341.6), `out` runs to the entrance side, from the record's pin.
"""


def draw(h):
    s = h.site(341.6)
    part, p = h.part, []

    def box(a0, a1, o0, o1, z0, z1, *r):
        p.append(part(s.box(a0, a1, o0, o1), z0, z1, *r))

    # The terrace, the recessed rooms on it, and the round columns under the overhang.
    box(-41, -11, 7.5, 19.5, 0, 3.5)
    box(-41, -11, 19.2, 19.5, 3.5, 4.5)
    box(-41, -40.7, 14.3, 19.5, 3.5, 4.5)
    box(-40, -10.5, -6.5, 7, 0, 10.2)
    box(8, 32.5, -6.5, 14.3, 0, 10.2)
    box(-10.5, 8, -6.5, -2, 0, 10.2)
    box(-10.5, 8, -2, 16, 0, 3.5)
    for a in (-37, -30.5, -24, -17.5, -11.5):
        p.append(part(s.circle(a, 12.8, .45, 12), 3.5, 10.2))
    # The pool under the light well.
    p.append(part(s.circle(-1.2, 6.5, 4.8, 32), 3.5, 4.3))

    # The box, with the round well through it.
    q = part(s.box(-40, 32.5, -6.5, 14.3), 10.2, 19)
    q[0].append(s.circle(-1.2, 6.5, 4.5, 32))
    p.append(q)

    # Poles on the roof: where each stands and how far it reaches on the aerial view.
    for a, o, d in ((-28.2, 1, 8.5), (-28.2, 7, 6), (-28.2, 11.5, 8), (-19.7, 1.5, 3.5), (-19.7, 11.5, 5.5), (-10.7, 1.5, 8.5),
                    (-10.7, 12, 7.5), (-36.2, 11, 3), (3.3, 13, 6), (11.8, 13.6, 9), (19.8, 13.6, 9), (20.8, 3.5, 6), (20.8, 9, 8),
                    (28.8, 4, 2.5), (28.8, 9.5, 5.5), (27.3, 13.6, 9)):
        p.append(part(s.circle(a, o, .3, 8), 19, round(19 + d / .57, 1)))

    # The entrance: broad steps between a wall and the northern volume, and the trussed gallery over them.
    for k in range(6):
        box(-10.5, 2, 16 + 3 * k, 19 + 3 * k, 0, 3.4 - .55 * k)
    box(-11, -10.5, 16, 37, 0, 4)
    box(2, 32, 14.3, 37, 0, 5)
    box(1, 11.8, 14.3, 34.7, 6.4, 7)
    box(1, 11.8, 14.3, 34.7, 9.6, 10.2)
    box(1.4, 11.4, 14.3, 28, 5, 9.6)
    box(1, 11.8, 34.3, 34.7, 7, 9.6)
    for o in (18.5, 23, 27.5, 32):
        for a in (1, 11.4):
            box(a, a + .4, o - .2, o + .2, 7, 9.6)

    # The block behind, two wings and a middle with a lower well at its back.
    box(-30, -10, -52.5, -13, 0, 23.5)
    box(-10, 14, -39.5, -17, 0, 23.5)
    box(-10, -1.5, -52.5, -39.5, 0, 23.5)
    box(18, 31.5, -50, -11.5, 0, 23.5)
    box(14, 18, -39.5, -11.5, 0, 23.5)
    box(-1.5, 18, -51.5, -39.5, 0, 14)
    # The glazed cleft between it and the box.
    box(-30, 31.5, -13, -6.5, 0, 17.5)

    outline = [s.ring([(-41, -6.5), (-41, 19.5), (-11, 19.5), (-11, 37), (32, 37), (32.5, 14.3), (32.5, -6.5), (31.5, -11.5), (31.5, -50), (18, -51.5), (-30, -52.5), (-30, -6.5)])]
    # The poles over the long box, and the dark terrace under it on its columns.
    mark = ['.#..#.#..#.',
            '.#..#.#..#.',
            '.#.##.#..##',
            '###########',
            '###########',
            '###########',
            '#.#..#.....',
            '#.#..#.####',
            '#.#..#.#.#.',
            '######.####',
            '######..###']
    return {'o': outline, 'p': p, 'v': 292, 'g': mark}
