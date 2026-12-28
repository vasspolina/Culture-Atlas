"""Fairfield Halls, Park Lane, Croydon: concert hall, theatre and gallery under one roof, opened 1962, designed by Robert
Atkinson and Partners (Theatres Trust database); refurbished by MICA Architects, reopened 2019.

The concert hall is a long dark box with a shallow arched roof. In front of it stands the glazed foyer: three tall bays
between piers, a stair and a glazed bay at each end, a canopy over the pavement and a raised sign above. Lower wings run
back on both sides, the Ashcroft Theatre in the north one; offices close the east end.

Sources: photographs of the west, north-west and east sides (the hall's own site, MICA, press, stock), Esri aerial,
OpenStreetMap's outline, Environment Agency 1 m lidar. Measured: heights and roof plan, from the pavement of Park Lane (the
yard behind is about 3 m lower, which the model does not show). The lidar caught the middle of the south wing with its
roof off, so its gallery (11.2 m) and glazed upper storey (13.2 m) are placed from the aerial and are estimates.
Read off photographs: piers, recessed bays, canopies.

Frame: h.site(170.5): `along` runs south with the front, `out` west to Park Lane, in metres.
"""


def draw(h):
    s = h.site(170.5, 51.372222, -0.095833)
    P = h.part

    def b(a0, a1, o0, o1):                                # lidar positions, moved .5 m out to fit the map
        return s.box(a0, a1, o0 + .5, o1 + .5)

    hall = P(b(-19, 13.5, -49, -1.8), 0, 24.4, 2, 'round')
    hall[5] = 80.5
    p = [
        # foyer
        P(b(-22, 21, -1.8, 5.8), 0, 17), P(b(-22, -14, 5.8, 7.3), 2.9, 17), P(b(13, 21, 5.8, 7.3), 2.9, 17),
        P(b(-22, 21, -1.8, 7.3), 17, 17.7), P(b(-8.5, 7.5, -.3, 1.7), 17.7, 23),
        P(b(-26, 19, 5.8, 11), 2.5, 2.9), P(b(-38, -22, -2.2, 1), 2.5, 2.9), P(b(21, 33, -2.2, 1), 2.5, 2.9),
        hall,
        # aisles beside the hall
        P(b(-22, -19, -51, -1.8), 0, 14.3), P(b(13.5, 16.5, -50, -1.8), 0, 14.3), P(b(16.5, 20, -8, -1.8), 0, 14.3),
        # north wing
        P(b(-39, -22, -27, -2.4), 0, 11.2), P(b(-37.5, -22, -35, -27), 0, 14.3), P(b(-37.5, -22, -44, -35), 0, 12.8),
        P(b(-35, -28.5, -43, -35), 12.8, 14.4), P(b(-39.5, -22, -49.6, -44), 0, 11.5),
        # south wing
        P(b(16.5, 34.5, -43, -2.4), 0, 11.2), P(b(17.5, 31, -42, -25), 11.2, 13.2), P(b(16.5, 35.5, -50, -43), 0, 14.5),
        P(b(12.5, 34.5, -54.5, -50), 0, 5.2),
        # offices at the east end, the white wall behind the stage
        P(b(-17.5, 12.5, -55.5, -49), 0, 12),
        P(s.ring([(-17.5, -50.5), (-12, -51), (-2.5, -49.6), (7, -51), (12.5, -50.5), (12.5, -48.5), (-17.5, -48.5)]), 12, 18.8)]
    for a in (-13.7, -4.6, 3.8, 12.7):
        p.append(P(b(a - .45, a + .45, 5.8, 7.3), 0, 17))
    o = [(-22, 7.8), (21, 7.8), (21, -1.9), (34.5, -1.9), (34.5, -42.5), (35.5, -42.5), (35.5, -49.5), (34.5, -54), (12.5, -54), (12.5, -55), (-17.5, -55),
         (-17.5, -50.5), (-22, -50.5), (-22, -49.1), (-39.5, -49.1), (-39.5, -43.5), (-37.5, -43.5), (-37.5, -26.5), (-39, -26.5), (-39, -1.9), (-22, -1.9)]
    return {'o': [s.ring(o)], 'p': p, 'v': 104, 'g': [
        '...#####...',
        '..#######..',
        '..#######..',
        '..#.#.#.#..',
        '..#.#.#.#..',
        '###.#.#.###',
        '#.#.#.#.#.#',
        '###.#.#.###',
        '###########',
        '.#.#.#.#.#.']}
