"""Museo de Belas Artes da Coruna, Calle Zalaeta, A Coruna, by Manuel Gallego (project 1988, opened 1995): galleries
clad in dark aluminium standing on a granite base, behind the one range of the Capuchin convent that was kept. A glass
roofed street runs between the old range and the new building; a glass lantern rises from the middle of the galleries
and a smaller one from the east gallery.

Sources: the plans, two elevations, the section and photographs in Revista Arquitectura 298 (COAM, 1994), drawn before
the building was finished; the IGN's aerial photograph (PNOA) and lidar surface model; the Spanish Catastro (parcel
8826002); photographs of the convent front (Chen Hao,
Divisare 317885) and of the west front from Calle Zalaeta (waymarking.com WM144GY). Published: granite base 8 m high, a grid of
about 5.8 m. Measured on the elevations with that scale, and borne out by the lidar to about a metre: galleries 17.2 m,
service block along the north side 20.2 m, main lantern 21.9 m, east lantern 19.9 m, glazed street 14.7 m, convent
range 8 m at its eaves and 11.4 m at the top of its single slope. Estimated: the slope of the library's metal roof over
the west base (it is slightly curved) and the height of the stone posts and beam round the forecourt, set level with
the base as the west photograph suggests; the posts stand where the plan has them.
The heights count from the square on the west; the street on the north is about 1.6 m higher.

Left out: the Capuchin church that carries on the old front to the east (a parcel of its own, not the museum), and
the ramp and gates in the forecourt.

Frame: h.site(76) at the pin: `along` runs east-north-east with the convent front, `out` runs south-south-east towards
it, in metres.
"""


def draw(h):
    s = h.site(76)
    P = h.part
    B = s.box
    library = P(B(2.4, 7.9, -3.4, 21.5), 8, 11.6, 3.6, 'skillion')
    library[5] = 256
    convent = P(B(5.0, 47.5, 21.5, 27.8), 0, 11.4, 3.4, 'skillion')
    convent[5] = 166
    p = [
        P(B(2.2, 43.9, -8.4, 21.5), 0, 8),                     # granite base
        library,
        P(B(2.5, 31.4, -8.2, -3.4), 8, 20.2),                  # services along the north
        P(B(26.5, 34.0, -8.2, -3.4), 8, 21.2),
        P(B(7.9, 31.4, -3.4, -2.4), 8, 16.6),
        P(B(7.9, 31.4, -2.4, 15.9), 8, 17.8, 0.6, 'hipped'),   # main galleries
        P(B(14.0, 20.0, 3.5, 9.8), 17, 19.7),                  # lantern: drum, glass
        P(B(14.9, 19.2, 4.5, 8.8), 19.7, 21.9),
        P(B(31.4, 43.7, -8.2, 15.9), 8, 17.8, 0.6, 'hipped'),  # east gallery
        P(B(35.8, 39.1, 0.5, 8.0), 17, 19.9),
        P(B(7.9, 43.9, 15.9, 21.5), 8, 14.7),                  # glazed street
        convent,
        # the frame round the forecourt
        P(B(-13.4, 2.2, -2.7, -1.9), 7.1, 8),
        P(s.ring([(-13.4, -1.9), (-12.6, -1.9), (-11.5, 20.7), (-12.3, 20.7)]), 7.1, 8),
    ]
    p += [P(B(a - 0.4, a + 0.4, o - 0.4, o + 0.4), 0, 7.1)
          for a, o in [(-13.0, -2.3), (-7.3, -2.3), (-1.4, -2.3), (-12.7, 3.4), (-12.4, 9.1), (-12.2, 14.7), (-11.9, 20.3)]]
    return {
        'o': [s.ring([(2.2, -8.4), (43.9, -8.4), (43.9, 21.5), (47.5, 21.5), (47.5, 27.8), (5.0, 27.8), (5.0, 21.5), (2.2, 21.5)])],
        'p': p,
        'v': 35,   # from the corner of the square: the old range on the right, the metal galleries behind
        'g': [
            '....###....',
            '##..#.#....',
            '##########.',
            '##.......#.',
            '##.......#.',
            '##.......##',
            '###########',
            '#.........#',
            '#.#.#.#.#.#',
            '#.........#',
            '###########',
        ],
    }
