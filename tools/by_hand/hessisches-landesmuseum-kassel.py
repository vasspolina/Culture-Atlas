"""Hessisches Landesmuseum Kassel, Brueder-Grimm-Platz 5 (built in 1913, as a caption of a press photograph dates it):
a steep-roofed front range with two broad gables and an eight-sided tower with a gallery between them, over a flight of
rounded steps; behind it two glass-covered courts between three low cross ranges; at the back a longer range under a
steep roof, with five large dormers to the south and stair turrets in the corners.

Measured: Hesse's open 1 m surface and terrain models, and the walls from the state's building model (LoD2,
DEHE06180000xd7g). Heights are above the forecourt at the tower: front range eaves 18.7 m, ridge 27.1; gables 24.5; tower
gallery 25.8, its upper storey 32, its dome 35.6; courts 13.8; rear range eaves 19.2, ridge 27.1. The ground climbs behind: it is
about 6 m higher at the rear range, so that range is really about 21 m tall where it stands. OpenStreetMap's outline (way
954661626) lies up to about 2.5 m off. Photographs seen: the front from the square and from above (nine). No
photograph of the south side was found: its dormers come from the aerial and the surface model. Estimated: the
level of the balcony over the entrance (8.8 m), the size of the turrets. Left out: small dormers, vane, gallery railing.

Frame: h.site(94.2, 51.3108, 9.48972), the record's pin: `along` runs east along the front, `out` south, away from the square.
"""
import math


def draw(h):
    s = h.site(94.2, 51.3108, 9.48972)
    P = []

    def box(a0, a1, o0, o1, *more, falls=None):
        q = h.part(s.box(a0, a1, o0, o1), *more)
        q[5] = falls
        P.append(q)

    def eight(r):       # flat side to the square
        return s.ring([(6.5 + r * math.cos(math.radians(22.5 + 45 * i)), -4.9 + r * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)])

    # Front range with its two gables.
    box(-18.7, 31.5, -6.3, 8.4, 0, 27.1, 8.4, 'gabled')
    for a in (-15, 16.6):
        box(a, a + 11.8, -6.8, -1.3, 0, 24.5, 3.2, 'gabled', falls=94.2)
    # Tower and its steps.
    for r, top in ((9.3, .4), (8, .8), (6.8, 1.2)):
        P.append(h.part(s.ring([(6.5 + r * math.cos(math.radians(d)), -6.2 + r * math.sin(math.radians(d))) for d in range(180, 361, 15)]), 0, top))
    P.append(h.part(eight(5.9), 0, 8.8))
    P.append(h.part(eight(5.2), 0, 25.8))
    P.append(h.part(eight(4.3), 25.8, 32))
    P.append(h.part(s.circle(6.5, -4.9, 3.3, 16), 32, 35.6, 3.6, 'dome'))
    # Cross ranges and the glass roofs over the courts.
    box(-18.7, -11.4, 8.4, 24.6, 0, 16.6, 2.7, 'gabled', falls=94.2)
    box(24.1, 31.2, 8.4, 24.6, 0, 16.6, 2.2, 'gabled', falls=94.2)
    box(1, 12, 7, 26, 0, 19.3, 4, 'gabled', falls=94.2)
    box(-11.4, 1, 8.4, 24.6, 0, 13.8)
    box(12, 24.1, 8.4, 24.6, 0, 13.8)
    # Rear range, hipped at its east end, with the bay there, the dormers and the turrets.
    box(-18.8, 39, 24.6, 39, 0, 27.1, 7.9, 'gabled')
    box(31.6, 46.1, 24.6, 39, 0, 27.1, 7.9, 'hipped')
    P.append(h.part(s.ring([(46.1, 29.4), (47.4, 29.8), (48.3, 30.6), (48.3, 33), (47.4, 33.8), (46.1, 34.2)]), 0, 17.4))
    for a in (-13, -4, 6, 16.2, 25.8):
        box(a - 2, a + 2, 34, 39.2, 0, 23.4, 1.6, 'gabled', falls=94.2)
    box(-15.2, -11.2, 21.6, 26, 0, 24.2, 3.2, 'pyramidal')
    box(27.8, 31.8, 21.6, 26, 0, 24.2, 3.2, 'pyramidal')
    o = s.ring([(-18.7, -6.3), (-15, -6.8), (-3.2, -6.8), (1.1, -6.8), (4, -10.4), (9, -10.4), (12, -6.8), (28.4, -6.8), (31.5, -6.3), (31.5, 8.4), (31.2, 24.6),
                (46.1, 24.6), (46.1, 29.4), (48.3, 30.6), (48.3, 33), (46.1, 34.2), (46.1, 39), (-18.8, 39)])
    return {
        'o': [o],
        'p': P,
        'v': 212,           # from the square, a little from the east, so the long side and the rear range show
        'g': ['.....#.....',
              '....###....',
              '....#.#....',
              '..#.###.#..',
              '.#######.##',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '#####.#####'],
    }
