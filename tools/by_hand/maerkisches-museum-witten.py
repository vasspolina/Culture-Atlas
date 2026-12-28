"""Maerkisches Museum Witten, Husemannstrasse 12, Witten: the sandstone museum of 1909-1911 by Carl Franzen, a front with a broad arched
roof and three top-lit halls behind it, and the white extension beside it, with a corner lantern over the door and a hall lit by rows of
small glass pyramids.

Measured: plan from North Rhine-Westphalia's open building model (LoD2), roof heights from the state's 0.5 m surface model (arched roof
15.6 m, lantern of the middle hall 16.3 m, white building 9 and 10.6 m above the forecourt), roof lights from the state aerial.
Seen: the street front of both buildings and the group from the air.
Estimated: walls of the corner lantern, sizes of the smallest roof lights.
The town library, a separate pink block joined to the west side by a short passage, is left out, passage included.

`along` runs east-north-east with the street front (bearing 72), `out` runs back from the street, so the front lies at negative `out`.
"""


def draw(h):
    s = h.site(72, 51.4346, 7.3383)
    b, r, part = s.box, s.ring, h.part

    def roof(ring, base, top, rise, d, shape='gabled'):
        q = part(ring, base, top, rise, shape)
        q[5] = d
        return q
    E = 72            # slopes fall east and west, ridges run back from the street
    p = [part(b(6.3, 29, -12.4, -6), 0, 13.3),                           # the front
         part(b(6.3, 8, -12.7, -11), 13.3, 13.7), part(b(27.4, 29, -12.6, -11), 13.3, 13.7),
         roof(b(12.2, 23.3, -14.9, -6), 0, 15.6, 2.6, E, 'round'),       # its arched middle
         part(b(6.6, 28.9, -6, 8.5), 0, 9.8), part(b(6.6, 28.2, 8.5, 14.6), 0, 9.6),            # side halls
         roof(b(11.6, 23.2, -6, 8.3), 0, 15.0, 3.0, E), roof(b(14.4, 20.4, -4.3, 6.5), 11.9, 16.3, 1.6, E),     # middle hall, lantern
         roof(b(12.6, 21.9, 8.3, 17), 0, 12.8, 1.6, E), roof(b(14.4, 20.3, 10, 15.6), 11.2, 13.7, 1.3, E),
         part(r([(12.7, 17), (21.9, 17), (19.8, 18.6), (19.9, 20.9), (14.7, 20.9), (14.8, 18.6)]), 0, 8.5),    # apse
         roof(b(7.4, 11.0, -4.4, 6.4), 9.8, 11.2, 1.1, E), roof(b(24, 27.6, -4.2, 6.4), 9.8, 11.2, 1.1, E),
         roof(b(8, 11.7, 9.3, 13.1), 9.6, 11.2, 1.1, E), roof(b(23.1, 26.5, 9.3, 13.1), 9.6, 10.8, .9, E)]
    # the white extension
    white = [(-7.8, -9.4), (3.1, -9.2), (6.3, -11.3), (6.5, 15.7), (3, 17.6), (3, 8), (-8, 8), (-7.8, -2), (-8.9, -2), (-8.8, -7.5), (-7.8, -7.5)]
    p += [part(r(white), 0, 9.0), part(b(-12.2, 2.9, 7.9, 30.3), 0, 10.6), part(b(-2.8, 3, 5.3, 7.9), 9.0, 10.7),
          part(r([(-3.3, -10.7), (-.7, -8.1), (-3.3, -5.5), (-5.9, -8.1)]), 0, 12.2, 1.7, 'pyramidal')]
    p += [part(b(3.6, 5.6, o - 1, o + 1), 9.0, 10.0) for o in (-4.4, -1.1, 2.3, 5.6, 9.9)]
    p += [part(b(a - 1.05, a + 1.05, o - 1.05, o + 1.05), 10.6, 11.7, 1.1, 'pyramidal')
          for a in (-10, -6.5, -2.9, .8) for o in (9.8, 13.4, 17.1, 20.8, 24.4, 28)]
    mark = ['...........',
            '..#####....',
            '.#######...',
            '#########..',
            '#.#.#.#.#..',
            '#########.#',
            '#.#.#.#.###',
            '###########',
            '#########.#',
            '#.#...#.#.#',
            '###...#####']
    o = [r(white[:3] + [(6.3, -12.6), (12.2, -12.4), (12.2, -14.9), (23.3, -14.9), (23.3, -12.4), (29, -12.4), (29, 8.5), (28.2, 14.6),
           (21.9, 14.6), (21.9, 17), (19.8, 18.6), (19.9, 20.9), (14.7, 20.9), (14.8, 18.6), (12.7, 17), (12.7, 14.6), (6.5, 14.6)]
           + white[3:5] + [(2.9, 30.3), (-12.2, 30.3), (-12.2, 7.9), (-8, 7.9)] + white[7:])]
    # From the street: the stone front on the left, the white building on the right.
    return {'o': o, 'p': p, 'v': 145, 'g': mark}
