"""Wladyslaw Hasior Gallery, ul. Jagiellonska 18b, Zakopane: a long log-built hall with a taller block across each end.

Sources: Poland's open lidar surface (0.5 m cells, read as the roofs' own heights), the OpenStreetMap outline, and
photographs of the east front (Tatra Museum, after the repair of 2021 and before it) and of the west end (bankfoto.info).
Measured: every roof height, the roof edges, the canopy (3.5 m above its paving), the low lean-to on the north side.
The mapped outline has the right size but lies about 1.7 m too far south of the measured roof, so it is moved here.
The ground falls about 1 m from the front door to the back; heights count from the yard in front, half a metre below
the door.
Estimated: how far the eaves stand out (0.8 m, roof edge less mapped wall) and the depth of the glazed entrance.
The door sculpture, planters, lamps, windows and chimney are left out.

`along` runs along the hall towards the entrance front in the east (bearing 83.7), `out` towards the south.
"""


def draw(h):
    s = h.site(83.7, 49.29689, 19.961575)
    p = []

    # the hall between the end blocks: walls, then a low gabled roof with its eaves
    p.append(h.part(s.box(-12.6, 21.5, -2.3, 6.0), 0, 7.9))
    p.append(h.part(s.box(-13.5, 22.3, -2.8, 6.9), 7.85, 9.1, 1.0, 'gabled'))

    # the two end blocks, a little wider and higher, each under a low hipped roof laid across the hall
    for wall, roof in (((-15.8, -12.4), (-16.6, -11.8)), ((21.2, 24.4), (20.7, 25.2))):
        p.append(h.part(s.box(*wall, -3.6, 6.8), 0, 8.2))
        p.append(h.part(s.box(*roof, -4.4, 7.6), 8.15, 9.15, .75, 'hipped'))

    # the entrance: paving, glazed lobby, side wall and canopy
    p.append(h.part(s.box(24.4, 29.0, -.4, 6.2), 0, .25))
    p.append(h.part(s.box(24.4, 28.4, .2, 5.8), .25, .5))
    p.append(h.part(s.box(24.4, 26.4, 1.2, 4.2), .5, 3.6))
    p.append(h.part(s.box(24.4, 27.6, .9, 1.2), .5, 3.6))
    p.append(h.part(s.box(24.4, 27.7, .9, 5.6), 3.6, 4.0))

    # the low lean-to on the north side
    p.append(h.part(s.box(-6.2, 2.7, -5.4, -2.3), 0, 1.2))

    outline = [(-15.8, -3.6), (-12.4, -3.6), (-12.4, -2.3), (-6.2, -2.3), (-6.2, -5.4), (2.7, -5.4), (2.7, -2.3),
               (21.2, -2.3), (21.2, -3.6), (24.4, -3.6), (24.4, .9), (27.7, .9), (27.7, 5.6), (24.4, 5.6), (24.4, 6.8),
               (21.2, 6.8), (21.2, 6.0), (-12.4, 6.0), (-12.4, 6.8), (-15.8, 6.8)]
    return {
        'o': [s.ring(outline)],
        'p': p,
        'v': 290,
        'g': ['###########',
              '.#########.',
              '.#########.',
              '.#..#...##.',
              '.#########.',
              '.#######.#.',
              '.#.......#.',
              '.####.#.##.',
              '.####.#.##.',
              '###########'],
    }
