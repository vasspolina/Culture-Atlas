"""Museo Stibbert, Via Federigo Stibbert 26, Florence: Villa Stibbert, one long building of joined parts between the street and its park. From the
entrance at the south end: a low painted block and a belvedere before a battlemented tower; a second battlemented block with a turret; the great
hall; a two-storey range that bends with the street; the three-storey villa block with its small tower; and the north wing.

Measured, from Tuscany's open data: the plan (building survey of 2011, which matches the 2019 aerial; OpenStreetMap's outline lies 1 to 2 m off) and
the roofs (2021 1 m surface model). The ground climbs about 4 m from the entrance to the villa block. Heights count from 83.4 m above the sea, the
ground before the second battlemented block: the entrance court lies about 1.9 m lower and the villa's terrace about 2.2 m higher, so the south end
stands that much short and the villa that much tall. Tops: battlemented tower 13.8 (roof), belvedere 12, turret 19.4, hall ridge 15.9, villa block
15.4, its tower 19.8, north wing block 15.8.
Photographs seen: the entrance end (wikiwand.com, vagabondisquattrinati.it, theartpostblog.com, dreamstime.com), the turret and its block (firenze.huopenair.com,
pinterest.com), the villa and its court (florencelocationgroup.com, guidaturisticaperfirenze.com, tuscanypeople.com, impulsicreativi.it).
Estimated: the parapets (0.8 above the roofs; the surface model is too coarse for them, and the battlements are not cut) and the roof planes of the
range on the street, read to about 0.5 m. No view of the street side was seen: it follows the survey and the surface model.
Left out: the entrance porch, buttress, outside stairs, garden walls, and the glazed lemon house and other buildings of the park.

Frame: h.site(11.7, 43.79318, 11.2552): `along` runs north-north-east with the hall, `out` east-south-east to the park; the known side faces `out`.
"""


def draw(h):
    s = h.site(11.7, 43.79318, 11.2552)

    def lean(ring, high, low, falls):
        q = h.part(s.ring(ring), 0, high, high - low, 'skillion')
        q[5] = falls
        return q

    def rim(a0, a1, o0, o1, base, top, t=.6):
        return [h.part(s.box(*b), base, top) for b in ((a0, a1, o0, o0 + t), (a0, a1, o1 - t, o1), (a0, a0 + t, o0 + t, o1 - t), (a1 - t, a1, o0 + t, o1 - t))]
    parts = [
        h.part(s.box(-51.1, -40.3, .8, 10.6), 0, 5.9, 1.5, 'hipped'),                                            # painted block at the entrance
        h.part(s.ring([(-43.5, -1.2), (-44, -12.1), (-40.2, -13.4), (-40.3, -1.4)]), 0, 4.9),                    # low strip behind it
        h.part(s.box(-40.3, -28.2, -13.6, -1.3), 0, 13.8), *rim(-40.3, -28.2, -13.6, -1.3, 13.8, 14.6),          # battlemented tower
        h.part(s.box(-40.3, -32.4, -1.3, 10.6), 0, 12, 1, 'hipped'),                                             # belvedere
        h.part(s.box(-32.4, -27.8, -1.3, 5), 0, 11.8),
        h.part(s.box(-28.2, -16.6, -13.8, -6.7), 0, 12.8),
        h.part(s.box(-28, -15.1, -6.7, 4.6), 0, 14), *rim(-28, -15.1, -6.7, 4.6, 14, 14.8),                      # second battlemented block
        h.part(s.circle(-13.7, 0, 2.6, 8), 0, 19.4, 1.4, 'cone'),                                                # turret
        lean([(-16.6, -2.4), (12.3, -2.2), (12.3, -8.2), (-11, -8.2)], 15.9, 14, 101.7),                         # great hall
        lean([(-16.6, -13.8), (12.3, -13.7), (12.3, -8.2), (-11, -8.2)], 15.9, 14, 281.7),
        lean([(-16.6, -13.8), (-16.6, -2.4), (-11, -8.2)], 15.9, 14, 191.7),
        lean([(12.3, -13.7), (17.3, -13.9), (36, -8.3), (35, -3.6), (12.3, -9.2)], 13.6, 12.2, 298.3),           # range along the street
        lean([(12.3, -9.2), (35, -3.6), (36.6, -2.6), (35.4, 2.5), (15.4, -2.3), (12.3, -2.2)], 13.6, 12.1, 118.3),
        lean([(36, -8.3), (61, -.9), (60.3, 3.2), (35, -3.6)], 13, 12.1, 298.3),
        lean([(35, -3.6), (60.3, 3.2), (57.9, 8), (47.7, 5.8), (48.7, .8), (36.6, -2.6)], 13, 12.2, 118.3),
        h.part(s.ring([(36.6, -2.6), (48.7, .8), (46.7, 10.3), (34.4, 7)]), 0, 15.4, 1.6, 'hipped'),             # villa block
        h.part(s.ring([(49.1, 4.6), (52, 5.1), (52.6, 2.2), (49.7, 1.7)]), 0, 19.8, 1.2, 'pyramidal'),           # its tower
        h.part(s.ring([(61, -.9), (70.2, .4), (68.3, 8.4), (59.5, 6.4)]), 0, 12),                                # north wing
        lean([(62.4, 7), (59.6, 18.9), (58.5, 23.2), (53.6, 21.8), (57.9, 8)], 13.1, 11.7, 208),
        h.part(s.ring([(62.4, 7), (73, 9.4), (69.2, 21.2), (59.6, 18.9)]), 0, 15.8, 2, 'hipped'),
        h.part(s.ring([(73, 9.4), (78.4, 10.3), (76.9, 15), (71.6, 13.9)]), 0, 11.6),
        h.part(s.ring([(71.6, 13.9), (76.9, 15), (75.1, 22.5), (69.2, 21.2)]), 0, 12.7, .8, 'gabled'),
        lean([(70.2, .4), (91.9, 3.4), (91.7, 6.6), (69.3, 4.8)], 11.4, 10, 289.7),
        lean([(69.3, 4.8), (91.7, 6.6), (91.1, 11.6), (78.4, 10.3), (78.7, 9.3), (68.3, 7)], 11.4, 10.2, 103.7),
    ]
    return {
        'o': [s.ring([(-51.1, .8), (-43.5, .8), (-44, -12.1), (-40.2, -13.4), (-28.4, -13.9), (17.3, -13.9), (61, -.9), (70.2, .4), (91.9, 3.4), (91.1, 11.6),
                      (78.4, 10.3), (75.1, 22.5), (59.6, 18.9), (58.5, 23.2), (53.6, 21.8), (57.9, 8), (47.7, 5.8), (46.7, 10.3), (34.4, 7), (35.4, 2.5),
                      (15.4, -2.3), (-11.6, -2.3), (-11.2, 0), (-13.7, 2.6), (-15.1, 4.6), (-32.4, 5), (-32.4, 10.6), (-51.1, 10.6)])],
        'p': parts,
        'v': 312,
        'g': ['...#.......',
              '..###......',
              '..#.#......',
              '#.###.....#',
              '#####.###.#',
              '###########',
              '#.#.#######',
              '#######.#.#',
              '#.#.#######',
              '#######.#.#'],
    }
