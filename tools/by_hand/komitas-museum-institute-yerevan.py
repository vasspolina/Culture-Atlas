"""Komitas Museum-Institute, Yerevan: the arcaded hall of the 1950s Palace of Culture (Koryun Hakobyan), rebuilt with a new
stone-clad museum round its back by Artur Meschian, opened 2015: a low square block about a court, a roof deck with a wide
stair coming down from it, and a pointed double blade beside the stair.

OpenStreetMap's outline is right for the new block; the hall's front (21.4 m), the court, the deck, the stair and the blade
are measured on Esri's satellite picture. The heights are estimates, scaled on the front from its width in photographs
(cornice about 7.6 m and ridge about 11.4 m above the porch) and by comparison for the rest: the block 7.8 m, the blade
about 16 m. The north side is known only from above.
`along` runs 105.5 degrees, across the front from west to east; `out` runs 195.5 degrees, towards the forecourt.
"""


def draw(h):
    s = h.site(105.5, 40.1624131, 44.5024457)
    part, box = h.part, s.box
    p = []

    def lean(ring, base, top, rise, way):
        q = part(ring, base, top, rise, 'skillion')
        q[5] = way
        p.append(q)

    m, z = -6.0, 0.9          # the hall's middle line; its floor above the forecourt
    # The hall behind the front: a gabled nave, a little higher than the front.
    p.append(part(box(m - 8.1, m + 8.1, -4.7, 18.8), 0, 9.6))
    lean(box(m - 8.4, m, -4.7, 18.8), 9.6, 12.9, 3.3, 285.5)
    lean(box(m, m + 8.4, -4.7, 18.8), 9.6, 12.9, 3.3, 105.5)
    # The front: a wider gabled block with a porch cut into it, five arches between two solid piers.
    w, f, r = 10.7, 28.7, 25.9
    p.append(part(box(m - w, m + w, 18.8, r), 0, 8.5))
    p.append(part(box(m - w, m - 6.2, r, f), 0, 8.5))
    p.append(part(box(m + 6.2, m + w, r, f), 0, 8.5))
    for x in (-4.3, -2.1, 2.1, 4.3):
        p.append(part(box(m + x - .28, m + x + .28, f - .9, f - .1), z, 6.3))
    for x0, x1, crown in ((-6.2, -4.3, 7.3), (-4.3, -2.1, 7.3), (-2.1, 2.1, 8.5), (2.1, 4.3, 7.3), (4.3, 6.2, 7.3)):
        n = 2
        half = (x1 - x0) / 2
        for i in range(n):         # each arch closes in steps towards its crown
            k = half * (1 - (1 - (i + .5) / n) ** 2) ** .5
            lo, hi = 6.3 + (crown - 6.3) * i / n, 6.3 + (crown - 6.3) * (i + 1) / n
            c = m + (x0 + x1) / 2
            g = half - (half ** 2 - (half * (i + .5) / n) ** 2) ** .5
            if g > .12:
                p.append(part(box(m + x0, m + x0 + g, f - .9, f), round(lo, 2), round(hi, 2)))
                p.append(part(box(m + x1 - g, m + x1, f - .9, f), round(lo, 2), round(hi, 2)))
        if crown < 8.5:
            p.append(part(box(m + x0, m + x1, f - .9, f), crown, 8.5))
    lean(box(m - w - .6, m, 18.8, f + .6), 8.5, 12.3, 3.8, 285.5)
    lean(box(m, m + w + .6, 18.8, f + .6), 8.5, 12.3, 3.8, 105.5)
    # The round forecourt's steps.
    for i, rad in enumerate((14.6, 13.8, 13.0)):
        p.append(part(s.ring([(m - rad, f - 1)] + [(m + rad * c, f - 1 + rad * d) for c, d in
                 ((-.92, .38), (-.71, .71), (-.38, .92), (0, 1), (.38, .92), (.71, .71), (.92, .38))] + [(m + rad, f - 1)]),
                 0, .3 * (i + 1)))
    # The new museum: a square block round an open court, its roof a step higher round the court.
    c0, c1, d0, d1 = -11.0, -.8, -14.4, -5.5
    H, R = 7.8, 8.8
    p += [part(box(-24, 13, -23, d0), 0, H), part(box(-24, c0, d0, 5.4), 0, H), part(box(c1, 13, d0, 4.5), 0, H),
          part(box(13, 19.3, -14.4, -1.4), 0, H), part(box(13, 15.9, -1.4, 4.5), 0, H)]
    p += [part(box(-19.6, 9.6, -20.4, d0), H, R), part(box(-19.6, c0, d0, -4.7), H, R), part(box(c1, 9.6, d0, -4.7), H, R)]
    p.append(part(box(-15.2, 2.2, d1, -4.7), 0, 10.2))     # the wall between the court and the hall
    # The roof deck to the west and the stair that fans down from it.
    p.append(part(s.ring([(-37, -14.4), (-24, -14.4), (-24, 1), (-33.5, 1)]), 0, 7.4))
    n = 9
    west = lambda t: (-33.5 + 6.5 * t, 1 + 15 * t)
    east = lambda t: (-24 + 5 * t, 1 + 20.5 * t)
    for i in range(n):
        t0, t1 = i / n, (i + 1) / n
        p.append(part(s.ring([west(t0), east(t0), east(t1), west(t1)]), 0, round(7.4 - 6.2 * (i + .7) / n, 2)))
    e = [east(0), east(1)]
    lean(s.ring([e[0], (e[0][0] + .7, e[0][1]), (e[1][0] + .7, e[1][1]), e[1]]), 0, 8.4, 6.9, 195.5)
    # The blade: two thin slabs side by side, upright on the west and cut to a slope towards the deck.
    for o in (-11.4, -9.2):
        p.append(part(box(-43, -34, o, o + 1.4), 0, 8.2))
        lean(box(-43, -34, o, o + 1.4), 8.2, 16, 7.8, 105.5)
    p.append(part(box(-41, -36, -10, -9.2), 0, 7.4))
    # The curved wall at the stair's foot, and the ramp to the upper door on the east.
    p.append(part(s.arc(-24.5, 21.5, 9.2, 9.7, 55, 215, 16), 0, 1.5))
    lean(box(10.4, 14.4, 4.5, 28), 0, 3.6, 2.7, 195.5)
    outline = [(-24, -23), (13, -23), (13, -14.4), (19.3, -14.4), (19.3, -1.4), (15.9, -1.4), (15.9, 4.5), (2.1, 4.5), (2.1, 18.8),
               (m + w, 18.8), (m + w, f), (m - w, f), (m - w, 21.5), (-19, 21.5), (-27, 16), (-33.5, 1), (-37, -14.4), (-24, -14.4)]
    # The gable over its arches, the blade and the stair beside it.
    mark = ['#..........',
            '##.....#...',
            '##...#####.',
            '##..#######',
            '##..#######',
            '###.##...##',
            '######.#.##',
            '######.#.##',
            '######.#.##',
            '###########']
    return {'o': [s.ring(outline)], 'p': p, 'v': 35, 'g': mark}
