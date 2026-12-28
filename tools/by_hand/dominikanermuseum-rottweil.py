"""Dominikanermuseum Rottweil, Kriegsdamm 4: Gerhard Assem of Karlsruhe, 1987-1991, opened 1992, on the site and the plan of
the vanished Dominican monastery beside its church (district and town pages). Plain white walls rise to one level edge, and
all the tiled roofs fall inward from there to a courtyard open towards the church; tall red glass bays stand along the
outer walls. The Predigerkirche and the old tower on the north side are other buildings and are left out.

Sources seen: a photograph of the north-west corner with both long walls, one of the south end of the west wing from the
church square, and Esri's aerial for the roofs, the courtyard and the roof dormers.

Measured (state lidar, 1 m, LGL Baden-Wuerttemberg; OpenStreetMap outline): 57 x 33 m, the outer edge 14.9 m above the
ground on the north and east; roofs falling at about 27 degrees to 8.2 m; the middle wing 10.4 m; the stair turret 8.8 m;
eight small dormers up to 12.4 m. The ground is not level: the courtyard and the church square lie 4.6 m above the north
side, drawn as one raised slab. From the photographs: the bays stand at even distances with a bay round each west corner,
tops 4.7 m below the roof edge. Estimated: their number on the north wall (spacing taken from the west wall), their foot at
6 m, their depth. The small windows are left out.

`along` runs east (bearing 80), `out` runs south to the church. The pin stands on the building, at the stair turret.
"""


def draw(h):
    s = h.site(80, 48.16927, 8.62637)
    part, box = h.part, s.box
    a0, a1, n, sw, se = -28.4, 28.9, -16.3, 16.2, 9.4                      # outer edges; south ends of the two wings
    w, e, i = -14.6, 15.8, -2.7                                           # the courtyard's edges
    top, low = 14.9, 8.2

    def roof(ring, falls, base=low, high=top):
        q = part(s.ring(ring), base, high, high - base, 'skillion')
        q[5] = falls
        return q

    p = [
        part(s.ring([(a0, n), (a1, n), (a1, se), (e, se), (e, i), (w, i), (w, sw), (a0, sw)]), 0, low),
        # The three roofs that fall inward, mitred at the corners.
        roof([(a0, n), (a1, n), (e, i), (w, i)], 170),
        roof([(a0, n), (w, i), (w, sw), (a0, sw)], 80),
        roof([(a1, n), (a1, se), (e, se), (e, i)], 260),
        # The raised courtyard, the middle wing towards the church, the stair turret and the low rooms beside them.
        part(box(w, e, i, 16.2), 0, 4.6),
        part(box(3.5, 9.9, i, 22.1), 0, 8.2),
        part(box(3.5, 9.9, -6.4, 22.1), 8.2, 10.4, 2.2, 'gabled'),
        part(box(1.9, 3.5, 3.4, 16.2), 4.6, 7.3),
        part(s.circle(1.0, 1.0, 2.6, 24), 4.6, 8.8),
        part(box(9.9, e, -.5, 6.1), 4.6, 8.5),
        part(box(5.0, 8.3, -9.6, -6.4), 10.0, 14.6),
    ]
    # The dormers: their roofs rise towards the courtyard.
    for o in (0, 6.1, 12.2):
        p.append(roof([(-19.6, o - 1.3), (-15.2, o - 1.3), (-15.2, o + 1.3), (-19.6, o + 1.3)], 260, 10.0, 12.3))
    for a in (-11.9, -5.8, .3, 13.2):
        p.append(roof([(a - 1.3, -7.6), (a + 1.3, -7.6), (a + 1.3, -3.3), (a - 1.3, -3.3)], 350, 10.0, 12.4))
    for o in (.2, 6.1):
        p.append(roof([(16.4, o - 1.3), (20.4, o - 1.3), (20.4, o + 1.3), (16.4, o + 1.3)], 80, 10.0, 12.2))
    # The glass bays: one round each west corner, the rest at even distances.
    d, foot, head = .7, 6.0, 10.2
    p.append(part(s.ring([(a0 - d, n - d), (a0 + 1.0, n - d), (a0 + 1.0, n), (a0, n), (a0, n + 1.0), (a0 - d, n + 1.0)]), foot, head))
    p.append(part(s.ring([(a0 - d, sw - 1.0), (a0, sw - 1.0), (a0, sw), (a0 + 1.0, sw), (a0 + 1.0, sw + d), (a0 - d, sw + d)]), foot, head))
    for k in range(1, 5):
        o = n + k * (sw - n) / 5
        p.append(part(box(a0 - d, a0, o - .7, o + .7), foot, head))
    for k in range(1, 9):
        a = a0 + k * (a1 - a0) / 9
        p.append(part(box(a - .7, a + .7, n - d, n), foot, head))
    return {
        'o': [s.ring([(a0, n), (a1, n), (a1, se), (e, se), (e, 6.1), (9.9, 6.1), (9.9, 22.1), (3.5, 22.1), (3.5, i),
                      (w, i), (w, sw), (a0, sw)])],
        'p': p,
        'v': 125,
        'g': [
            "###########",
            "###########",
            "###########",
            "##.##.##.##",
            "##.##.##.##",
            "###########",
            "#.##.##.##.",
            "#.##.##.##.",
            "#.##.##.##.",
            "###########",
        ],
    }
