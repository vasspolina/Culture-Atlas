"""Museum Georg Schaefer, Brueckenstrasse 20, Schweinfurt (Volker Staab, opened 23 September 2000): a pale stone block
on two parallel strips, with a deep open loggia cut under the top floor at either end and stairs rising into each from
the street on the north-east side.

Measured: Bavaria's open 20 cm surface model and aerial (DOM20, DOP20): the wide block 25 by 60 m, the narrow one 12 by
60 m, roof edge 17.2 m, skylight boxes 17.7 m, the three over the middle galleries 18.7 m. The aerial agrees with the
OpenStreetMap outline to about 1 m; the walls here follow the aerial. From two open street photographs (Panoramax),
with the camera worked out from the known corners: underside of the top floor 10.7 m, terrace 3.6 m, loggia 9 m deep,
its opening on the north-east side 8 m wide.
Estimated: the slanting wall behind each street corner, scaled from a straight-on photograph; the north loggia, taken
as the mirror of the south one, which photographs bear out; the ramp in it; the number of steps. Windows, railings and
the grey-roofed neighbour on the south-west are left out.
Seen: front, both street corners, north-east side, north-west loggia (architect, architektur-bildarchiv.de, Panoramax).

Frame: h.site(47, 50.0439, 10.2361): `along` runs north-east with the front, `out` south-east towards the Main road.
"""


def draw(h):
    s = h.site(47, 50.0439, 10.2361)
    b = s.box
    P = [h.part(b(-16.6, -4.7, -31.3, 28.3), 0, 17.2),            # narrow block
         h.part(b(-4.7, -3.2, -22.5, 19.5), 0, 16.8),             # glazed strip between the two
         h.part(b(-3.2, 21.9, -22.5, 19.5), 0, 17.2),             # wide block
         h.part(b(-3.2, 21.9, 19.5, 28.3), 10.7, 17.2),           # top floor over the south loggia
         h.part(b(-3.2, 21.9, -31.3, -22.5), 10.7, 17.2)]         # and over the north one
    south, north = (lambda o: o), (lambda o: -3 - o)
    for f in (south, north):
        P.append(h.part(s.ring([(a, f(o)) for a, o in ((21.9, 28.3), (20.3, 28.3), (14.9, 23.3), (15.9, 22.2), (21.9, 27.5))]), 0, 10.7))
        for i in range(8):                                         # stairs from the north-east side
            a1 = 21.9 - i * .8
            a0 = a1 - .8 if i < 7 else 15.4
            g = lambda a: 27.4 - (21.9 - a) * .88
            P.append(h.part(s.ring([(a, f(o)) for a, o in ((a0, 19.5), (a1, 19.5), (a1, g(a1)), (a0, g(a0)))]), 0, round(.45 * (i + 1), 2)))
    P += [h.part(s.ring([(-4.7, 19.5), (15.4, 19.5), (15.4, 23.7), (20.3, 28.3), (-4.7, 28.3)]), 0, 3.6),
          h.part(s.ring([(-4.7, -22.5), (15.4, -22.5), (15.4, -26.7), (16.8, -28), (-4.7, -28)]), 0, 3.6),
          [[b(-1, 15.5, -29.7, -28)], 0, 3.6, 1.5, 'skillion', 47, 0],          # ramp in the north loggia
          [[b(-4.7, 15.5, -31.3, -29.7)], 0, 2.1, 1.5, 'skillion', 227, 0],
          h.part(s.ring([(15.5, -28), (16.8, -28), (20.3, -31.3), (15.5, -31.3)]), 0, 2.1)]
    for o0, o1 in ((-30.5, -18.2), (-16.8, -10.3), (-8.7, 5.9), (7.6, 13.8), (15.5, 27.8)):
        P.append(h.part(b(-15.4, -8.7, o0, o1), 17.2, 17.7))
    for o0, o1 in ((-30.8, -22.7), (20, 27.8)):
        for a0, a1 in ((-2, 4), (5.5, 13), (14.8, 21.2)):
            P.append(h.part(b(a0, a1, o0, o1), 17.2, 17.7))
    for o0, o1 in ((-18, -7.7), (-6.9, 3.6), (4.4, 14.9)):
        P.append(h.part(b(2.2, 12.9, o0, o1), 17.2, 18.7))
        P.append(h.part(b(14.6, 21.2, o0, o1), 17.2, 17.7))
    for o0, o1 in ((-22.3, -18.4), (15.2, 19.3)):
        P.append(h.part(b(1.8, 13.3, o0, o1), 17.2, 18))
    return {'o': [b(-16.6, 21.9, -31.3, 28.3)], 'p': P, 'v': 290,
            'g': ['###.#######',
                  '###.#######',
                  '###.#######',
                  '#.#.#######',
                  '###.......#',
                  '#.#..###..#',
                  '###..###..#',
                  '###########',
                  '###########']}
