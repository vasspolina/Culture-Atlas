"""Scuola Dalmata di San Giorgio degli Schiavoni, Calle dei Furlani, Venice: a two-storey hall on the canal under one gabled roof, with a white stone front of
three bays that rises in the middle to a pediment between two curved shoulders, and a small open belfry on the canal wall.

Plan: OpenStreetMap's outline (12.9 m wide at the front, the canal wall slanting), whose steps are the front's own pilasters; Veneto's survey and 2024 aerial agree. No survey
of heights is open for Venice. Heights are worked out from a photograph square on to the front, whose camera was found from those pilasters: cornice between
the floors 5.8 m, main cornice 10.1, foot of the pediment 13.4, its tip 15.2 (residuals of a few pixels, about 0.1 m). The ridge line is from the aerial.
Estimated: the roof behind the front (eaves 9.7 m, just under the cornice as photographs from the bridge show; ridge 11.9) and the belfry's height, 13.4 m.
Left out: the house joined to its north side, the urns and carving, the dormer behind the belfry.

`along` runs east, `out` south to the front, which stands at out 13.
"""


def draw(h):
    s = h.site(90, 45.43628, 12.34594)
    r, b, part = s.ring, s.box, h.part

    def lean(ring, low, high, falls):
        q = part(r(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = falls
        return q
    p = [part(r([(-8.2, 1.3), (7.8, 1.3), (8.1, 12.6), (-4.8, 12.7), (-6.1, 9), (-7.6, 4.4)]), 0, 9.7),
         lean([(-8.2, 1.3), (.6, 1.3), (.6, 12.6), (-4.8, 12.7), (-6.1, 9), (-7.6, 4.4)], 9.7, 11.9, 270), lean([(.6, 1.3), (7.8, 1.3), (8.1, 12.6), (.6, 12.6)], 9.7, 11.9, 90)]
    # front: wall, middle bay a little forward, two cornices
    p += [part(r([(-4.8, 12.6), (8.1, 12.3), (8.1, 12.8), (-4.8, 13.2)]), 0, 10.1), part(r([(-1.1, 12.6), (4.4, 12.4), (4.4, 13), (-1.1, 13.3)]), 0, 10.1),
          part(r([(-5.1, 12.6), (8.4, 12.3), (8.4, 13.2), (-5.1, 13.6)]), 5.5, 5.8), part(r([(-5.2, 12.6), (8.5, 12.3), (8.5, 13.3), (-5.2, 13.7)]), 9.7, 10.1)]
    # shoulders, middle and pediment
    p += [lean([(-4.6, 12.5), (-1.1, 12.5), (-1.1, 13), (-4.6, 13)], 10.3, 12.3, 270), lean([(4.4, 12.4), (7.9, 12.3), (7.9, 12.8), (4.4, 12.9)], 10.3, 12.3, 90),
          part(b(-4.6, -1.1, 12.5, 13), 10.1, 10.3), part(b(4.4, 7.9, 12.3, 12.8), 10.1, 10.3),
          part(b(-1.1, 4.4, 12.3, 13.1), 10.1, 13.4),
          lean([(-1.4, 12.2), (1.65, 12.2), (1.65, 13.4), (-1.4, 13.4)], 13.4, 15.2, 270), lean([(1.65, 12.2), (4.7, 12.2), (4.7, 13.4), (1.65, 13.4)], 13.4, 15.2, 90)]
    # belfry on the canal wall: three piers and their cap
    w = lambda o: -4.8 - (12.7 - o) * .351
    for o in (9.2, 10.2, 11.2):
        p.append(part(r([(w(o), o), (w(o) + .6, o), (w(o + .4) + .6, o + .4), (w(o + .4), o + .4)]), 9.7, 12.6))
    p.append(part(r([(w(9) - .1, 9), (w(9) + .7, 9), (w(11.8) + .7, 11.8), (w(11.8) - .1, 11.8)]), 12.6, 13.4))
    return {'o': [r([(-8.2, 1.3), (7.8, 1.3), (8.1, 12.8), (4.4, 13), (-1.1, 13.3), (-4.8, 13.2), (-6.1, 9), (-7.6, 4.4)])], 'p': p, 'v': 15,
            'g': ['.....#.....',
                  '...#####...',
                  '...##.##...',
                  '.#########.',
                  '###########',
                  '#..#...#..#',
                  '#..#.#.#..#',
                  '###########',
                  '#..#...#..#',
                  '#..#.#.#..#',
                  '####.#.####']}
