"""National Dinosaur Museum, Gold Creek, Canberra.

A painted two-storey house with a long hipped metal roof, a gabled centre rising over the entrance porch, whose roof
carries a railed deck, verandahs along the front, and single-storey hipped wings behind both ends.

Measured: the outline from OpenStreetMap, checked on a satellite picture, which leans about 2 m at the main roof; the
ridges, the deck and the lower roofs from that picture.
Estimated: all heights, from the two storeys and the doors in the photographs: eaves 6.4 m, ridge 9.4 m, gable 8.6 m,
verandahs and rear wings 3 m at the eaves. The dinosaurs, sign and railings are left out.
Seen: two photographs of the front and the satellite picture; the back only from above.

`along` runs with the front, to the north-north-east; `out` runs from the front to the back (the front looks
west-north-west, to the car park).
"""


def draw(h):
    s = h.site(27, -35.194253, 149.088037)
    p = []

    def box(a0, a1, o0, o1, b, t, roof=0, shape='', down=None, across=0):
        q = h.part(s.box(a0, a1, o0, o1), b, t, round(roof, 2), shape)
        q[5], q[6] = (None if down is None else down % 360), across
        p.append(q)

    # two-storey house: long hipped roof, the ends stepping forward
    box(-22.5, 21.0, -4.0, 12.7, 0, 9.4, 3.0, 'hipped')
    box(-22.5, -7.6, -6.2, 4.0, 0, 8.4, 2.0, 'hipped')
    box(6.2, 21.0, -6.2, 4.0, 0, 8.4, 2.0, 'hipped')
    # the gabled centre
    box(-4.8, 3.6, -5.0, 3.0, 0, 8.6, 1.4, 'gabled', across=0)
    p[-1][5] = 27          # the slopes fall to the two sides, so the gable faces front
    # entrance porch: a deck on posts, with a sloping roof edge
    box(-5.4, 3.4, -11.2, -5.0, 2.9, 3.7)
    box(-6.8, 4.8, -12.1, -11.2, 2.7, 3.3)
    box(-6.8, -5.4, -11.2, -5.0, 2.7, 3.3)
    box(3.4, 4.8, -11.2, -5.0, 2.7, 3.3)
    for a in (-6.5, -2.8, 0.8, 4.5):
        box(a - .15, a + .15, -11.9, -11.6, 0, 2.7)
    # verandah along the right-hand front, on posts
    box(4.8, 22.1, -8.1, -6.2, 2.6, 3.6, 0.9, 'skillion', 27 - 90)
    for a in (9.0, 13.3, 17.6, 21.8):
        box(a - .15, a + .15, -7.9, -7.6, 0, 2.6)
    # low flat-roofed room round the left-hand front corner
    box(-28.8, -7.6, -12.0, -6.2, 0, 3.4)
    box(-28.8, -22.5, -6.2, 2.4, 0, 3.4)
    # single-storey hipped wings behind the ends
    box(-29.5, -13.3, 2.4, 18.8, 0, 5.8, 2.8, 'hipped')
    box(10.8, 27.1, 2.3, 18.6, 0, 5.8, 2.8, 'hipped')

    o = [s.ring([(-28.8, -12.0), (4.8, -12.1), (4.8, -8.1), (22.1, -8.1), (22.1, 2.3), (27.1, 2.3), (27.1, 18.6),
                 (10.8, 18.6), (10.8, 12.7), (-13.3, 12.7), (-13.3, 18.8), (-29.5, 18.8), (-29.5, 2.4), (-28.8, 2.4)])]
    g = ['.....#.....',
         '....###....',
         '###########',
         '#...###...#',
         '#.#.#.#.#.#',
         '#...###...#',
         '###########',
         '#..#.#.#..#',
         '#..#.#.#..#']
    return {'o': o, 'p': p, 'v': 125, 'g': g}
