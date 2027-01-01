"""Museo de los Niños (Centro Costarricense de Ciencia y Cultura), Calle 4, San José, Costa Rica.

The former Penitenciaría Central, built from 1906 to 1909 on a hill north of the centre and a prison until 1979; the
children's museum opened in it in 1994, and the same foundation runs the Galería Nacional and the Auditorio Nacional in
its wings. A panopticon: cell wings radiate from a round middle hall, and at the south end stands the front the museum
is known by, a yellow two-storey block with a battlemented parapet and two round turrets with red crowns beside the door.

Sources: OpenStreetMap way 16814316 (named for the Centro, operator the museum): the outline. Esri aerial: the round
hall and where the front block stands. Photographs of the front (Tourism in Costa Rica, Viator, Alamy, Tripadvisor,
the culture ministry's infrastructure register), tied by the words MUSEO DE LOS NIÑOS on the wall beside the door.
Read from the photographs, against people and the door: the front block's parapet 11 m, the turrets 15 m.
Estimated: the wings 7 m (lower than the front in the long view from the south-west) and the round hall 10 m.
Left out: battlements, the stone base, the walls round the yards.

`along` runs east from the pin, `out` runs south. The pin lies in the east wing; the front is 95 m to the south-west.
"""

RING = [(-64.9, 67.3), (-64.2, 51.5), (-71.1, 51.6), (-71.2, 54.1), (-71.6, 57.0), (-73.9, 58.5), (-76.9, 58.7),
        (-79.5, 57.7), (-80.8, 55.2), (-82.0, 55.1), (-82.3, 57.1), (-92.8, 58.5), (-96.7, 60.7), (-96.6, 63.5),
        (-114.6, 66.4), (-115.4, 60.4), (-117.5, 60.6), (-117.9, 54.7), (-120.3, 54.8), (-120.6, 49.2), (-122.5, 49.2),
        (-123.0, 43.4), (-125.5, 43.2), (-126.2, 37.2), (-125.8, 34.0), (-124.3, 31.5), (-121.7, 29.4), (-117.7, 29.1),
        (-114.4, 31.2), (-113.0, 34.2), (-92.7, 33.0), (-89.5, 17.3), (-101.7, 8.0), (-104.8, 11.2), (-117.4, 0.5),
        (-118.9, 2.0), (-123.9, -5.0), (-126.4, -5.0), (-127.7, -18.7), (-119.7, -27.4), (-107.9, -28.3), (-108.1, -25.6),
        (-105.3, -25.3), (-100.0, -22.1), (-101.4, -19.9), (-91.4, -11.0), (-91.2, -7.1), (-79.0, 3.5), (-63.3, -4.5),
        (-63.0, -12.4), (-65.5, -12.6), (-64.0, -31.6), (-64.9, -31.7), (-64.8, -42.5), (-41.5, -41.5), (-36.8, -38.1),
        (-37.0, -28.1), (-42.4, -27.7), (-44.5, -11.6), (-40.3, -8.4), (-29.0, -23.7), (-15.3, -16.2), (-13.9, -11.9),
        (-7.4, -14.9), (-0.9, -15.3), (-0.7, -17.9), (11.4, -15.0), (17.7, -3.1), (15.7, -3.4), (14.2, 7.2),
        (11.9, 6.5), (3.6, 15.5), (0.1, 8.8), (-7.4, 12.7), (-0.1, 27.6), (-16.3, 37.2), (-24.3, 23.1),
        (-24.3, 37.7), (-23.3, 40.5), (3.0, 53.7), (-5.2, 75.4), (-7.9, 73.9), (-10.3, 79.7), (-21.4, 74.7),
        (-18.1, 68.2), (-32.4, 63.1), (-35.6, 62.4), (-37.8, 59.2), (-40.4, 61.9), (-43.6, 62.5), (-46.9, 62.3),
        (-49.0, 59.9), (-49.9, 57.1), (-50.4, 54.3), (-49.3, 51.7), (-46.4, 49.9), (-46.2, 48.3), (-57.3, 45.4),
        (-58.2, 67.8), (-44.7, 68.7), (-45.5, 86.8), (-79.1, 85.9), (-78.0, 67.1)]


def draw(h):
    s = h.site(90)
    p = [h.part(s.ring(RING), 0, 7)]
    # the round middle hall
    p.append(h.part(s.circle(-63, 33, 14), 0, 10, 3, 'cone'))
    # the front block, with the middle bay and the two turrets
    p.append(h.part(s.ring([(-79.1, 85.9), (-45.5, 86.8), (-44.7, 68.7), (-78, 67.1)]), 0, 11))
    p.append(h.part(s.box(-66.3, -58.3, 86.3, 87.6), 0, 11))
    for a in (-68, -56.6):
        p.append(h.part(s.circle(a, 87.2, 1.9, 16), 0, 13.6))
        p.append(h.part(s.circle(a, 87.2, 2.3, 16), 13.6, 15))
    return {'o': [s.ring(RING)], 'p': p, 'v': 0, 'g': [
        '...#...#...',
        '...#...#...',
        '###########',
        '#.##.#.##.#',
        '####.#.####',
        '#.##...##.#',
        '####.#.####',
        '####.#.####']}
