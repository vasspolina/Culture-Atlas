"""Palais des Archeveques, Narbonne: the former archbishops' palace, now the town hall and the city's museums, on place de
l'Hotel de Ville. Keep of Archbishop Gilles Aycelin, 1286-1311; Saint-Martial tower and wing, 1347-1375; the front between
them rebuilt from 1846 to a plan by Viollet-le-Duc, largely built by the city's architect Gros (city's exhibition
booklet; pages of a book on the palace, lieuxdits.fr).

It is known by its front on the square: the blunt square keep with a turret on each corner, the pale town hall with a
balcony, tall pointed arches and a clock gable, the Saint-Martial tower with its battlements, then the archway of the
passage de l'Ancre and the Madeleine tower. Behind it: the New Palace round the main court, with the big slanting hall of
the Synods and its two round towers, and the Old Palace on the other side of the passage.

Sources: photographs of the front (cityzeum, tourist office) and from the keep and the cathedral towers; IGN aerial; the
city's plan of the ensemble. Measured: outline from OpenStreetMap; heights and slopes from IGN's open lidar survey
(LiDAR HD): keep 34.3 m deck, 37.2 parapet, 41.7 turrets; Saint-Martial 29.7; town hall ridge 25; hall of the Synods 24.3.
Scaled from the front photograph: balcony, buttresses, clock gable (29.3 m), door, archway 7.2 m high. Estimated: the second
archway at the far end of the passage, where the corbelled turrets start at the back, the slopes of the smaller roofs.
Left out: cathedral, cloister, chapels and the old bell tower beside them, the shops on rue Jean-Jaures, the bells.

Frame: h.site(26) at 43.1842, 3.0036: `along` runs NNE along the square, `out` ESE towards it.
"""


