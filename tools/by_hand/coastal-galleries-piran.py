"""Coastal Galleries Piran (Obalne galerije): the Piran City Gallery, Tartinijev trg 3, on the corner of Tartini Square.

A white Neoclassical house of three storeys. Four tall fluted pilasters rise from a balcony across the whole front to an
entablature, and a wide segmental pediment stands on that like a bow. The long side towards the town hall has five arches at
street level. Renovated in 2012 to plans by Boris Podrecca (a sculpture-network listing).

Measured: the front (12.7 m), the side (17.6 m) and the bearing from OpenStreetMap; the ridged tile roof behind the pediment
from Esri's aerial picture. Seen in photographs: the front (culture.gov.si), the front with the long side from the square
(portoroz.si), and the back of the pediment from the hill (Flickr).
Estimated: every height, from the arches (about 3.6 m) in the view from the square. The mapped block goes on to the
north-west as other houses: these are left out. The side on the back lane was not seen.

`along` runs south-east, out of the front into the square (the front is at 0); `out` runs south-west, towards the town hall.
"""


def draw(h):
    s = h.site(123.2, 45.529016, 13.568249)
    part = h.part
    w, d, belt, eave = 12.7, 17.6, 4.7, 12.3
    p = [part(s.box(-d, 0.15, -w, 0.15), 0, belt),
         part(s.box(-d, 0, -w, 0), belt, eave),
         part(s.box(-d, 0.6, -w - 0.3, 0.45), eave - 0.4, eave),
         part(s.box(-0.1, 0.35, -w, 0.1), eave - 1.5, eave - 0.4),
         [[s.box(-d, -0.6, -w - 0.2, 0.3)], eave, eave + 2.1, 2.1, 'gabled', 123.2, 0]]
    # The balcony: its slab, the rail, and the brackets under it.
    p.append(part(s.box(0, 1.3, -w - 0.2, 0.3), belt, belt + 0.3))
    p.append(part(s.box(1.2, 1.3, -w - 0.2, 0.3), belt + 0.3, belt + 1.3))
    for i in range(7):
        o = -w + 0.6 + i * (w - 1.2) / 6
        p.append(part(s.box(0.1, 0.9, o - 0.15, o + 0.15), belt - 0.5, belt))
    # The four pilasters.
    for t in (0.05, 0.35, 0.65, 0.95):
        o = -w + t * w
        p.append(part(s.box(0, 0.3, o - 0.45, o + 0.45), belt + 0.3, eave - 1.5))
    # The bow of the pediment, in slices: a set-back field and the moulding along its edge.
    n, rise = 14, 2.4
    R = ((w / 2 + 0.4) ** 2 + rise ** 2) / (2 * rise)
    for i in range(n):
        x0, x1 = (-w / 2 - 0.4 + k * (w + 0.8) / n for k in (i, i + 1))
        z = eave + max(0.3, (R * R - ((x0 + x1) / 2) ** 2) ** 0.5 - R + rise)
        a, b = -w / 2 + x0, -w / 2 + x1
        p.append(part(s.box(-0.6, 0.1, a, b), eave, round(z, 2)))
        p.append(part(s.box(0.1, 0.6, a, b), round(max(eave, z - 0.6), 2), round(z, 2)))
    # Its mark: the bow, the entablature, the pilasters with a window at each end, the balcony, the openings below.
    mark = ['...#####...',
            '.##.....##.',
            '#.........#',
            '###########',
            '#..#...#..#',
            '#.##...##.#',
            '#.##...##.#',
            '###########',
            '.#########.',
            '.#.##.##.#.',
            '.#.##.##.#.']
    # The front and the long side, from the square.
    return {'o': [s.box(-d, 0, -w, 0)], 'p': p, 'v': 332, 'g': mark}
