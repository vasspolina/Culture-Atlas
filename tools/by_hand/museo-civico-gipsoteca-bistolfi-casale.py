"""Museo Civico e Gipsoteca Bistolfi, Casale Monferrato: the former convent of the Augustinians of Santa Croce (15th
century), plain tiled wings of two tall storeys along Via Cavour and round two cloisters, with a long wing running back.

Plan: the outlines in OpenStreetMap, which fit the region's aerials of 2018 and 2024 (Regione Piemonte) at the cloisters;
the wing on the street is 2 m deeper in both aerials than in the outline and is drawn so. Roofs read from the aerials.
Height: measured in one photograph down Via Cavour (Wikipedia's article) from two walkers and the vanishing lines: eaves
9.3 m above the street, give or take half a metre. Photographs of both cloisters (exibart.com, ilmonferrato.it,
monferrato.org, parcopopiemontese.it) show the eaves of the wings meeting at one level. The region's own map gives one
height for the whole block, 6 m, set by rule and not measured. Estimated: all roof slopes, and the eaves of the long
back wing, which the aerials show a step lower (8.3 m). The arcades
are open on the sides where a photograph shows them open: three of the large cloister, the south and west of the small one,
whose other two sides are walled up. Their bays are counted in the photographs where seen (the gate is the fifth from the
west, four follow it; five on the west of the small cloister) and spaced evenly; the other sides are given five. Arches are drawn
as level openings, 4.4 and 4 m high, read against the eaves; the depth of the walks, 3 m, is estimated. Left out: the
former church to the west (now shops), the library's Palazzo Langosco to the south, the glass shelter in the small cloister.
`along` runs east down Via Cavour; `out` runs south, into the convent.
"""
B = 99


def draw(h):
    s = h.site(B, 45.13510, 8.45150)
    part = h.part

    def lean(pts, low, high, turn):        # a roof plane falling towards B + turn
        q = part(s.ring(pts), low, high, round(high - low, 2), 'skillion')
        q[5] = round((B + turn) % 360, 1)
        return q

    e, r, t = 9.3, 10.6, 11.7
    u, v = 4.4, 4.0                        # the walls start here over the two arcades, large cloister and small
    p = [  # ground floor, set back 3 m behind the arcades
         part(s.ring([(-24.8, 4.0), (7, 4.3), (44.3, 6.6), (44, 10.4), (10.3, 8.2), (10.3, 11.42), (-24.8, 10.6)]), 0, u),
         part(s.box(.7, 10.3, 7, 31.5), 0, u),
         part(s.box(10.3, 13.3, 28.3, 31.5), 0, u),
         part(s.ring([(41.3, 10), (43.9, 10), (42.2, 34.8), (33.5, 34), (34, 28.3), (41.3, 28.3)]), 0, u),
         part(s.box(-24.8, -17, 8, 38.6), 0, v),
         part(s.box(-17, .7, 27.7, 38.6), 0, v),
         # the walls above
         part(s.ring([(-24.8, 4.0), (7, 4.3), (44.3, 6.6), (43.6, 13.5), (38.3, 13.2), (13.5, 11.5), (-24.8, 10.6)]), u, e),
         part(s.box(.7, 13.3, 7, 31.5), u, e),
         part(s.ring([(38.3, 13), (43.6, 13), (42.2, 34.8), (33.5, 34), (34, 28.3), (38, 28.3)]), u, e),
         part(s.box(-24.8, -14, 8, 38.6), v, e),
         part(s.box(-14, .7, 24.7, 38.6), v, e),
         part(s.box(1, 13.2, 31.5, 61), 0, 8.3),
         # the roof on the street, in two lengths because the street bends
         lean([(-24.8, 3.7), (7, 4.0), (7, 7.5), (-24.8, 7.2)], e, r, 270.5),
         lean([(-24.8, 7.2), (3.9, 7.5), (.7, 10.9), (-24.8, 10.7)], e, r, 90.5),
         lean([(7, 4.0), (44.3, 6.3), (44.1, 9.8), (7, 7.5)], e, r, 273.5),
         lean([(10.2, 7.7), (44.1, 9.8), (43.9, 13.5), (13.4, 11.5)], e, r, 93.5),
         # the wing between the cloisters
         lean([(3.9, 7.5), (10.2, 7.7), (7, 10.6)], r, t, 270),
         lean([(.5, 10.9), (3.9, 7.5), (7, 10.6), (7, 31.5), (.5, 31.5)], e, t, 180),
         lean([(13.5, 11.5), (10.2, 7.7), (7, 10.6), (7, 31.5), (13.5, 31.5)], e, t, 0),
         # its lower length at the back
         lean([(.7, 31.5), (7, 31.5), (7, 61.2), (.7, 61.2)], 8.3, 10.6, 180),
         lean([(13.5, 31.5), (7, 31.5), (7, 61.2), (13.5, 61.2)], 8.3, 10.6, 0),
         # round the small cloister: south side and west side
         lean([(-14, 24.5), (.5, 24.5), (7, 31.5), (-24.9, 31.5)], e, t, 270),
         lean([(-25, 38.8), (.7, 38.8), (.7, 31.5), (-24.9, 31.5)], e, t, 90),
         lean([(-24.9, 10.6), (-13.8, 10.6), (-13.8, 24.5), (-24.9, 31.5)], e, t, 0),
         # the east side of the large cloister
         lean([(38, 13.4), (43.6, 13.4), (42.2, 34.8), (38, 34.5)], e, r, 180),
         lean([(33.4, 28), (38, 28), (38, 34.5), (33.4, 34.2)], e, r, 270)]
    # the columns: brick ones round three sides of the large cloister, round stone ones on two sides of the small
    brick = [(12.95, 11.1), (38.65, 12.85)]                                                       # its two corners
    brick += [(12.95 + 25.7 * i / 9, 11.1 + 1.75 * i / 9) for i in range(1, 9)]                    # along the street
    brick += [(12.95, 11.1 + 17.2 * i / 5) for i in range(1, 5)] + [(38.65 - .05 * i, 12.85 + 15.5 * i / 5) for i in range(1, 5)]
    p += [part(s.box(a - .3, a + .3, o - .3, o + .3), 0, u) for a, o in brick]
    stone = [(-14.3, 25.0)] + [(-14.3, 10.6 + 14.4 * i / 5) for i in range(1, 5)] + [(-14.3 + 15 * i / 5, 25.0) for i in range(1, 5)]
    p += [part(s.circle(a, o, .28, 10), 0, v) for a, o in stone]
    outline = s.ring([(-24.8, 4.0), (7, 4.3), (44.3, 6.6), (42.2, 34.8), (33.5, 34), (34, 28.3), (38, 28.3), (38.3, 13.2), (13.5, 11.5),
                      (13.3, 31.5), (13.2, 61), (1, 61), (.7, 38.6), (-24.8, 38.6)])
    mark = ['...........',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#..#...#..#',
            '.#..###..#.',
            '.#..#.#..#.',
            '.#..#.#..#.']
    # Seen from above the large cloister, from the south-east.
    return {'o': [outline], 'p': p, 'v': 315, 'g': mark}
