"""MMAG Foundation, 30 Othman Bin Affan Street, Jabal Amman: the Abu Al Huda villa with its court, and the library.

From the foundation's own photographs (mmagfoundation.org, the pages of its spaces), one at forma.org.uk and Esri World
Imagery from above. The villa is a flat-roofed stone house whose court front, with pointed windows and a door, stands
one storey high; the hill falls away, and its lower storey shows beside the court. The library is a one-storey stone
shop on the street. Both outlines are OpenStreetMap's, named there and tagged with the foundation as operator. No
height is published: the villa's court front (4.6 m) is scaled from its door, taken as 3.6 m to the arch's point; the
library (4.3 m) from its shopfront. The lower storey (3.2 m) and the court's size are estimates. The ground is drawn
level at the lower garden, and the library's street front at the same level, though the street is higher.
Left out: Villa Kawar, also used by the foundation, and the cottage, which the photographs do not place surely.
`along` runs east-southeast with the court front, `out` runs from it towards the street, from the villa's west corner.
"""
import math


def draw(h):
    lat0, lon0 = 31.9507754, 35.9318721
    k = math.cos(math.radians(lat0)) * 111320
    def ll(e, n):
        return [round(lon0 + e / k, 6), round(lat0 + n / 111320, 6)]
    s = h.site(117.1, lat0 + 23.3 / 111320, lon0 - 14.3 / k)
    part = h.part
    L, D, C, T = 17.7, -17.4, 3.2, 7.8     # the front's length, the depth, the court's level, the parapet

    def flat_roofed(ring, top):
        """Walls to just under the top, and the parapet that stands round the roof."""
        n = len(ring)
        ca, co = sum(q[0] for q in ring) / n, sum(q[1] for q in ring) / n
        inner = [(a + (ca - a) * 0.05, o + (co - o) * 0.05) for a, o in ring]
        out = [part(s.ring(ring), 0, top - 0.45)]
        for i in range(n):
            j = (i + 1) % n
            out.append(part(s.ring([ring[i], ring[j], inner[j], inner[i]]), top - 0.45, top))
        return out

    villa = [(0, 0), (L, 0), (L, D), (0, D)]
    p = flat_roofed(villa, T)
    # The court before it, level with the main floor, its railing on the garden side and the high wall at its east end.
    p.append(part(s.box(6.0, L, 0, 10.0), 0, C))
    p.append(part(s.box(6.0, 6.1, 0, 10.0), C, C + 1.0))
    p.append(part(s.box(L - 0.4, L, 0, 10.0), C, C + 3.9))
    # The library on the street.
    lib = [s.of(ll(e, n)) for e, n in ((-36.9, 19.2), (-27.3, 18.4), (-28.1, 8.3), (-38.1, 9.9))]
    p += flat_roofed(lib, 4.3)
    o = [s.ring([(0, 0), (6.0, 0), (6.0, 10.0), (L, 10.0), (L, D), (0, D)]), s.ring(lib)]
    # Its mark: the court front with a pointed door between two pointed windows.
    mark = ['###########',
            '###########',
            '##.##.##.##',
            '#...#.#...#',
            '#...#.#...#',
            '#####.#####',
            '#####.#####']
    # Seen from the court: the camera looks north-northeast.
    return {'o': o, 'p': p, 'v': 27, 'g': mark}
