"""National Folk Museum of Korea, 37 Samcheong-ro, Jongno-gu, Seoul, in the grounds of Gyeongbokgung (Kang Bong-jin,
built 1966 to 1972 as the national museum; the folk museum since 1993): a concrete building dressed as old Korea. A
five-roofed pagoda after the Palsangjeon of Beopjusa stands on three white balustraded terraces with a great stair up
their south front; to the north stand a three-roofed hall after the Mireukjeon of Geumsansa (north-east) and a
two-roofed hall after the Gakhwangjeon of Hwaeomsa (north-west), on a flat-roofed block round a court under a
saw-tooth skylight.

Sources: OpenStreetMap relations 5501516, 5501519 to 5501521 and the parts 370282508, -509, -512, -513 (plan of block,
terraces and halls); Esri aerial picture (skylight, stair, entrance canopy, ridges); Wikimedia Commons photographs
"Folk museum 1.jpg" and "Seoul 2017 04 National Folk Museum.JPG" (the south front), "Main entrance of the National Folk
Museum of Korea in April 2025.jpg" (from the south-west), "Korea-Seoul-National.folk.museum-01.JPG" (from the
south-east), "Korean pagoda.jpg" (the roofs). The mapped heights (11, 15 and 19 m) leave out the pagoda and are too low.

Measured: the plan. Estimated from the photographs, scaled by the width of the eaves and by people: terraces 11, 15 and
19 m, pagoda roof to 36.5 m with its finial to 40 m, north-east hall 26 m, north-west hall 23.5 m, block 9.5 m, south
wing 8 m, skylight 5 to 7 m. The separate buildings behind (north) and on the street (east) are left out.

`along` runs with the south front, a little south of east (bearing 93.6), from the pin; `out` runs to the south.
"""
import math


