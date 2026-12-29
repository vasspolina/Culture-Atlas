"""Abtei Michaelbeuern, the Benedictine abbey north of Salzburg: long two- and three-storey wings round four courts, entered
from the south-west under a tall gate tower with an onion cap, and the church on the village side with its stepped-gable tower.

Measured: the plan, from OpenStreetMap's outline set against Austria's open aerial and its shaded surface model (basemap.at),
which also show where every ridge runs. Seen in photographs: the entrance front, the abbey from the air from the south-west
and from the south-east, the great court, the choir in the inner court, the village side.
Measured in Austria's open 1 m lidar (BEV 2023), above the ground at the gate (474.8 m): the wings' ridges 14.5 to 17 m, the church tower 24,
the gate tower 30.5 at its onion. Estimated: the tower's spike, which the lidar misses, and the stages of its cap. The ground
is up to 5 m higher on the north and 5 m lower by the church; the map is flat, so the wings all stand on one level here.
Left out: dormers, the churchyard, the garden walls, the farm buildings to the north, the small porch by the church tower.

`along` runs east-north-east with the church (bearing 63); `out` runs south-south-east, towards the village.
"""


def draw(h):
    s = h.site(63, 48.0203, 13.0297)
    b, part, ring = s.box, h.part, s.ring
    p = []

    def wing(r, eave, top, shape='gabled'):
        r = b(*r) if isinstance(r, tuple) else ring(r)
        p.append(part(r, 0, top, round(top - eave, 1), shape))

    # The outer court: the entrance front north of the gate, the corner block, the long bent north wing, the wing on its south side.
    wing([(-88.4, -46.0), (-76.0, -46.0), (-66.0, -18.6), (-75.8, -15.1)], 9.5, 16.5)
    wing([(-88.2, -59.6), (-76.3, -61.0), (-75.2, -42.2), (-87.0, -41.8)], 9.5, 16.5, 'hipped')
    wing([(-80.0, -53.0), (-29.0, -56.3), (-32.0, -45.0), (-80.0, -41.8)], 10.3, 16.8)
    wing([(-29.8, -56.3), (47.4, -46.9), (47.1, -37.8), (-32.2, -45.0)], 10.3, 16.7)
    wing([(-67.0, -14.2), (-4.9, -18.6), (-5.5, -8.5), (-63.0, -4.8)], 8.8, 15.6)
    # The entrance front south of the gate, and its return to the church.
    wing([(-73.4, -9.6), (-60.5, -9.6), (-41.0, 30.5), (-54.2, 35.2)], 9.5, 15.0)
    wing([(-54.2, 35.2), (-45.4, 24.5), (-26.0, 28.6), (-26.0, 41.0)], 10.0, 15.5)
    # The wings between the inner courts, and the choir built out into one of them.
    wing([(-54.0, 11.0), (-24.0, -2.2), (-24.0, 11.0), (-48.0, 21.5)], 8.8, 14.6)
    wing((-28.7, -16.0, 6.0, 36.0), 9.0, 14.8)
    wing((-25.8, -9.6, -14.5, 7.0), 10.0, 15.8)
    wing((-22.0, 34.0, -0.3, 14.1), 10.5, 16.5)
    wing((12.0, 23.6, -13.4, 3.0), 10.0, 15.4, 'hipped')
    wing((22.0, 40.0, -6.3, 6.5), 10.5, 16.5)
    # The three-storey east wing.
    wing([(33.3, -35.4), (47.0, -34.7), (44.5, 45.9), (31.0, 45.6)], 11.8, 17.0, 'hipped')
    # The church under one roof, its south aisle a lean-to along the churchyard.
    wing((-29.5, 38.0, 27.4, 44.6), 8.2, 14.6)
    p.append(part(b(-36.4, 10.8, 44.4, 50.0), 0, 4.5))
    p.append([[b(-36.4, 10.8, 44.4, 50.0)], 4.5, 8.0, 3.5, 'skillion', 153, 0])
    p.append(part(b(-36.4, -29.5, 39.0, 44.6), 0, 7.6))
    # The church tower: a saddle roof between two stepped gables.
    p.append(part(b(10.8, 17.0, 44.0, 50.1), 0, 19.3))
    p.append(part(b(11.0, 16.8, 44.6, 49.5), 19.3, 23.4, 4.1, 'gabled'))
    p[-1][6] = 1     # its ridge runs from gable to gable
    for o in (44.0, 49.5):
        for w, lo, hi in ((3.1, 19.3, 20.5), (2.3, 20.5, 21.7), (1.5, 21.7, 22.9), (0.7, 22.9, 24.1)):
            p.append(part(b(13.9 - w, 13.9 + w, o, o + 0.6), lo, hi))
    # The gate tower, square to the entrance front: the shaft, its bell-shaped cap, the lantern and the onion.
    def sq(r, c=(-71.0, -13.5)):
        u, w = (0.39 * r, 0.92 * r), (0.92 * r, -0.39 * r)
        return ring([(c[0] + i * u[0] + j * w[0], c[1] + i * u[1] + j * w[1]) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    p += [part(sq(4.0), 0, 21.0), part(sq(4.4), 21.0, 21.5), part(sq(4.2), 21.5, 24.6, 3.1, 'dome'),
          part(s.circle(-71.0, -13.5, 1.8, 8), 24.0, 27.2), part(s.circle(-71.0, -13.5, 2.3, 16), 27.2, 30.0, 2.8, 'onion'),
          part(s.circle(-71.0, -13.5, 0.7, 8), 29.6, 32.0, 1.0, 'cone')]
    outline = ring([(-75.6, -15.1), (-87.0, -41.8), (-88.2, -59.6), (-76.3, -61.0), (-75.4, -53.2), (-28.9, -56.3), (47.4, -46.9), (47.0, -34.7),
                    (44.5, 45.9), (17.0, 45.5), (17.0, 50.1), (-36.7, 50.1), (-35.7, 39.3), (-54.2, 35.2), (-73.0, -9.1)])
    # Its mark: the gate tower and its onion over the long front, the stepped church tower at the right.
    mark = ['...#.......',
            '..###......',
            '...#......#',
            '..###....##',
            '..###....##',
            '#.###.#####',
            '###########',
            '#.###.#.#.#',
            '###########',
            '#.#.#.#.#.#']
    # From the south-west, where the drive comes in to the gate.
    return {'o': [outline], 'p': p, 'v': 40, 'g': mark}