def draw(h):
    b = 26
    s = h.site(b, 43.1842, 3.0036)
    P, r, x = h.part, s.ring, s.box

    def lean(ring, base, top, roof, way):       # a roof falling towards `way`, degrees from `along` towards `out`
        q = P(ring, base, top, roof, 'skillion')
        q[5] = (b + way) % 360
        return q
    gable = P(x(-15.6, -12.7, 46.2, 47.2), 25.7, 29.3, 2, 'gabled')      # its point faces the square
    gable[6] = 1
    p = [
        # keep: body, parapet, four corner turrets (the one by the court runs down to the ground)
        P(r([(-38.2, 33), (-22.8, 33.9), (-23, 47.4), (-38.6, 46.6)]), 0, 34.3),
        P(r([(-38.6, 45.3), (-23, 46.1), (-23, 47.4), (-38.6, 46.6)]), 34.3, 37.2),
        P(r([(-38.2, 33), (-22.8, 33.9), (-22.9, 35.2), (-38.2, 34.3)]), 34.3, 37),
        P(r([(-38.2, 34.3), (-36.9, 34.4), (-37.3, 45.4), (-38.6, 45.3)]), 34.3, 37.5),
        P(r([(-24.2, 35.1), (-22.9, 35.2), (-23, 46.1), (-24.3, 46)]), 34.3, 37.2),
        P(s.circle(-38, 45.4, 2.3, 12), 31, 41.7),
        P(s.circle(-23.9, 45.8, 2.3, 12), 31, 41.3),
        P(s.circle(-35.8, 34, 2.3, 12), 31, 41.6),
        P(x(-26.2, -22.4, 33.7, 37.3), 0, 40),
        # town hall between keep and Saint-Martial: long rear slope, short front slope, gutter behind the balustrade
        lean(x(-22.8, -5.6, 31.7, 42.5), 0, 25, 6.7, 270),
        lean(x(-22.8, -5.6, 42.5, 45), 0, 25, 1.7, 90),
        P(x(-22.8, -15.1, 45, 47), 0, 23.3),
        P(x(-12.9, -5.6, 45, 47), 0, 23.3),
        P(x(-15.1, -12.9, 45, 47), 4.4, 23.3),
        # its balcony, buttresses and clock gable
        P(x(-22.8, -5.8, 47, 48), 11.4, 12.5),
        *[P(x(a - .25, a + .25, 47, 47.7), 0, 11.4) for a in (-19.5, -16.3, -12, -9)],
        P(x(-16.5, -11.8, 46, 47.4), 12.5, 25.7),
        gable,
        # Saint-Martial tower: stair turret, projecting battlements
        P(x(-5.6, 3.6, 38.8, 48.4), 0, 27.4),
        P(x(-5.9, 3.9, 38.5, 48.8), 27.4, 28.9),
        *[P(x(a, a + 1.3, 48.1, 48.8), 28.9, 29.8) for a in (-5.9, -3.1, -.3, 2.6)],
        *[P(x(a, a + .7, o, o + 1.4), 28.9, 29.8) for a in (-5.9, 3.2) for o in (42, 45)],
        P(x(-7.3, -4.2, 36.6, 39.9), 0, 31.4),
        # passage de l'Ancre: archway on the square, archway at its far end
        P(x(3.6, 4.5, 36.4, 48.5), 0, 5),
        P(x(8.7, 9.4, 36.4, 48.5), 0, 5),
        P(r([(3.6, 36.4), (9.4, 36.7), (9.6, 48.5), (3.6, 48.5)]), 7.2, 22),
        P(x(3.6, 5.2, 36.4, 48.5), 5, 7.2),
        P(x(8, 9.4, 36.4, 48.5), 5, 7.2),
        P(r([(4.3, .4), (10.4, 2.1), (9, 11.1), (3.8, 11.4)]), 5, 17.4),
        # Old Palace: Madeleine tower, range along the passage, low ranges on the side street
        P(r([(9.3, 33.2), (21.3, 32.9), (21.7, 48.3), (9.6, 48.5)]), 0, 25),
        P(r([(9, 11.1), (20.4, 10.9), (21.2, 32.9), (9.3, 33.2)]), 0, 20, 2, 'gabled'),
        P(r([(10.4, 2.1), (19.3, 1.8), (20.4, 10.9), (9, 11.1)]), 0, 17.7),
        P(x(21.5, 35, 37.3, 44.4), 0, 15.9, 1.4, 'gabled'),
        P(x(35, 53.5, 38, 44), 0, 9.3),
        # New Palace: range on the passage, hall of the Synods, Salle au Pilier
        P(r([(-6.1, 11), (3.8, 9), (3.6, 38.7), (-5.5, 38.7)]), 0, 20.7, 2, 'gabled'),
        P(r([(-9, 8.2), (6.3, -4.2), (4.5, .4), (3.8, 9), (-6.1, 11)]), 0, 19),
        P(r([(-25.4, .9), (.2, -21.4), (10.3, -7.7), (-15.7, 14)]), 0, 24.3, 7.5, 'gabled'),
        P(r([(1.5, -19.9), (12.4, -25.8), (16.6, -13.2), (10.3, -7.7)]), 0, 19.4, 2.6, 'hipped'),
        # its round towers, the wing back to the keep
        P(s.circle(-4, -18.4, 4.9, 16), 0, 22.9, 1.6, 'pyramidal'),
        P(s.circle(-30.6, 7.7, 5.1, 16), 0, 26.8, 1, 'pyramidal'),
        P(r([(-28, 3.3), (-19.5, 9.4), (-18.8, 13.2), (-22.5, 16.2), (-32.5, 12.4)]), 0, 25),
        lean(r([(-32.5, 12.4), (-24.6, 15.4), (-29, 33.4), (-37.6, 33)]), 0, 24.5, .8, 270),
        lean(r([(-24.6, 15.4), (-19.4, 14.4), (-22.8, 33.6), (-29, 33.4)]), 0, 24.4, 5.6, 0),
    ]
    outer = [(-38.6, 46.6), (-23, 47.4), (3.6, 48.6), (21.7, 48.3), (21.6, 44.7), (53.6, 43.9), (53.4, 37.8), (21.4, 37.3), (20.4, 10.9),
             (19.3, 1.8), (10.4, 2.1), (4.5, .4), (6.3, -4.2), (16.6, -13.2), (12.4, -25.8), (1.5, -19.9), (-1.7, -22.6), (-4.2, -22.9),
             (-7.1, -21), (-7.9, -17.9), (-7, -15.5), (-28, 3.3), (-31.2, 2.8), (-34.4, 4.8), (-35.4, 7.7), (-34, 11.2), (-32.5, 12.4),
             (-38.2, 33)]
    # turreted keep, town hall with its clock gable, battlemented tower
    return {'o': [r(outer)], 'p': p, 'v': 296, 'g': [
        '#..#.......',
        '####.......',
        '####.......',
        '####..#.#.#',
        '####.##.###',
        '###########',
        '####.#.####',
        '###########',
        '####.#.####',
        '####.#.####',
        '####.#.####']}
