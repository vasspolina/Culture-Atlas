"""Le Forum, Rue Pont d'Avroy 14, Liege: a 1922 theatre by Jean Lejaer inside a city block, entered through a narrow house of 1891.

The house with the lit canopy stands on the street; behind it, one after another, come the foyer block, the auditorium and
the stage tower.
Sources: outlines from OpenStreetMap; the 2024 Walloon aerial; architect, dates and two street photographs from the theatre's
own centenary press kit (leforum.be); interiors on cirkwi.com.
Beside it, the lower house with the ticket office.
Measured (Walloon 0.5 m lidar of 2021-22): house 18.9 m, ticket office 12.3 m, link 17.3 m, foyer 19.7 and 23.9 m, auditorium 22.2 m falling to
19.5 m along both sides, stage tower 25.5 m.
Judged from the roofs, not from a plan: which block holds the foyer, the auditorium and the stage. Estimated: the house's
eaves at 15.2 m.
Left out: the entrance canopy, solar panels, and the Churchill cinema's own front on Rue du Mouton Blanc, joined on the north.
`along` runs from the hall to the street (bearing 122), `out` to its right, south-west, from the record's pin.
"""


def draw(h):
    s = h.site(122, 50.64085, 5.57023)
    P = h.part
    def slope(pts, top, fall, bearing):
        q = P(s.ring(pts), 0, top, fall, 'skillion')
        q[5] = bearing
        return q
    house = [(7.6, -1.9), (3.8, 5.5), (-4.2, 1.5), (-.4, -5.9)]
    link = [(-.4, -5.9), (-4.2, 1.5), (-10.2, -3.1), (-7.6, -8.3), (-3.8, -6.1)]
    foyer = [(-32.7, -7.3), (-21.6, -29.7), (-8.2, -23.2), (-19.2, -.6)]
    side = [(-19.2, -.6), (-8.2, -23.2), (-6.6, -22), (-4.5, -21), (-7.3, -15.6), (-4.6, -14.3), (-7.6, -8.3), (-11.2, -1), (-13.1, -2), (-15, 1.5)]
    stage = [(-53.3, -22.5), (-66.9, -28.7), (-59.1, -44), (-46.1, -37.3)]
    # The auditorium: its flat middle and the two sloping edges
    a, b, c, d = (-55.2, -18.6), (-32.7, -7.3), (-21.6, -29.7), (-44.2, -41.5)
    mix = lambda p, q, f: (p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f)
    a1, b1, a2, b2 = mix(a, d, .24), mix(b, c, .24), mix(a, d, .8), mix(b, c, .8)
    office = [(10.5, -7.7), (7.6, -1.9), (-.4, -5.9), (.3, -12.5)]
    p = [P(s.ring(office), 0, 12.3),
         P(s.ring(house), 0, 15.2),
         P(s.ring([(6.3, -2.6), (2.5, 4.8), (-4.2, 1.5), (-.4, -5.9)]), 15.2, 18.9),
         P(s.ring(link), 0, 17.3),
         P(s.ring(side), 0, 19.7),
         P(s.ring(foyer), 0, 23.9),
         P(s.ring([a1, b1, b2, a2]), 0, 22.2),
         slope([a, b, b1, a1], 22.2, 2.7, 238.7),
         slope([a2, b2, c, d], 22.2, 2.7, 58.7),
         P(s.ring(stage), 0, 25.5)]
    # The entrance house: mansard with its dormer, tall windows, the canopy's arch over the door.
    mark = ['..#####..',
            '.#######.',
            '#########',
            '#.#...#.#',
            '#.#...#.#',
            '#########',
            '#.#...#.#',
            '#########',
            '##.....##',
            '#.......#']
    whole = [(10.5, -7.7), (3.8, 5.5), (-4.2, 1.5), (-10.2, -3.1), (-11.2, -1), (-13.1, -2), (-15, 1.5), (-32.7, -7.3), (-55.2, -18.6), (-53.3, -22.5), (-66.9, -28.7), (-59.1, -44),
             (-46.1, -37.3), (-44.2, -41.5), (-21.6, -29.7), (-8.2, -23.2), (-4.5, -21), (-7.3, -15.6), (-4.6, -14.3), (-7.6, -8.3), (-3.8, -6.1), (-.4, -5.9), (.3, -12.5)]
    return {'o': [s.ring(whole)], 'p': p, 'v': 315, 'g': mark}
