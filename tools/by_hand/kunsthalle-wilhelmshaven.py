"""Kunsthalle Wilhelmshaven, Adalbertstrasse 28: a low flat-roofed front of 1968 with an open porch and a long
concrete relief wall, and behind it to the north a windowless brick hall under seven glazed saw-tooth ridges.

Sources: Lower Saxony's open LoD2 building model and 1 m lidar surface (2021) for every wall line and roof level;
Esri satellite picture (the seven ridges); photographs of the street front from both ends (architektur-bildarchiv.de,
kunsthalle-wilhelmshaven.de, friesland-touristik.de).

Measured: hall 14.2 x 17.5 m, walls 5.9 m, ridges 7.1 m; front range 3.8 m; office end 4.65 m; platform 0.5 m.
Estimated: depth of the porch roof, the band of windows under the office roof, the low window strip beside the hall.

along runs with the street front, to the north (bearing 6.5); out runs to the street, east. Heights from the
pavement in front.
"""


def draw(h):
    s = h.site(6.5, 53.522111, 8.121333)
    P = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        P.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    box(3.9, 18.1, -16.2, 1.3, 0, 5.9)                        # the hall
    for i in range(7):
        a = 3.95 + 2.02 * i
        box(a, a + 2.0, -15.9, .7, 5.9, 7.1, 1.2, 'gabled')
    box(.7, 3.9, -6.4, 1.3, 0, 3.8)                           # front range
    box(.7, 14.1, 1.3, 5.7, 0, 3.8)                           # relief wall to the street
    box(14.1, 18.1, 1.3, 1.8, 0, 1.4)                         # low window strip
    box(-4.9, .7, -6.4, 3.2, 0, 3.8)
    box(-4.9, .7, 3.2, 5.7, 3.35, 3.8)                        # porch roof
    box(-4.9, .7, 3.2, 5.7, 0, .5)                            # platform and steps
    box(-4.3, 1.2, 5.7, 10.4, 0, .5)
    box(-4.3, 1.2, 10.4, 10.8, 0, .33)
    box(-4.3, 1.2, 10.8, 11.2, 0, .17)
    box(-11.4, -4.9, -6.4, 5.7, 0, 3.8)                       # office end
    box(-11.1, -6.4, -6.1, 5.3, 3.8, 4.3)
    box(-11.4, -6.1, -6.4, 5.6, 4.3, 4.65)
    o = s.ring([(-11.4, -6.4), (3.9, -6.4), (3.9, -16.2), (18.1, -16.2), (18.1, 1.8), (14.1, 1.8), (14.1, 5.7), (1.2, 5.7),
                (1.2, 11.2), (-4.3, 11.2), (-4.3, 5.7), (-11.4, 5.7)])
    return {
        'o': [o],
        'p': P,
        'v': 258,           # from the street, a little from the north, as the relief wall is known
        'g': ['.....#.#.#.',
              '....#######',
              '....#######',
              '###########',
              '#....######',
              '##.#.######'],
    }
