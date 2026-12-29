"""National Photographic Archive (National Library of Ireland), Meeting House Square, Temple Bar, Dublin.

By O'Donnell + Tuomey, built with the DIT School of Photography above it, and opened in the later 1990s: a brick block on the
north side of the square, its west side carried on one long shallow arch, with three zinc bays above.

Sources: OpenStreetMap ways 316377242 and 316377245 (position and outline); the architects' own plan, elevations and
axonometrics as printed by Arquitectura Viva, which give every main proportion; photographs from the architects' site,
Arquitectura Viva and archiseek.com. Scaled from the drawings, with the mapped south front of 14.9 m as the measure:
parapet 15.2 m, roof boxes 16.7 m, stair tower 13 m, arch 18 m wide and 3 m high, bays from 9.6 m up. Estimated: how far
the bays stand out (0.8 m), and the lower roofs behind the east half (12.5 m and 11.5 m).

`along` runs east (bearing 86.3) with the front on the square; `out` runs south, toward the square.
"""
import math


def draw(h):
    s = h.site(86.3, 53.345279, -6.265375)
    part, box = h.part, s.box
    W, N, S = -3.7, -2.9, 18.6      # the west bar's west face, north end and south front
    mid, half, rise = 7.7, 9.0, 3.0
    r = (half * half + rise * rise) / (2 * rise)
    p = [
        # The west bar: whole above the arch, set back 1.3 m behind it at the ground.
        part(box(W, 2.6, N, S), rise + 0.1, 15.2),
        part(box(W + 1.3, 2.6, N, S), 0, rise + 0.1),
        part(box(W, W + 1.3, N, mid - half), 0, rise + 0.1),
        part(box(W, W + 1.3, mid + half, S), 0, rise + 0.1),
    ]
    # The arch, cut in upright slices.
    n = 14
    for i in range(n):
        t0, t1 = -half + 2 * half * i / n, -half + 2 * half * (i + 1) / n
        z = math.sqrt(r * r - ((t0 + t1) / 2) ** 2) - (r - rise)
        p.append(part(box(W, W + 0.7, mid + t0, mid + t1), round(z, 2), rise + 0.1))
    # Three zinc bays high on the west side, and a glazed box on the roof behind each.
    for o in (-1.7, 5.3, 12.3):
        p.append(part(box(W - 0.8, W, o, o + 2.6), 9.6, 15.2))
        p.append(part(box(-1.7, 0.9, o + 0.9, o + 3.7), 15.2, 16.7))
    p += [
        # The front on the square: the recessed strip, then the east half with its own roof box.
        part(box(2.6, 4.7, 11.4, S - 0.3), 0, 14.7),
        part(box(4.7, 11.3, 11.3, S), 0, 15.2),
        part(box(6.9, 9.5, 13.4, 16.2), 15.2, 16.7),
        # The projection box over the door.
        part(box(-1.4, 2.4, S, S + 1.2), 2.5, 5.2),
        # Behind: the lower middle, and the stair tower on the north.
        part(s.ring([(2.6, 4.4), (10.4, 4.4), (10.3, 11.3), (2.6, 11.4)]), 0, 12.5),
        part(s.ring([(2.6, -2.4), (5.2, -2.4), (5.2, 1.2), (8.4, 1.3), (9.0, 4.4), (2.6, 4.4)]), 0, 11.5),
        part(s.ring([(4.8, -5.4), (7.6, -5.8), (8.4, 1.3), (5.2, 1.2)]), 0, 13.0),
    ]
    mark = ['.###...###.',
            '#####.#####',
            '##.##.##.##',
            '##.##.##.##',
            '###########',
            '#..########',
            '###########',
            '#..###...##',
            '#..#.#...##',
            '#..#.#...##']
    return {'o': [s.ring([(W, N), (2.6, N), (4.8, -2.4), (4.8, -5.4), (7.6, -5.8), (8.4, 1.3), (9.0, 4.4), (10.4, 4.4),
                          (10.3, 11.3), (11.3, 11.3), (11.3, S), (W, S)])],
            'p': p, 'v': 25, 'g': mark}
