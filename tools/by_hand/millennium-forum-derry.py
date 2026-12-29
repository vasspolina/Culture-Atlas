"""Millennium Forum, Derry: a 1,000-seat theatre inside the city walls, on a sloping site between Newmarket Street and East Wall (the quantity
surveyor's page, sammon.eu, describes the scheme: theatre, piazza, shops and rehearsal rooms on one confined plot).

At the south corner stands the foyer drum, an oval of pale stone lifted on glass, under a wide copper-edged roof with a curved crown. A copper-clad
block with a glass roof stands beside it, with a row of shops in front on the piazza; behind come the fan-shaped auditorium and the taller stage
house, and a long stone range follows the city wall.
Plan: OpenStreetMap's outline, which the aerial confirms, and the roofs off the aerial (Esri, December 2026).
Heights are estimates: the drum (walls from 6 to 17 m, crown 21.5 m) from its proportions in two photographs, close to the 18 m OpenStreetMap
gives; the others from the photographs and from how far each roof shifts between two dated aerials (copper block 13 m, stage house 18.5 m, auditorium
11.5 m, range on the wall 10.5 m). The ground is drawn level at the drum's foot; in truth it falls about a storey to the north-east.
Left out: lettering, lamps, the city wall and the building that adjoins the stage house to the north-east.
`along` runs north-east (bearing 45), `out` south-east towards East Wall, from 54.99594 N, 7.31962 W.
"""
import math


def draw(h):
    s = h.site(45, 54.99594, -7.31962)
    ring = lambda pts, base, top, roof=0, shape='': h.part(s.ring(pts), base, top, roof, shape)

    def oval(a, b, n=36):
        """The drum's oval, its long axis turned 22 degrees towards the wall."""
        c, d = math.cos(math.radians(-22)), math.sin(math.radians(-22))
        t = [2 * math.pi * i / n for i in range(n)]
        return [(-13.2 + a * math.cos(x) * c - b * math.sin(x) * d, 33.5 + a * math.cos(x) * d + b * math.sin(x) * c) for x in t]

    # The drum: steps, the glass foyer, a column under the front, the stone oval, the wide roof and its crown
    p = [ring(oval(12.4, 5), 0, 1.2), ring(oval(10.8, 4.5), 1.2, 6), h.part(s.circle(-23.9, 37.8, .45, 12), 0, 6)]
    p += [ring(oval(13, 5.4), 6, 17), ring(oval(14.2, 6.5), 17, 18.7), ring(oval(10.5, 4.6), 18.7, 21.5, 2.8, 'dome')]
    # The shops on the piazza, their roof rising from the front, and the glass porch beside the drum
    shops = ring([(-24.5, -4.9), (-16.6, -4.9), (-16.6, 25.2), (-24.5, 25.2)], 0, 10, 1.6, 'skillion')
    shops[5] = 225
    p += [shops, ring([(-21.5, 25.2), (-14, 25.2), (-17, 28), (-21.5, 30.3)], 0, 5.5)]
    # The copper block and its glass roof
    p.append(ring([(-16.6, -8.4), (6, -8.4), (6, 17.5), (0.3, 20.7), (-7.5, 24.7), (-16.6, 24.7)], 0, 13))
    p.append(ring([(-9.2, -5.5), (.3, -5.5), (.3, 21), (-9.2, 21)], 13, 15.3, 2.3, 'gabled'))
    # The long range on East Wall, round the back of the auditorium
    p.append(ring([(6, -8.4), (26.1, -8.4), (33.3, 18.2), (34.2, 21.2), (8.5, 31), (-2, 35), (-7.5, 24.7), (.3, 20.7), (6, 17.5)], 0, 10.5))
    p.append(ring([(6.3, 6), (7, -1.5), (13.5, -3.6), (27, -1), (29.3, 12), (19, 19.6), (11.4, 20.7), (8.8, 15)], 10.5, 11.7))
    # The stage house and the lower rooms at its foot
    p += [ring([(26.6, -5), (38.6, -7), (42.2, 13.6), (30.7, 16)], 0, 18.5), ring([(26.1, -9.5), (42.3, -9.4), (47.9, 15.2), (33.3, 18.2)], 0, 10)]

    o = [(-24.5, -4.9), (-16.6, -4.9), (-16.6, -8.4), (26.1, -8.4), (26.1, -9.5), (42.3, -9.4), (47.9, 15.2), (33.3, 18.2), (34.2, 21.2), (8.5, 31), (-1, 34.6)]
    o += [(-3, 35.5), (-10, 39), (-17, 41), (-22, 41.6), (-25, 40), (-24.8, 36.5), (-21.5, 31.5), (-21.5, 25.2), (-24.5, 25.2)]
    # The drum under its wide roof, on the glass foyer, the copper block at its left.
    mark = ['....#####..',
            '..#########',
            '..#########',
            '...#######.',
            '##.#######.',
            '##.#######.',
            '##.#.....#.',
            '##.#######.',
            '##..#.#.#..',
            '##..#.#.#..',
            '##.#######.']
    return {'o': [s.ring(o)], 'p': p, 'v': 12, 'g': mark}