def draw(h):
    s = h.site(93.6)
    part, box = h.part, s.box
    p = []

    def hall(a0, a1, o0, o1, base, tiers, ridge_out, gable):
        """Roofs one over the other: (inset of the eave from the plan, height of the eave, rise of the roof)."""
        for n, (inset, eave, rise) in enumerate(tiers):
            w = inset + 3.0                                     # the walls stand in under the eaves
            p.append(part(box(a0 + w, a1 - w, o0 + w, o1 - w), base, eave + 0.3))
            base = eave + rise * 0.55
            r = box(a0 + inset, a1 - inset, o0 + inset, o1 - inset)
            last = n == len(tiers) - 1
            p.append([[r], eave, round(eave + rise, 2), rise, 'hipped', None, 0])
            if last:                                            # hip and gable: the upper roof ends in gables
                t, L = inset + 4.6, inset + 3.4
                g = box(a0 + t, a1 - t, o0 + L, o1 - L) if ridge_out else box(a0 + L, a1 - L, o0 + t, o1 - t)
                b = eave + rise * 0.45
                p.append([[g], round(b, 2), round(b + gable, 2), gable, 'gabled', 90 + 3.6 if ridge_out else 3.6, 0])

    # The flat-roofed block round the court.
    p.append(part(box(-58.5, -36, -70, 17.8), 0, 9.5))
    p.append(part(box(-36, -23.5, -67.5, -49.7), 0, 7))
    p.append(part(box(-36, -2.4, -49.7, -24), 0, 9.5))
    p.append(part(box(-2.4, 51.9, -32, -24), 0, 9.5))
    p.append(part(box(20, 52, -24, 3), 0, 9.5))
    p.append(part(box(8, 52.3, 3, 28.4), 0, 8))
    # The court's low roof with its saw-tooth skylights, set slantwise.
    p.append(part(box(-36, 20, -24, 4.6), 0, 5))
    t = math.radians(-34)
    for i in range(8):
        a, o = -26 + i * 4.7, -16.5 + i * 2.6
        run = min((o + 21.5) / -math.sin(t), (18 - a) / math.cos(t))
        e, f = a + run * math.cos(t), o + run * math.sin(t)
        nx, ny = -math.sin(t) * 1.7, math.cos(t) * 1.7
        p.append([[s.ring([(a - nx, o - ny), (e - nx, f - ny), (e + nx, f + ny), (a + nx, o + ny)])], 5, 6.8, 1.8, 'gabled', None, 0])
    # The entrance canopy on the south-west.
    p.append(part(box(-55.2, -36.2, 17.8, 32.4), 4.2, 4.9))
    p.append(part(s.circle(-54, 31, 0.5, 8), 0, 4.2))
    p.append(part(s.circle(-37.5, 31, 0.5, 8), 0, 4.2))
    # The three terraces, cut through in the middle of the south front by the great stair.
    L, R = -15.6, -9.6
    p.append(part(box(-32.4, 7.2, 4.6, 47.1), 0, 11))
    p.append(part(box(-32.4, L, 47.1, 60.4), 0, 11))
    p.append(part(box(R, 7.2, 47.1, 60.4), 0, 11))
    p.append(part(box(-28.6, 3.4, 4.6, 33.9), 11, 15))
    p.append(part(box(-28.6, L, 33.9, 47.1), 11, 15))
    p.append(part(box(R, 3.4, 33.9, 47.1), 11, 15))
    p.append(part(box(-25.1, 0.2, 7.5, 33.9), 15, 19))
    p.append([[box(L, R, 33.9, 63)], 0, 19, 12, 'skillion', 183.6, 0])
    p.append(part(box(L, R, 63, 73), 0, 7))                                    # over the archway, a landing
    for a0, a1 in ((L - 5, L), (R, R + 5)):
        p.append([[box(a0, a1, 64, 83)], 0, 7, 7, 'skillion', 183.6, 0])        # the two lower flights
        p.append(part(box(a0, a1, 60.4, 64), 0, 7))
    # The pagoda: five roofs, each smaller, and a finial.
    c, o, base = -12.6, 18.2, 19
    for w, eave, rise in ((8.7, 22.8, 2.2), (7.9, 26.0, 2.1), (6.4, 29.0, 1.9), (5.3, 31.6, 1.8), (4.4, 34.0, 2.6)):
        b = w - 2.3
        p.append(part(box(c - b, c + b, o - b, o + b), round(base, 2), eave + 0.3))
        p.append([[box(c - w, c + w, o - w, o + w)], eave, round(eave + rise, 2), rise, 'pyramidal', None, 0])
        base = eave + rise * 0.5
    p.append(part(s.circle(c, o, 0.35, 8), 36.3, 40))
    # The north-east hall with three roofs, its ridge north to south; the north-west hall with two, its ridge east to west.
    hall(22.6, 44.0, -26.2, -2.3, 9.5, ((0, 13.2, 3), (1.4, 17.2, 3), (3.2, 20.8, 3.2)), True, 3.8)
    hall(-47.7, -14.6, -46.6, -22.4, 9.5, ((0, 13.4, 3), (2.4, 17.6, 3.4)), False, 4.4)
    return {
        'o': [s.ring([(-58.5, 17.8), (-58.5, -70), (-23.5, -67.5), (-23.5, -49.7), (-2.4, -49.7), (-2.4, -32), (51.9, -32),
                      (52.3, 28.4), (7.2, 28.4), (7.2, 60.4), (-4.6, 60.4), (-4.6, 83), (-20.6, 83), (-20.6, 60.4),
                      (-32.4, 60.4), (-32.4, 17.8)])],
        'p': p,
        'v': 345,   # looking a little west of north: the stair, the terraces and the pagoda, the halls behind
        'g': [
            '.....#.....',
            '....###....',
            '.....#.....',
            '...#####...',
            '....###....',
            '..#######..',
            '...#####...',
            '.#########.',
            '..##.#.##..',
            '#####.#####',
            '####.#.####',
        ],
    }
