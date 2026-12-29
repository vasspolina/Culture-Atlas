"""Hasegawa Machiko Art Museum, in Sakurashinmachi, Tokyo: the museum and its memorial hall across the street.

The museum (east) is a small windowless brick building with a pointed plan: two sharp corners, high at the tips, stand
either side of a fold in the front, where the wall is lowest and the door is, and a folded metal roof runs down into it. The
memorial hall (west; aerial pictures show the site cleared in October 2020) is larger: two brick arms that meet at an angle
round a lawn, each rising toward the street.
Outlines and highest points: the PLATEAU city model (Setagaya, 2025), which names the museum: 9.0 m for it, 10.9 m for the hall;
OpenStreetMap names the hall. The folds of the roofs are read off the Esri aerials and photographs from the street, and the
levels of the lower corners (6 to 8 m) are estimated from the same photographs. The back of both was seen only from above.
Left out: the slit where the two walls meet at the museum's west tip, the raised brick forecourt, the door canopies.
`along` runs east from the pin, `out` runs south.
"""


def draw(h):
    s = h.site(90, 35.62799, 139.64362)
    p = []

    def add(pts, top, low, falls):
        """A wedge of building whose roof falls from top to low toward the bearing given."""
        p.append([[s.ring(pts)], 0, top, round(top - low, 1), 'skillion', falls, 0])

    # The museum: five folds of roof about one point; W and S are the tips, F the fold with the door.
    W, N, NE, E, S, S2, F, C = (-10.3, 7), (-2.5, -5.3), (4.7, -1), (8.5, 6.1), (1.9, 16.5), (-1.6, 13.2), (-3.7, 8), (1, 3.5)
    add([W, C, F], 9, 6, 163)
    add([C, S, S2, F], 9, 6, 266)
    add([W, N, C], 9, 7.3, 343)
    add([N, NE, E, C], 9, 7.3, 45)
    add([C, E, S], 9, 7.3, 86)
    # The memorial hall: the north arm (its far side and its side to the lawn), the west arm.
    A, B, K, end = (-55.6, -9), (-46, -5.5), (-41.1, 5.7), (-26.5, 6.3)
    add([(-51.5, -18), (-22.4, -.6), end, B, A], 10.9, 7.9, 340)
    add([B, end, K], 10.9, 8.8, 250)
    add([A, B, K, (-34.7, 20.3), (-39.9, 28.9)], 10.9, 7.6, 337)
    o = [W, N, NE, E, S, S2, F]
    hall = [(-51.5, -18), (-22.4, -.6), end, K, (-34.7, 20.3), (-39.9, 28.9), A]
    # The front of the museum: two high tips and the fold between, with the door in it.
    mark = ['#..........',
            '##........#',
            '###.....###',
            '####..#####',
            '###########',
            '###########',
            '####..#####',
            '####..#####']
    return {'o': [s.ring(o), s.ring(hall)], 'p': p, 'v': 25, 'g': mark}
