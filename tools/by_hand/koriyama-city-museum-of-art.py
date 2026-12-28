"""Koriyama City Museum of Art (TAK Associated Architects with Takahiko Yanagisawa, 1992): one long curved roof over a wall of glass.

Architects, year and the roof's length of about 100 m are given by the Agency for Cultural Affairs (bunka.go.jp/kindai). No measured heights are
open here. The plan is traced from two aerials that agree (Japan's mapping agency and Esri); OpenStreetMap's outline lies about 3 m west of
both. The roof's curve and the heights along the glass front are worked out from one photograph by fitting its camera to the plan: ridge about 13 m,
tall glass 8.9 m, lower glass 4.4 and 6.2 m, entrance box 3 m. Expect them within about a metre. Estimated by eye from other photographs
(fukushima-kenchikutanbou.jp, j-muse.or.jp, koriyama-fc.jp): the vaulted studio wing, the cafe pavilion, the covered walk, and the wing
towards the car park, whose basement is left out because the ground falls away there. Left out: the stone plaza and the bell sculpture.
`along` runs east (86.4 degrees), `out` runs south, down the length of the great roof.
"""

def draw(h):
    s = h.site(86.4, 37.39252, 140.42006)
    p = []
    def slope(a0, a1, o0, o1, z0, z1, base=0):
        """A slice whose roof runs from z0 at o0 to z1 at o1."""
        q = h.part(s.box(a0, a1, o0, o1), base, max(z0, z1), round(abs(z1 - z0), 2), 'skillion')
        q[5] = 176.4 if z1 < z0 else 356.4
        p.append(q)
    # The great roof, which climbs slowly from the north and turns down again at the south end.
    line = [(-61.5, 6.6), (-50, 7.7), (-39, 9), (-28, 10.4), (-18.5, 11.6), (-9, 12.5), (0, 13), (8, 13.1), (16, 12.8), (25.5, 12), (35, 11)]
    for (o0, z0), (o1, z1) in zip(line, line[1:]):
        slope(-24.4 if o0 > -19 else -21, -6.2, o0, o1, z0, z1)
    # The glass front: a tall strip under the roof, with a lower glass wall standing before it.
    p += [
        h.part(s.box(-6.2, -2.2, -24.5, 43.5), 0, 8.9),
        h.part(s.box(-11.5, -6.2, 35, 43.5), 0, 8.9),
        h.part(s.box(-2.2, -.4, -24.5, 8.7), 0, 4.4),
        h.part(s.box(-2.2, -.4, 8.7, 43.5), 0, 6.2),
        h.part(s.box(-6.2, -.4, -62, -24.5), 0, 4.4),
        h.part(s.box(-.4, 7, 8.7, 15.3), 0, 3),
        # The wing round the back.
        h.part(s.ring([(-35.4, -72.5), (0, -72.5), (0, -62), (-6.2, -62), (-6.2, -61.5), (-23, -61.5), (-23, -36.5), (-35.4, -36.5)]), 0, 5),
        # The glazed passage to the studios, the entrance box in the court, the cafe pavilion under its wide eaves.
        h.part(s.box(-.4, 37, -61, -58.4), 0, 3.8),
        h.part(s.box(-.4, 6.2, -55.6, -49.6), 0, 3.2),
        h.part(s.box(37, 42.5, -64.5, -60), 0, 3.6),
        h.part(s.box(42.5, 50.5, -65.5, -59.5), 0, 5),
        h.part(s.box(41, 53.5, -66.3, -56.8), 3.6, 4.3),
    ]
    for a in (43, 52):
        p.append(h.part(s.circle(a, -57.8, .6, 12), 0, 3.6))
    # The vaulted studio wing.
    arch = [(-76.5, 4.4), (-74, 5.4), (-71.4, 6.1), (-68.7, 6.4), (-66, 6.1), (-63.5, 5.4), (-61, 4.4)]
    for (o0, z0), (o1, z1) in zip(arch, arch[1:]):
        slope(6.5, 36, o0, o1, z0, z1)
    # The covered walk along the plaza.
    p.append(h.part(s.box(-.4, 91, -51.2, -46.6), 2.9, 3.5))
    for k in range(9):
        p.append(h.part(s.box(9 + 9.8 * k, 10.4 + 9.8 * k, -50, -49), 0, 2.9))
    o = [(-35.4, -72.5), (0, -72.5), (6.5, -72.5), (6.5, -76.5), (36, -76.5), (36, -64.5), (41, -64.5), (41, -66.3), (53.5, -66.3), (53.5, -56.8), (41, -56.8), (37, -58.4), (6.2, -58.4), (6.2, -51.2), (91, -51.2),
         (91, -46.6), (-.4, -46.6), (-.4, 8.7), (7, 8.7), (7, 15.3), (-.4, 15.3), (-.4, 43.5), (-11.5, 43.5), (-11.5, 35), (-24.4, 35), (-24.4, -18.5), (-21, -18.5), (-21, -36.5), (-35.4, -36.5)]
    mark = ['...####....',
            '.########..',
            '###########',
            '###########',
            '#.#.#.#.###',
            '#.#.#.#.###',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [s.ring(o)], 'p': p, 'v': 235, 'g': mark}
