"""Yap Living History Museum, Colonia: three thatched Yapese houses (a men's house and meeting houses) on a lawn.

An open-air museum with no single building. Plan: the three houses OpenStreetMap maps inside the museum's ground, each
about 12.5 x 7 m; Esri's aerial shows the southern two under thatch. Shapes: the Visit Yap photograph of all three from
the lawn, and a Flickr photograph of the southern house's gable from the south-east. Each stands on a stone platform and
has low walls, a steep roof and a ridge that rises to leaning, overhanging gables at both ends. Heights are estimated
from doors and a person in the photographs: platform 1 m, ridge about 7.6 m in the middle and 8.8 m at the gable tips.
The three are drawn alike. The low stone platforms round them and the stone money are left out.
`along` runs along the houses toward the lawn (bearing 107.7), `out` runs south-south-west, both from the pin.
"""


def draw(h):
    s = h.site(107.7, 9.5162265, 138.1216797)
    part = h.part
    p, o = [], []
    for e, n in ((-22.2, -2.1), (-17.0, 8.4), (-14.3, 19.2)):
        a, c = s.of([s.lon + e / s.k, s.lat + n / 111320])
        o.append(s.box(a - 7, a + 7, c - 4, c + 4))
        p.append(part(s.box(a - 7, a + 7, c - 4, c + 4), 0, 1.0))                         # the stone platform
        p.append(part(s.box(a - 5.4, a + 5.4, c - 2.9, c + 2.9), 1.0, 2.6))               # the walls
        p.append(part(s.box(a - 4.2, a + 4.2, c - 3.6, c + 3.6), 2.4, 7.6, 5.2, 'gabled'))
        for d in (-1, 1):
            lo, hi = sorted((a + d * 4.2, a + d * 6.2))
            q = part(s.box(lo, hi, c - 3.5, c + 3.5), 2.4, 8.2, 5.8, 'gabled')            # the ridge climbs to the ends
            q[6] = 1
            p.append(q)
            lo, hi = sorted((a + d * 6.2, a + d * 7.2))
            q = part(s.box(lo, hi, c - 1.6, c + 1.6), 5.6, 8.8, 3.2, 'gabled')            # and the tip leans out
            q[6] = 1
            p.append(q)
    mark = ['.....#.....',
            '.....#.....',
            '....###....',
            '....###....',
            '...#####...',
            '...#####...',
            '..#######..',
            '.#########.',
            '..#.#.#.#..',
            '..#######..',
            '###########']
    return {'o': o, 'p': p, 'v': 270, 'g': mark}
