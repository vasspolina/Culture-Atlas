"""La Boverie, Parc de la Boverie 3, Liege: the fine arts palace of the 1905 world's fair, extended by Rudy Ricciotti with p.HD (opened 2016).

A long stone hall with a cross wing, four domed corner pavilions, a taller domed rotunda facing the park, and on the river
side Ricciotti's flat glass hall raised on columns.
Sources: plan from OpenStreetMap; the 2024 Walloon aerial; photographs on wbarchitectures.be, archiweb.cz and pss-archi.eu;
dates and architects as given by wbarchitectures.be and archiweb.cz.
Measured (Walloon 0.5 m lidar of 2021-22): ridges 16.9 m, main eaves 14.3 m, side roofs 13.6 falling to 11.8 m, pavilions
12.4 m with domes to 18.5 m, rotunda wall 18.3 m and dome to 24.8 m, glass hall 10.5 m.
Estimated: the glass hall's floor, 2 m over the palace's own ground (from a photograph), and the place of its columns.
In life the ground falls about 2 to 4 m towards the river; here it is level. Left out: statues, balustrades, entrance steps.
`along` runs north down the hall (bearing 350.9), `out` runs east to the river, from the record's pin.
"""


def draw(h):
    s = h.site(350.9, 50.62747222, 5.57738889)
    P = h.part
    def slope(a0, a1, o0, o1, top, fall, bearing):
        q = P(s.box(a0, a1, o0, o1), 0, top, fall, 'skillion')
        q[5] = bearing
        return q
    west, east = 260.9, 80.9
    p = [  # main hall and the taller stone fronts at its two ends
         P(s.box(-41.6, 38.6, 0, 13.9), 0, 16.9, 2.6, 'hipped'),
         P(s.box(-44.4, -41.6, .4, 14.5), 0, 16.2),
         P(s.box(38.6, 41.8, -1.1, 13.8), 0, 16.2),
         # side galleries: park side, with the low terrace before them, and river side
         slope(-31.2, -10.1, -9.6, 0, 13.4, 1.4, west), slope(5.5, 26.4, -9.6, 0, 13.4, 1.4, west),
         P(s.box(-31.2, -10.1, -13.2, -9.6), 0, 3.4), P(s.box(5.5, 26.4, -13.2, -9.6), 0, 3.4),
         slope(-31.2, -9.7, 13.9, 24.2, 13.6, 1.9, east), slope(6, 27, 13.9, 23.3, 13.6, 1.8, east),
         # cross wing: two pitched halves either side of its ridge, and the block behind the rotunda
         slope(-9.7, -1.9, -4, 27.6, 16.9, 2.5, 170.9), slope(-1.9, 6, -4, 27.6, 16.9, 2.5, 350.9),
         P(s.box(-10.1, 5.5, -13.2, -4), 0, 16.5),
         P(s.circle(-2.3, -11.9, 6.2), 0, 18.3), P(s.circle(-2.3, -11.9, 5.4), 18.3, 24.8, 6.5, 'dome')]
    for a0, a1, o0, o1, a, o in ((-41.7, -31.2, -13.2, 0, -36.5, -8.3), (26.4, 36.7, -13.2, 0, 31.6, -8.5), (-41.3, -31.2, 13.9, 28, -36, 22.7), (27, 37.3, 13.9, 27.4, 32.3, 20.9)):
        p += [P(s.box(a0, a1, o0, o1), 0, 12.4), P(s.circle(a, o, 4.5), 12.4, 14.2), P(s.circle(a, o, 4.2), 14.2, 18.5, 4.3, 'dome')]
    # The glass hall on the river side
    g0, g1 = [(-30.4, 28), (-9.6, 28), (6, 28), (26.6, 28)], [(26.8, 49.6), (-30.2, 50.4)]
    p += [P(s.ring(g0 + g1), 2, 10.1), P(s.ring([(-31.2, 24.3), (-9.7, 24.1), (-9.6, 27.7), (6, 27.5), (6, 23.4), (27, 23.3), (27.4, 50.1), (-30.8, 51)]), 10.1, 10.5),
          P(s.box(-30.6, -9.7, 24.2, 28), 2, 10.1), P(s.box(6, 26.8, 23.3, 28), 2, 10.1)]
    for i in range(13):
        a = -29 + 4.55 * i
        p += [P(s.box(a - .25, a + .25, o - .25, o + .25), 0, 2) for o in (40, 48.4)]
    # The end front: raised centre between two domes, the glass hall to its right.
    mark = ['....##.....',
            '.#..##..#..',
            '###.##.###.',
            '##########.',
            '#.##..##.#.',
            '#.##..##.##',
            '#.##..##.##',
            '##########.',
            '##########.']
    whole = [(-44.4, .4), (-41.7, .3), (-41.7, -13.2), (-8.4, -13.2), (-6.5, -16.4), (-2.3, -18.1), (2, -16.4), (3.9, -13.2), (36.7, -13.2), (36.9, -1.1), (41.8, -1.1), (41.8, 13.8), (37.2, 13.9),
             (37.3, 27.3), (27, 27.4), (27.4, 50.1), (-30.8, 51), (-31.1, 28), (-41.3, 28), (-41.3, 14.5), (-44.4, 14.5)]
    return {'o': [s.ring(whole)], 'p': p, 'v': 322, 'g': mark}
