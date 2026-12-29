"""Museum of Arts and Crafts (MUO), Zagreb: Hermann Bolle's palace of 1888 for the museum and its crafts school, on the west
side of the Square of the Republic of Croatia. A long three-storey front with a tall gabled middle and a peaked roof at each
corner; the museum has the middle and the south wing along Klaiceva street, the School of Applied Arts the north end.

Drawn: the whole front, so that it stands complete, and the south wing. The school's ranges behind the north end and across
the court are left out. Measured: the plan, from OpenStreetMap set against the Croatian state aerials of 2021-23, which also
show the run of the roofs. Seen in photographs: the front from the square, both corners. Estimated: all heights, scaled in a
nearly level photograph on the 84.5 m front: main eaves 17.8 m, middle ridge 26.3, corner roofs 26.3, gable 29.5; the height
of the flat-roofed stair block in the court (15 m) is a guess.
Left out: the figures and scrolls of the gable, finials, chimneys, dormers, the portal's columns. The date is from
zagrebmojgrad.hr.

`along` runs north with the front (bearing 4.9); `out` runs east to the square.
"""


def draw(h):
    s = h.site(4.9, 45.8094056, 15.9685575)
    p = []

    def box(a0, a1, o0, o1, *r):
        p.append(h.part(s.box(a0, a1, o0, o1), *r))

    # The middle: the block of seven bays under its steep hip, the projecting centre and the stepped gable on it.
    box(-16.7, 16.2, -3.6, 9.9, 0, 26.3, 8.3, 'hipped')
    box(-7.9, 6.5, 4, 11.2, 0, 19.7)
    box(-7.4, 6, 2, 10.6, 19.7, 24.6, 4.9, 'gabled')
    p[-1][6] = 1    # its ridge runs back from the gable
    box(-5.8, 4.4, 9.4, 10.8, 19.7, 22)
    box(-4.4, 3, 9.4, 10.8, 22, 24.2)
    box(-3.1, 1.7, 9.4, 10.8, 24.2, 27)
    box(-1.9, .5, 9.4, 10.8, 27, 29.5, 1.2, 'round')
    # The ranges to the corners, and the corner blocks with their peaked roofs.
    box(-33, -16.7, -4.2, 8.9, 0, 22, 4.4, 'gabled')
    box(16.2, 32.2, -2.8, 9.1, 0, 22, 4.4, 'gabled')
    box(-42.4, -32, -3.6, 10, 0, 26.3, 8.3, 'hipped')
    box(32, 42.2, -2.9, 10, 0, 26.3, 8.3, 'hipped')
    # The south wing along Klaiceva street, with the hipped block that ends it.
    box(-41.5, -29.8, -52, -3.6, 0, 21.8, 4.4, 'gabled')
    box(-43, -30.1, -67, -51, 0, 24, 6.2, 'hipped')
    # In the court: the stair block and the flat strips beside it.
    box(-6.4, 4.7, -15.9, -3.6, 0, 15)
    box(4.7, 15.8, -7.2, -3.6, 0, 15)
    box(-29.8, -26.7, -23.3, -4.2, 0, 12)
    outline = s.ring([(-43, -67), (-30.1, -67), (-29.8, -23.3), (-26.7, -23.3), (-26.7, -4.2), (-6.4, -4.2), (-6.4, -15.9), (4.7, -15.9), (4.7, -7.2),
                      (15.8, -7.2), (16.2, -2.8), (42.2, -2.9), (42.2, 10), (32, 10), (32, 9.1), (16.2, 9.1), (16.2, 9.9), (6.5, 9.9), (6.5, 11.2),
                      (-7.9, 11.2), (-7.9, 9.9), (-16.7, 9.9), (-16.7, 8.9), (-32, 8.9), (-32, 10), (-42.4, 10), (-42.4, -51), (-43, -51)])
    # Its mark: the gable between two peaked corners, three rows of windows, the door.
    mark = ['.....#.....',
            '#...###...#',
            '#..#####..#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####']
    # From the square, looking west, a little from the left.
    return {'o': [outline], 'p': p, 'v': 292, 'g': mark}
