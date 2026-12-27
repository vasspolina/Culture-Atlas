"""Herzliya Museum of Contemporary Art, 13 Sara Malkin Street, Herzliya.

A bare concrete building by Yaakov Rechter (1975) that the museum shares with the Yad Labanim memorial house, with a
gallery wing added round its east and south sides about 2000 (Wikipedia). Both halves are one building, so both are
drawn: the museum in detail, the memorial house as its mapped outline at one low height.

Sources: OpenStreetMap ways 171521134 (the museum) and 171521141 (Yad Labanim); Esri World Imagery (the white gallery
with its round skylights, the saw-toothed gallery beside it, the vault along the street, the open amphitheatre west of
the house, which is not drawn); the museum's own photographs of the entrance (the vault's north end, rounded on the
street side and square on the other, the door at its foot) and of the amphitheatre with the tall curved concrete
volumes beside it.
Measured: the outlines (OSM). Estimated from the photographs: the vault 10.4 m (from the glazed door, taken as 3.4 m),
the galleries 7 to 7.5 m, the memorial house 5 m, the tall volumes by the amphitheatre 8.5 m and their exact place.

`site` has bearing 0 at 32.162, 34.84355: along = metres north, out = metres east.
"""
import math

MUSEUM = [(47.3, -23.5), (49.8, -23.5), (49.8, -26.8), (59.6, -26.8), (59.5, -33.3), (67.3, -33.3), (67.3, -25.3),
          (81.4, -25.4), (81.5, -4.9), (80.3, -4.9), (80.3, 5.5), (81.7, 5.5), (81.7, 9.4), (83.1, 9.4), (83.2, 31.5),
          (70.9, 31.5), (70.9, 18.0), (67.0, 15.0), (63.8, 15.0), (63.8, 12.7), (65.2, 12.7), (65.2, 6.7), (70.8, 6.7),
          (70.7, -3.8), (53.5, -3.7), (53.5, -3.2), (48.3, -3.2), (48.3, -4.1), (47.3, -4.1)]
HOUSE = [(38.6, 52.2), (38.6, 38.0), (40.1, 36.5), (42.7, 36.5), (42.6, 28.5), (51.0, 28.5), (51.0, 19.5), (56.8, 19.5),
         (56.8, 17.5), (54.4, 17.5), (53.2, 15.8), (54.1, 14.2), (56.9, 14.2), (56.9, 12.3), (54.8, 10.4), (54.2, 8.2),
         (51.5, 8.1), (51.4, 10.1), (46.8, 10.0), (46.9, 6.7), (44.8, 6.7), (44.9, 0.0), (46.9, 0.1), (48.4, -2.0),
         (48.3, -3.2), (53.5, -3.2), (54.3, -2.6), (54.3, -0.9), (57.4, -0.9), (58.2, 2.1), (62.1, 2.1), (63.8, 4.6),
         (63.8, 6.7), (65.2, 6.7), (65.2, 12.7), (63.8, 12.7), (63.8, 15.0), (67.0, 15.0), (70.9, 18.0), (70.9, 32.9),
         (70.2, 33.6), (63.1, 33.6), (63.1, 37.7), (62.5, 38.2), (58.0, 38.2), (58.0, 41.3), (57.7, 41.6), (52.0, 41.6),
         (52.0, 52.2)]


def draw(h):
    s = h.site(0, 32.162, 34.84355)
    P = h.part
    ring = lambda pts: s.ring([(n, e) for e, n in pts])
    box = lambda e0, e1, n0, n1: s.box(n0, n1, e0, e1)
    p = [P(ring(HOUSE), 0, 5.0), P(ring(MUSEUM), 0, 4.0)]
    # the vault on the street: upright on its west side, a quarter circle down to the street on its east
    e1, r, spring = 83.2, 3.3, 7.1
    p.append(P(box(74.2, e1, 9.4, 31.5), 4.0, spring))
    n = 7
    for i in range(n):
        z0, z1 = r * i / n, r * (i + 1) / n
        x = r - math.sqrt(max(0, r * r - ((z0 + z1) / 2) ** 2))
        p.append(P(box(74.2, e1 - x, 9.4, 31.5), round(spring + z0, 2), round(spring + z1, 2)))
    p.append(P(box(70.9, 74.2, 18.0, 31.5), 4.0, 5.6))          # flat strip behind it
    p.append(P(box(82.0, 84.3, 31.5, 32.6), 0, 3.6))            # low wall by the door
    # the galleries of the added wing
    p.append(P(box(47.3, 65.4, -23.5, -4.1), 4.0, 7.5))
    for e in (54.5, 58.2, 62.6):
        for k in (-9.5, -13.0, -16.5, -20.0):
            p.append(P(s.circle(k, e, 0.6, 12), 7.5, 7.9))
    p.append(P(box(65.4, 81.4, -21.4, -4.9), 4.0, 6.2))
    for i in range(5):
        a = -21.4 + 3.3 * i
        p.append(P(box(65.6, 81.2, a + 0.1, a + 3.2), 6.2, 7.5, 1.3, 'gabled'))
    # the tall curved volumes between the house and the amphitheatre
    p.append(P(box(51.2, 57.8, 28.5, 33.5), 5.0, 8.5))
    p.append(P(s.circle(29.5, 53.6, 2.4, 20), 5.0, 9.3))
    return {
        'o': [ring(MUSEUM), ring(HOUSE)],
        'p': p,
        'v': 205,
        'g': ['...........',
              '..#####....',
              '.#.....#...',
              '#......#...',
              '#......####',
              '#......#..#',
              '#.##...#..#',
              '#.##...#..#',
              '###########'],
    }
