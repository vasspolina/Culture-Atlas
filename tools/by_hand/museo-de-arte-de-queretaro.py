"""Museo de Arte de Querétaro: the former convent of San Agustín, two storeys of arcades round a square court with a
fountain, beside the church of the same name.

OpenStreetMap maps no building here, only a point, so the plan is measured on Esri's aerial picture, good to about 1.5 m: a
court 19 m square, the arcaded walks round it, higher galleries to the north and west, and the front block on Calle Allende.
Photographs from the court show five bays a side on both floors and pinnacles on the piers; photographs of the church show
the plain wall with the museum's door at right angles to its front. No height is published. The walks (11.3 m) follow from
the measured width of a bay; the galleries (14.5 m) and the low range to the north (10 m) from the shadows between the roofs;
the front (14.3 m) from a person beside it. All good to about 1.5 m. The south end of the front block lies in the church's
shadow, and its line is an estimate. Not drawn: the church, which is still a church, and the roofs west of the west gallery,
which may or may not be the museum's.

`along` runs down the court to the south-south-east, with the street; `out` runs away from the street. Zero is the pin.
"""


def draw(h):
    s = h.site(162.5, 20.5909633, -100.3934582)
    p = []
    box = lambda a0, a1, o0, o1, top, base=0: p.append(h.part(s.box(a0, a1, o0, o1), base, top))
    a0, a1, o0, o1 = -16.4, 2.4, 8.2, 27.2          # the court
    # The walks: the vaults over each floor and the cornice, open to the court between the piers.
    def round_court(b0, b1, d0, d1, top, base):
        box(b0, a0, d0, d1, top, base)
        box(a1, b1, d0, d1, top, base)
        box(a0, a1, d0, o0, top, base)
        box(a0, a1, o1, d1, top, base)
    round_court(-20.6, 6.0, 4.4, 31.4, 6.1, 5.0)
    round_court(-20.6, 6.0, 4.4, 31.4, 11.3, 10.2)
    round_court(a0 - 0.6, a1 + 0.6, o0 - 0.6, o1 + 0.6, 11.7, 11.3)
    # The piers, five bays a side, each with its pinnacle.
    ln = [i / 5 for i in range(6)]
    pts = {(round(a0 + (a1 - a0) * t, 2), o) for t in ln for o in (o0, o1)} | {(a, round(o0 + (o1 - o0) * t, 2)) for t in ln for a in (a0, a1)}
    for a, o in sorted(pts):
        p.append(h.part(s.box(a - 0.45, a + 0.45, o - 0.45, o + 0.45), 0, 11.3))
        p.append(h.part(s.circle(a, o, 0.3, 8), 11.6, 12.8))
    # The fountain.
    p.append(h.part(s.circle((a0 + a1) / 2, (o0 + o1) / 2, 2.4, 8), 0, 1.3))
    p.append(h.part(s.circle((a0 + a1) / 2, (o0 + o1) / 2, 0.8, 12), 1.3, 2.6))
    # The galleries behind the walks to the north and the west, and the low range north of them.
    box(-25.0, -20.6, 0.0, 36.5, 14.5)
    box(-20.6, 4.4, 31.4, 36.5, 14.5)
    box(-31.2, -25.0, -4.5, 31.0, 10.0)
    # The wall that closes the south walk, towards the church.
    box(6.0, 6.6, 1.2, 31.4, 11.3)
    # The front block on the street, with the raised vault in its roof, and the door in its south wall.
    front = [(-31.2, -4.5), (-31.0, -6.6), (-20.9, -6.6), (-1.8, -8.2), (9.1, -8.2), (9.1, 1.0), (6.0, 1.2), (6.0, 4.4), (-20.6, 4.4), (-20.6, 0.0), (-25.0, 0.0), (-25.0, -4.5)]
    p.append(h.part(s.ring(front), 0, 14.3))
    box(-19.4, -8.4, -5.0, 2.4, 15.3, 14.3)
    box(9.1, 9.5, -5.9, -5.0, 5.0)
    box(9.1, 9.5, -0.9, 0.0, 5.0)
    box(9.1, 9.5, -5.9, 0.0, 6.4, 5.0)
    o = [s.ring([(-31.2, 31.0), (-31.0, -6.6), (-20.9, -6.6), (-1.8, -8.2), (9.1, -8.2), (9.1, 1.0), (6.6, 1.2), (6.6, 31.4), (4.4, 31.4), (4.4, 36.5), (-25.0, 36.5), (-25.0, 31.0)]), s.box(a0, a1, o0, o1)]
    mark = ['#..#...#..#',
            '###########',
            '###########',
            '##.##.##.##',
            '#...#.#...#',
            '#...#.#...#',
            '###########',
            '##.##.##.##',
            '#...#.#...#',
            '#...#.#...#',
            '#...#.#...#']
    # Seen from the south, over the court.
    return {'o': o, 'p': p, 'v': 345, 'g': mark}
