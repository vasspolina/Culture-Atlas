"""Frederikshavn Kunstmuseum: a white windowless hall under a sunken roof with a long skylight, beside the town library. Both are
of 1987, by the firm of Lasse and Joergen Andersen (lex.dk, trap.lex.dk). The hall stands apart from the library blocks and has its
own street number; roofed walks join it to the library and the swimming baths.

Measured: position and plan, 24.3 x 15.4 m, from OpenStreetMap's outline (which covers only its front part) and Esri's 2016 aerial.
Heights come from the museum's own photograph from above, whose camera was solved from the hall's corners: walls 6.2 m, the wall to the
garden 7.2, and the roof falling inwards to 5.2 at the foot of the skylight, whose ridge is at 6.5. They hang on the length of
the front and may be out by about half a metre.
Left out: the library, the baths, the roofed walks, the lettering, the mask and the poster on the front.

`along` runs down the front to the north-north-east (bearing 20), `out` to the square, east-south-east.
"""


def draw(h):
    B = 20
    s = h.site(B, 57.4419, 10.5346)
    r, part = s.ring, h.part
    A0, A1, O0, O1 = -5.9, 18.4, -5.0, 10.4        # the hall
    K0, K1, Q0, Q1 = 1.0, 13.0, 1.8, 4.9           # the skylight
    LOW, TOP, BACK = 5.2, 6.2, 7.2

    def slope(pts, top, down):
        q = part(r(pts), LOW, top, top - LOW, 'skillion')
        q[5] = down % 360
        return q
    p = [part(s.box(A0, A1, O0, O1), 0, LOW),
         slope([(A0, O1), (A1, O1), (K1, Q1), (K0, Q1)], TOP, B - 90),
         slope([(A0, O0), (A1, O0), (K1, Q0), (K0, Q0)], BACK, B + 90),
         slope([(A0, O0), (A0, O1), (K0, Q1), (K0, Q0)], TOP, B),
         slope([(A1, O0), (A1, O1), (K1, Q1), (K1, Q0)], TOP, B + 180),
         part(s.box(K0, K1, Q0, Q1), LOW, 6.5, 1.3, 'gabled')]
    mark = ['...........',
            '...........',
            '..######...',
            '.########..',
            '###########',
            '###########',
            '###########',
            '###########',
            '###########',
            '...........',
            '...........']
    # From above the square, looking north-west along the front, as in the museum's photograph.
    return {'o': [s.box(A0, A1, O0, O1)], 'p': p, 'v': 330, 'g': mark}
