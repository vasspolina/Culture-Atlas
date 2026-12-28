"""Palazzo Chigi, Ariccia: a long block on the piazza with a square pavilion at each corner, an open court at the back between two deep wings, and a
belvedere tower of two unequal parts rising from the roof on the right.

Measured: the outside plan, from the Lazio region's 1:5,000 map of 2014. OpenStreetMap follows an aerial that leans and lies about 3 m too far west, so
the map is used; the court and the belvedere are placed from the region's aerials of 2020 and 2017, corrected for their lean, within about 1 m.
Worked out from cameras fitted to two photographs of the front, which agree within about 1 m, for the region's data gives no heights here: eaves 17.5
above the street, string course 8.6, belvedere 28 to the eaves of its taller part and 26.3 of the lower one.
Estimated: roof slopes (compared with a drone photograph of the back), depth of the arcade on the court. The ground falls into the valley on the west and
north, where one to two more storeys show; a flat map cannot show that. Left out: chimneys, the obelisk, the park walls.

`along` runs south-east (bearing 122) with the front, `out` south-west to the piazza.
"""


def draw(h):
    s = h.site(122, 41.721624, 12.67218)
    r, b, part = s.ring, s.box, h.part
    E, P = 17.5, 17.8                                   # eaves of the wings, of the pavilions
    f0, f1 = -20.5, 41.7                                # the front between its pavilions
    c0, c1, co = 1.6, 21.6, -1.5                        # the court
    pav = [(-33.8, f0, 6.5, 18.7), (f1, 54, 6.5, 18.7), (-33.8, f0, -20.7, -8.5), (41, 54, -20.7, -8.5)]
    p = [part(b(-28.5, c0, -15, 12.7), 0, E), part(b(c1, 48.2, -15, 12.7), 0, E), part(b(c0, c1, 3, 12.7), 0, E), part(b(c0, c1, co, 3), 7.2, E)]
    p += [part(b(*q), 0, P) for q in pav]
    # roofs, a little beyond the walls
    e = .9
    rng = part(b(-12, 34, co - e, 12.7 + e), E, 20.3, 2.8, 'gabled')
    rng[5] = 32                                         # it falls to the front and to the court
    p += [part(b(-28.5 - e, c0 + e, -15 - e, 12.7 + e), E, 22, 4.5, 'hipped'), part(b(c1 - e, 48.2 + e, -15 - e, 12.7 + e), E, 22, 4.5, 'hipped'), rng]
    p += [part(b(a - e, A + e, o - e, O + e), P, 20.6, 2.8, 'pyramidal') for a, A, o, O in pav]
    # belvedere
    p += [part(b(26.8, 37.2, -4.7, 5.7), E, 28), part(b(26, 38, -5.5, 6.5), 28, 30.6, 2.6, 'pyramidal'),
          part(b(37.2, 46, -4.4, 5.2), E, 26.3), part(b(37.2, 46.8, -5.2, 6), 26.3, 28.2, 1.9, 'hipped')]
    # the court, level with the ground floor, and the five arches of its arcade
    p.append(part(b(-5.5, 26, -22.5, co), 0, 1))
    w = (c1 - c0) / 5
    p += [part(b(c0 + i * w - .6, c0 + i * w + .6, co, co + 1.1), 1, 7.2) for i in range(1, 5)]
    # the doorway with its balcony, up a few steps
    p += [part(b(5, 16.2, 12.7, 17), 0, .5), part(b(6.5, 14.7, 12.7, 15.6), 0, 1),
          part(b(8.1, 9.2, 12.7, 14), 1, 7.4), part(b(12, 13.1, 12.7, 14), 1, 7.4), part(b(7.8, 13.4, 12.7, 14.3), 7.4, 8.6)]
    out = [(-33.8, 18.7), (-33.8, 6.5), (-28.5, 6.5), (-28.5, -8.5), (-33.8, -8.5), (-33.8, -20.7), (f0, -20.7), (f0, -15), (-5.5, -15), (-5.5, -22.5), (26, -22.5),
           (26, -15), (41, -15), (41, -20.7), (54, -20.7), (54, -8.5), (48.2, -8.5), (48.2, 6.5), (54, 6.5), (54, 18.7), (f1, 18.7), (f1, 12.7), (f0, 12.7), (f0, 18.7)]
    return {'o': [r(out)], 'p': p, 'v': 50,
            'g': ['......###..',
                  '......####.',
                  '......####.',
                  '###########',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#####.#####',
                  '#####.#####']}
