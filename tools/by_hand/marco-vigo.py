"""MARCO, Museo de Arte Contemporanea de Vigo, Rua do Principe: the old court house and prison, by Jose Maria Ortiz
(sources give 1861 and 1880), turned into a museum by Salvador Fraga Rivas, Francisco Javier Garcia-Quijada Romero and
Manuel Portoles Sanjuan and opened in 2002.

A hexagon of two-storey ranges closes round a panopticon: a drum in the middle, three cell wings running out from it
to the ranges, and glass-roofed halls in what were the yards between them. The street front has a stone centre with a
raised attic and a clock, at the top of a flight of steps.

Sources: photographs of the front on inspain.org and waymarking.com (WM15P90, two views: the front square on, and the
length of the street side); the IGN's aerial photograph (PNOA), which shows the whole roof; the Spanish Catastro's
building parts; the IGN's 5 m surface model. Measured: the outline (Catastro), the roofs (aerial), the levels, to
about a metre: 13 m to the ridge above Rua do Principe, 11 m at the back, where the ground is 3 m higher, and 18 m to
the top of the drum. Estimated: eaves, the halls' glass at 10 m, the attic and clock from the photograph, the steps'
width and depth. The museum's annex across the yard behind is not drawn.

Frame: h.site(117.4) at the pin: `along` runs south-east with Rua do Principe, `out` runs south-west to the back, in
metres.
"""
import math


def draw(h):
    s = h.site(117.4)
    P = h.part
    r = s.ring
    ca, co = -4.9, -7.2        # centre of the drum

    def slope(pts, top, roof, down):
        q = P(r(pts), 0, top, roof, 'skillion')
        q[5] = down % 360
        return q

    def wing(end_a, end_o, w, top, roof):
        L = math.hypot(end_a - ca, end_o - co)
        x, y = (end_a - ca) / L, (end_o - co) / L
        k = w / 2
        return P(r([(ca + 8 * x - k * y, co + 8 * y + k * x), (end_a - k * y, end_o + k * x),
                    (end_a + k * y, end_o - k * x), (ca + 8 * x + k * y, co + 8 * y - k * x)]), 0, top, roof, 'gabled')
    p = [
        # street range and its two short returns
        P(s.box(-38.1, 28.0, -24.2, -11.0), 0, 13.2, 2.4, 'hipped'),
        P(s.box(22.0, 28.0, -11.0, 7.6), 0, 12.2, 1.4, 'gabled'),
        P(s.box(-38.1, -31.6, -11.0, 7.6), 0, 12.2, 1.4, 'gabled'),
        # three ranges at the back, roofs falling outward
        slope([(28.0, 7.6), (28.0, 12.4), (15.7, 29.7), (12.6, 23.1)], 11.4, 1.0, 117.4 + 35),
        P(r([(22.0, 7.6), (28.0, 7.6), (12.6, 23.1)]), 0, 11.2),
        slope([(-23.2, 30.2), (15.7, 29.7), (12.6, 23.1), (-18.8, 23.1)], 11.4, 1.0, 207.4),
        slope([(-38.3, 9.1), (-23.2, 30.2), (-18.8, 23.1), (-31.6, 7.6)], 11.4, 1.0, 297.4 - 35),
        P(r([(-38.3, 9.1), (-31.6, 7.6), (-38.1, 7.6)]), 0, 11.2),
        # glass-roofed halls in the old yards
        P(r([(-31.6, -11.0), (22.0, -11.0), (22.0, 7.6), (12.6, 23.1), (-18.8, 23.1), (-31.6, 7.6)]), 0, 9.8),
        # cell wings
        wing(-4.6, 23.5, 8.0, 12.4, 1.2),
        wing(19.5, 9.0, 7.6, 12.4, 1.2),
        wing(-29.0, 9.0, 7.6, 12.4, 1.2),
        # drum, and the raised room in the middle of it
        P(s.circle(ca, co, 10.0, 40), 0, 14.6, 0.8, 'cone'),
        P(s.circle(ca, co, 5.4, 28), 0, 18.0, 2.0, 'cone'),
        # attic and clock over the entrance
        P(s.box(-9.0, 1.0, -24.5, -23.3), 0, 12.6),
        P(s.box(-7.6, -0.4, -24.5, -22.6), 12.6, 13.6),
        P(s.box(-5.0, -3.0, -24.4, -23.2), 13.6, 16.0),
    ]
    for i in range(4):          # the steps
        p.append(P(s.box(-15.0 - i * 0.8, 7.0 + i * 0.8, -25.4 - i * 0.9, -24.2), 0, 1.6 - i * 0.4))
    return {
        'o': [r([(-38.1, -24.2), (28.0, -24.2), (28.0, 12.4), (15.7, 29.7), (-23.2, 30.2), (-38.3, 9.1)])],
        'p': p,
        'v': 207,
        'g': [
            '.....#.....',
            '....###....',
            '....#.#....',
            '...#####...',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
