"""Josef Sudek Studio, Prague: the small dark wooden garden studio behind Ujezd 30 where Josef Sudek worked from 1927. The first
pavilion came here from Vinohrady in 1901 and burned in 1985; this faithful copy was put up in 2000 (atelierjosefasudka.cz,
prague.eu).

An L of one storey, about 61 square metres: a long low wing with a great studio window to the garden, and a squarer room
with the door, set at the inner corner under a little gabled porch, with two steps before it.

Measured: the plan (OpenStreetMap way 30475391, the same in the state register). The height, about 3.5 m, is from the CUZK 0.5 m surface
model where trees do not cover the roof. Seen in photographs: the garden side with door, porch and window, and the low
roof edges. Estimated: the slight pitch of both roofs, read from ridge lines in CUZK's aerial.

`along` runs north (bearing 4), `out` runs east, away from Ujezd.
"""


def draw(h):
    s = h.site(4, 50.0824444, 14.4052564)
    b, part = s.box, h.part
    p = [part(b(-4.5, -0.1, -8.3, 2.1), 0, 3.5, .5, 'gabled'),         # the wing with the studio window
         part(b(-2.9, 3.0, -3.2, 3.1), 0, 3.6, .5, 'gabled'),          # the room with the door
         part(b(0.7, 2.3, -3.7, -3.2), .4, 3.0, .5, 'gabled'),         # the porch over the door
         part(b(0.6, 2.4, -4.2, -3.2), 0, .4),                         # the two steps
         part(b(0.6, 2.4, -4.6, -4.2), 0, .2)]
    p[1][5] = 94
    p[2][5] = 4
    outline = s.ring([(-4.4, 2.1), (-4.5, -8.3), (-0.1, -8.3), (-0.1, -3.1), (3.0, -3.2), (3.0, 3.1), (-2.9, 3.1), (-2.9, 2.1)])
    # Its mark: the door under its gable, the wide window with its small panes.
    mark = ['...........',
            '..#........',
            '.###.......',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#######',
            '#.#.#.#.#.#',
            '###.#######',
            '###.#.#.#.#',
            '###.#######']
    # From the garden, into the inner corner: the door on the left, the window on the right.
    return {'o': [outline], 'p': p, 'v': 145, 'g': mark}
