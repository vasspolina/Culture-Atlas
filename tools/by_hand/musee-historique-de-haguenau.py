"""Musee historique de Haguenau, 9 rue du Marechal Foch: built 1900 to 1905 for the town's collections, library and
archives by Richard Kuder and Joseph Muller of Strasbourg after a competition (Archi-Wiki; Structurae). A corner tower
like a castle keep, with two gabled ranges and a west wing round a small court.

Photographs seen: the corner tower and south front before the works (Maxi-Flash, November 2025), the same view with the
tower in scaffolding, the south-west side, the bare north gable and the court from the car park (Archi-Wiki, March 2026), the
building in 1903 (Archi-Wiki), the street in October 2026 (Panoramax); IGN's aerial.

Measured (IGN LiDAR HD, metres above the street): south range ridge 21.3, eaves 14.4; east wing ridge 20.3, eaves 14.6;
west wing ridge 19.6, eaves 14; tower gallery 28, its roof 36, its lantern to 44 at least; corner turrets 32; round
stair tower 14 to its eaves; low court annexes 12 and 7. Plan from the same survey, which agrees with OpenStreetMap to
about a metre. Estimated: the shaft of the tower under its gallery (24.6), the point of the lantern (45.5), the cone of
the stair tower, the widths of the dormers and the outer steps.

`along` runs east-north-east (bearing 65) along the south front, `out` runs south-south-east to the square. The pin
stands on the building, under the tower.
"""


def draw(h):
    s = h.site(65, 48.813, 7.79162)
    part, box = h.part, s.box
    p = []

    def house(ring, eave, ridge):
        p.append(part(ring, 0, eave))
        p.append(part(ring, eave, ridge, ridge - eave, 'gabled'))

    def dormer(a0, a1, o0, o1, base, eave, ridge, along):
        q = part(box(a0, a1, o0, o1), base, ridge, ridge - eave, 'gabled')
        q[5] = 65 + 90 if along else 65          # the way its slopes fall
        p.append(q)

    # West wing: gable to the square, hipped to the north, three gabled dormers on the street.
    p.append(part(box(-29.2, -19.7, -19.0, 3.6), 0, 14.0))
    p.append(part(box(-29.2, -19.7, -12.0, 3.6), 14.0, 19.6, 5.6, 'gabled'))
    q = part(box(-29.2, -19.7, -19.0, -7.5), 14.0, 19.5, 5.5, 'hipped')
    q[5] = 65
    p.append(q)
    for o in (-14.0, -7.0, 0.0):
        dormer(-29.4, -25.0, o - 1.9, o + 1.9, 13.0, 15.0, 17.8, True)
    # The south range, its three dormers, and the cross gable and low annex on the court.
    house(box(-20.5, -6.8, -12.4, 2.3), 14.4, 21.3)
    for a in (-17.4, -13.2, -9.0):
        dormer(a - 1.2, a + 1.2, -2.6, 2.4, 14.0, 16.4, 18.2, False)
    dormer(-19.2, -15.0, -14.6, -8.0, 0, 15.5, 19.0, False)
    p.append(part(box(-15.0, -7.6, -15.2, -12.4), 0, 12.2))
    # The east wing, its bays with their dormers, and the annexes on the court side.
    house(box(-5.7, 5.2, -31.0, -6.8), 14.6, 20.3)
    for o in (-25.2, -17.8, -10.6):
        p.append(part(box(5.2, 6.3, o - 2.0, o + 2.0), 0, 14.8))
        dormer(1.4, 6.3, o - 2.0, o + 2.0, 14.0, 14.9, 17.7, True)
    p.append(part(box(-8.6, -5.7, -21.4, -12.4), 0, 14.7))
    dormer(-8.6, -3.0, -20.0, -15.6, 14.0, 14.9, 18.4, True)
    p.append(part(s.ring([(-8.6, -30.8), (-5.7, -30.8), (-5.7, -21.4), (-7.0, -21.4)]), 0, 7.0))
    # The corner tower: shaft, overhanging gallery, roof, east gable, two corner turrets, lantern.
    p += [
        part(box(-7.0, 2.1, -6.9, 2.7), 0, 24.6),
        part(box(-7.6, 2.7, -5.4, 3.3), 24.6, 28.0),
        part(box(-7.0, 2.4, -7.2, 1.8), 24.6, 37.0, 12.4, 'pyramidal'),
    ]
    dormer(-0.6, 2.9, -4.0, -0.7, 24.6, 27.6, 29.6, True)
    for a in (-6.9, 2.0):
        p.append(part(s.circle(a, 2.5, 1.1, 12), 24.6, 30.2))
        p.append(part(s.circle(a, 2.5, 1.2, 12), 30.2, 34.0, 3.8, 'cone'))
    p += [
        part(box(-3.1, -1.5, -3.5, -1.9), 33.0, 40.5),
        part(box(-3.5, -1.1, -3.9, -1.5), 40.5, 45.5, 5.0, 'pyramidal'),
        # The round stair tower beside it.
        part(s.circle(3.7, -5.6, 2.3, 20), 0, 14.4),
        part(s.circle(3.7, -5.6, 2.5, 20), 14.4, 19.4, 5.0, 'cone'),
        # The steps up to the door.
        part(box(-5.6, 5.2, 2.7, 6.4), 0, .8),
        part(box(-4.6, 4.2, 2.7, 4.9), .8, 1.6),
    ]
    return {
        'o': [s.ring([(-29.3, -19), (-19.7, -19), (-19.2, -15.2), (-8.6, -15.2), (-8.6, -21.4), (-7, -21.4), (-8.6, -31),
                      (5.2, -31), (6.3, -27), (6.3, -4), (5.2, 6.4), (-5.6, 6.4), (-7, 2.6), (-19.7, 2.6), (-19.7, 3.6),
                      (-29.3, 3.6)])],
        'p': p,
        'v': 315,
        'g': [
            "......#....",
            "......#....",
            ".....###...",
            "....#####..",
            "....#####..",
            "....#.#.#..",
            ".#..#####..",
            "#########.#",
            "#.#.#######",
            "#########.#",
            "#.#.##.####",
        ],
    }
