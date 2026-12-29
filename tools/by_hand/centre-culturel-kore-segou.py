"""Centre Culturel Kore, Sebougou, Segou: red earth buildings round a court, with pointed buttresses.

From the photographs on the centre's own site (koresegou.org: the entrance front from two sides, the gates, the court,
the thatched restaurant), its 2021-2022 programme and Esri's aerial view. The centre's own map puts it on the record's
pin. OpenStreetMap maps the buildings without names, and their outlines are used here, all set in the hedged yard round
the court; the houses south of it are left out.
The entrance front, lower on the left and taller on the right with four pointed doors, is taken to be the long hall on
the street: its size, the open ground before it and the gate to its right fit, but no plan confirms it. Which of the
other blocks holds the museum is not known. Heights are estimates from the doors (about 2.4 m) and people at the gate.
`along` runs down the street front of the hall from north to south; `out` runs towards the street.
"""


def draw(h):
    k = 111320 * 0.97269
    s = h.site(151.1, h.pin[0] + 7.1 / 111320, h.pin[1] - 22.7 / k)
    part = h.part

    def ring(pts):
        r = [[round(h.pin[1] + e / k, 6), round(h.pin[0] + n / 111320, 6)] for e, n in pts]
        return r + [r[0]]
    p = []

    def pillar(a, o, top, w=0.45):
        p.append(part(s.box(a - w, a + w, o - w, o + w), 0, top, 0.8, 'pyramidal'))
    L, D, M = 19.9, 9.4, 10.0
    # The hall: the lower part and the taller one, with buttresses down both long sides and the south end.
    p.append(part(s.box(0, M, -D, 0), 0, 4.7))
    p.append(part(s.box(M, L, -D, 0), 0, 6.0))
    for a in (0.4, 4.7, 6.5):
        pillar(a, 0.1, 5.5)
    for a in (10.4, 13.8, 15.3, 19.4):
        pillar(a, 0.1, 7.0)
    for a in (0.4, 3.6, 6.8):
        pillar(a, -D - 0.1, 5.5)
    for a in (10.4, 13.4, 16.4, 19.4):
        pillar(a, -D - 0.1, 7.0)
    for o in (-3.2, -6.3):
        pillar(L + 0.1, o, 7.0)
    # The wall with an arch and the gate, to the right of the hall.
    p.append(part(s.box(L, L + 3.6, -4.6, -4.2), 0, 3.4))
    pillar(L + 4.0, -4.4, 3.9)
    # The north block, its corners and buttresses.
    north = [(-26.9, 36.3), (-18.7, 42.8), (-15.7, 39.1), (-11.8, 42.2), (-6.6, 35.7), (-18.7, 26.1)]
    p.append(part(ring(north), 0, 4.6))
    for e, n in [(-26.7, 36.2), (-24.0, 32.9), (-21.3, 29.5), (-18.7, 26.4), (-15.7, 28.6), (-12.7, 31.0), (-9.7, 33.4), (-6.9, 35.7)]:
        a, o = s.of([h.pin[1] + e / k, h.pin[0] + n / 111320])
        pillar(a, o, 5.4)
    # The east side of the court: the thatched restaurant, open on posts, and two earth blocks.
    thatch = [(-4.5, 32.5), (1.5, 35.8), (7.9, 24.3), (1.9, 21.0)]
    p.append(part(ring(thatch), 2.2, 5.0, 2.6, 'hipped'))
    for e, n in [(-3.9, 32.3), (1.3, 35.2), (7.3, 24.5), (2.1, 21.6), (-0.8, 27.0), (4.4, 29.8)]:
        a, o = s.of([h.pin[1] + e / k, h.pin[0] + n / 111320])
        p.append(part(s.box(a - 0.12, a + 0.12, o - 0.12, o + 0.12), 0, 2.6))
    p.append(part(ring([(-0.8, 17.8), (5.7, 21.3), (8.4, 16.4), (1.9, 12.9)]), 0, 4.0))
    east = [(3.1, 12.2), (9.2, 15.2), (14.2, 5.1), (8.1, 2.0)]
    p.append(part(ring(east), 0, 4.6))
    for e, n in [(3.1, 12.1), (4.8, 8.7), (6.5, 5.4), (8.2, 2.1)]:
        a, o = s.of([h.pin[1] + e / k, h.pin[0] + n / 111320])
        pillar(a, o, 5.4)
    # The small buildings on the street side and behind the north block.
    small = [[(-29.0, 19.2), (-25.0, 21.4), (-20.8, 13.8), (-24.8, 11.5)], [(-35.1, 23.8), (-31.7, 25.7), (-29.0, 20.8), (-32.4, 18.9)],
             [(-33.3, 31.8), (-27.5, 35.5), (-24.2, 30.4), (-29.9, 26.7)], [(-11.6, 44.2), (-5.2, 48.9), (-1.9, 44.3), (-8.2, 39.6)]]
    for r in small:
        p.append(part(ring(r), 0, 3.4))
    o = [s.box(0, L, -D, 0)] + [ring(r) for r in [north, thatch, [(-0.8, 17.8), (5.7, 21.3), (8.4, 16.4), (1.9, 12.9)], east] + small]
    # Its mark: the entrance front, lower on the left, with its pointed buttresses and doors.
    mark = ['.....#.#..#',
            '.....#.#..#',
            '#..#.######',
            '#..#.######',
            '###########',
            '###########',
            '#.##.##.#.#',
            '#.##.##.#.#']
    return {'o': o, 'p': p, 'v': 61, 'g': mark}
