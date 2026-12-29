"""Musée d'art et d'histoire Fribourg (MAHF), Rue de Morat 12 and 14.

The Hôtel Ratzé (12): a tall square house under a steep roof, with a stair tower and a gallery on arches that runs to a small
tower in the garden. Up the street stands the museum's second house (14), three bays under hipped roofs, and behind it a flat
grey block and a long hall with a planted roof; a low flat roof joins them all round a court. OpenStreetMap maps both numbers
as the museum and the federal register of buildings lists 14 as a museum building; no dwellings are listed in either.

Measured: all eaves, ridges, flat roofs and edges, from swisstopo's lidar surface (2024), above the garden path at the gallery's
arches (595.0 m above sea; the street is 1 to 2 m higher, the garden behind the hall up to 7 m lower), read against the swisstopo
aerial photograph and OpenStreetMap's outlines. Photographs show the garden side, the court side of the arches and both street
fronts. Seen only from above: the flat block, the hall and the court. Estimated, from photographs: the height of the arches and
the tips of the two spires. Left out: the small round turret in the corner by the stair tower.

`along` runs south-east with the Rue de Morat, `out` south-west to the street.
"""


def draw(h):
    b = 135
    s = h.site(b, 46.8078, 7.15953)
    part, box = h.part, s.box

    def lean(pts, lo, hi, down):
        q = part(s.ring(pts), lo, hi, round(hi - lo, 2), 'skillion')
        q[5] = (b + down) % 360
        p.append(q)

    def hip(a0, a1, o0, o1, base, eaves, top, d=.6):
        """A block with a hipped roof that stands out by d all round."""
        p.append(part(box(a0 + d, a1 - d, o0 + d, o1 - d), base, eaves))
        p.append(part(box(a0, a1, o0, o1), eaves, top, round(top - eaves, 2), 'hipped'))
    p = []
    # Hôtel Ratzé: the main block.
    p.append(part(box(.4, 15.2, -8.7, 9.5), 0, 16.9))
    # Its roof: a flat-pitched foot, then four steep planes to a short ridge.
    a0, a1, o0, o1 = -.2, 15.8, -9.2, 10.1
    c0, c1, u0, u1 = 2.2, 13.1, -5.8, 7.2
    e, f = (6, .6), (9.3, .6)
    lean([(a0, o1), (a1, o1), (c1, u1), (c0, u1)], 16.9, 19.3, 90)
    lean([(a0, o0), (a1, o0), (c1, u0), (c0, u0)], 16.9, 19.3, -90)
    lean([(a0, o0), (a0, o1), (c0, u1), (c0, u0)], 16.9, 19.3, 180)
    lean([(a1, o0), (a1, o1), (c1, u1), (c1, u0)], 16.9, 19.3, 0)
    p.append(part(box(c0, c1, u0, u1), 16.9, 19.3))
    lean([(c0, u1), (c1, u1), f, e], 19.3, 27.6, 90)
    lean([(c0, u0), (c1, u0), f, e], 19.3, 27.6, -90)
    lean([(c0, u0), (c0, u1), e], 19.3, 27.6, 180)
    lean([(c1, u0), (c1, u1), f], 19.3, 27.6, 0)
    # The two hipped roofs at its back corners, and the dormers.
    p.append(part(box(-.2, 6.2, -9.3, -1.5), 16.9, 19.9, 3, 'hipped'))
    p.append(part(box(9.8, 16.4, -9, -1.5), 16.9, 19.9, 3, 'hipped'))
    for q in ((2.9, 5.2, 5.5, 9.3), (7.9, 10.2, 5.5, 9.3), (.2, 3.2, .4, 2.6), (12.2, 15.3, .4, 2.6)):
        p.append(part(box(*q), 16.9, 19.7))
    # The lower blocks at its two street corners.
    hip(-5.6, 1.6, 2.6, 9.45, 0, 15, 17.3)
    hip(13.4, 19.9, 2.5, 9.45, 0, 14.7, 16.7)
    # The stair tower with its spire.
    p.append(part(s.circle(7.2, -9.6, 2.2, 8), 0, 19))
    p.append(part(s.circle(7.2, -9.6, 2.5, 8), 19, 20.8, 1.8, 'pyramidal'))
    p.append(part(s.circle(7.2, -9.6, 1.4, 8), 19.8, 25, 5.2, 'pyramidal'))
    # The gallery on three arches, its piers, and the little tower at its end.
    p.append(part(box(5.9, 10.1, -21.9, -11), 6.5, 15.1))
    p.append(part(box(5.5, 10.5, -21.9, -11), 15.1, 16.9, 1.8, 'gabled'))
    for a in (5.9, 9.4):
        for o in (-18.3, -14.8):
            p.append(part(box(a, a + .7, o - .35, o + .35), 0, 6.5))
    p.append(part(box(6.9, 11, -25.6, -21.6), 0, 17.4))
    p.append(part(box(6.5, 11.4, -26, -21.2), 17.4, 19.4, 2, 'pyramidal'))
    p.append(part(box(7.6, 10.3, -24.9, -22.3), 18.2, 22.4, 4.2, 'pyramidal'))
    # The lean-to room in the court at the foot of the house.
    lean([(0, -12.4), (4.8, -12.4), (4.8, -8.7), (0, -8.7)], 4.5, 8.7, 180)
    p.append(part(box(0, 4.8, -12.4, -8.7), 0, 4.5))
    # Number 14: a taller middle and two lower ends.
    hip(-25.5, -13.2, -.7, 9.5, 0, 15.5, 18.7)
    hip(-29.5, -21.5, 0, 8.6, 0, 13.2, 15.1)
    hip(-17.5, -9.3, .3, 8.85, 0, 13.4, 15.2)
    # The flat grey block with its link to the street house, the hall with a planted roof, the low roof over the court.
    p.append(part(s.ring([(-30.4, -7.2), (-27.2, -15.5), (-14.6, -10.6), (-15.7, -5.6), (-28, -5.6)]), 0, 11.3))
    p.append(part(box(-24.4, -22.5, -5.6, -.1), 0, 11))
    p.append(part(s.ring([(-19.5, -13), (-10, -34.2), (3.5, -29), (-6.7, -6.4)]), 0, 7.6))
    p.append(part(s.ring([(-22.5, -5.6), (-22.5, -.1), (-9.9, -.1), (-9.9, 7.8), (-5, 7.8), (-5, 3.2), (.4, 3.2), (.4, -5.3), (-3.4, -5.3), (-6.7, -6.4),
                          (-12, -9.8), (-15, -8)]), 0, 5.7))
    outer = s.ring([(-28.9, 8), (-28.9, .6), (-24.9, -.1), (-24.4, -5.6), (-28, -5.6), (-30.4, -7.2), (-27.2, -15.5), (-19.5, -12.5), (-10, -34.2), (3.5, -29),
                    (-6.7, -6.4), (-3.4, -5.3), (.4, -5.3), (.4, -8.7), (0, -8.7), (0, -12.4), (4.8, -12.4), (5.9, -11.5), (5.9, -21.9), (6.9, -21.9),
                    (6.9, -25.6), (11, -25.6), (11, -21.6), (10.1, -21.6), (10.1, -8.7), (15.2, -8.7), (15.2, 3.1), (19.3, 3.1), (19.3, 8.9), (15.2, 9.5),
                    (-5, 9.3), (-5, 7.8), (-9.9, 7.8), (-9.9, 8.3), (-13.8, 8.3), (-13.8, 8.9), (-24.9, 8.9), (-24.9, 8)])
    mark = ['..#......#.',
            '.###....###',
            '####.#..###',
            '###########',
            '###########',
            '#.##.#.#.##',
            '###########',
            '#.##.#.#.##',
            '###########',
            '#.##.#.#.##',
            '####.#.#.##']
    # From the garden and the street corner, looking north-north-west.
    return {'o': [outer], 'p': p, 'v': 330, 'g': mark}
