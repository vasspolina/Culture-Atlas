"""Spazio Ilisso, Via Brofferio 23, Nuoro: the former Casa Papandrea, an early 20th-century villa on the street, with a lower range and a wing round
a court behind it (opened as a museum in December 2019; italia.it, sardegnacultura.it).

Plan: OpenStreetMap's outline, which agrees with the Region of Sardinia's 1:2,000 town map to 0.6 m; the inner lines are the town map's. Roof forms: an
Esri picture of November 2025 and the museum's drone photographs of the court. Heights are estimated: scaled from the 2.3 m street door in the
photograph of the villa from Via Brofferio (basement 2.8, floor line 6.2, eaves 9.3 m) and from the court doors (eaves about 6 m above the court, which
lies about 2.7 m above the street). Seen: the street side, the garden side with its stair to the first floor, and the court. The ground slopes; the model
stands on level ground at the street in front of the villa. Left out: chimneys, balconies, garden walls.

`along` runs east, `out` south, from 40.32205, 9.3341.
"""


def draw(h):
    s = h.site(90, 40.32205, 9.3341)
    part, r = h.part, s.ring

    def tilt(ring, base, top, rise, falls):
        q = part(ring, base, top, rise, 'skillion')
        q[5] = falls
        return q
    villa = [(-21.5, -6.0), (-11.4, -7.6), (-10.5, 3.4), (-20.0, 3.8)]
    p = [part(r(villa), 0, 9.0),
         part(r([(-22.1, -6.6), (-10.9, -8.3), (-9.9, 3.9), (-20.5, 4.4)]), 9.0, 11.2, 1.9, 'hipped'),
         tilt(r([(-11.4, -7.6), (-4.0, -8.7), (-3.4, -4.6), (-11.1, -3.4)]), 0, 10.9, 1.6, 352),      # north range, on the garden
         tilt(r([(-4.0, -8.7), (0.8, -9.3), (1.2, -5.9), (-3.5, -5.2)]), 0, 9.0, 1.0, 352),           # its lower end
         tilt(r([(-11.1, -3.4), (-3.4, -4.6), (4.4, -6.0), (7.3, -1.3), (1.6, -0.6), (-10.8, 0.9)]), 0, 10.0, 1.4, 172),   # court range
         tilt(r([(1.6, -0.6), (7.3, -1.3), (13.7, 7.9), (9.2, 9.9)]), 0, 10.0, 1.4, 232),             # wing
         tilt(r([(5.3, 4.9), (9.2, 9.9), (7.2, 11.2), (3.5, 6.4)]), 0, 8.6, 0.6, 232)]                # its forward half
    # the garden stair to the first floor, rising to the house, and its landing
    p.append(part(r([(-14.2, -8.6), (-10.0, -9.2), (-9.8, -7.8), (-14.0, -7.2)]), 0, 6.2))
    for i in range(5):
        y = -8.6 - 0.8 * i
        p.append(part(r([(-14.2, y), (-12.6, y - 0.2), (-12.6, y - 1.0), (-14.2, y - 0.8)]), 0, round(5.6 - 0.6 * i, 1)))
    o = [r([(-21.5, -6.0), (0.8, -9.3), (1.2, -5.9), (4.4, -6.0), (13.7, 7.9), (7.2, 11.2), (3.5, 6.4), (5.3, 4.9), (1.6, -0.6), (-10.8, 0.9), (-10.5, 3.4),
            (-20.0, 3.8)])]
    mark = ['..#######..',
            '.#########.',
            '###########',
            '##.##.##.##',
            '##.##.##.##',
            '###########',
            '##.##.##.##',
            '##.##.##.##',
            '###########',
            '##.#####.##']
    # From Via Brofferio, north-west of the house: the street side on the right, the garden side on the left.
    return {'o': o, 'p': p, 'v': 135, 'g': mark}
