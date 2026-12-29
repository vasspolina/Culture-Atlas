"""Sheikh Jaber Al-Ahmad Cultural Centre, Kuwait City (SSH, named as lead designer): four faceted, titanium-clad halls.

OpenStreetMap maps the four halls as flat blocks of 20 m. Here each is folded: its roof is a set of triangles, traced
from Esri's aerial picture at 0.25 m a cell over OpenStreetMap's outlines, with a height given to each corner. No height
is published where I looked. They are estimates: from the view across the water (SSH, archinect.com), scaled by the
traced lengths, and from the shadows in the aerial picture, which agree to about 3 m. The theatre's peak is about 36 m,
the other three 25, 20 and 18 m. The walls that lean outward or inward are drawn upright where the roof stops; the long
curved wing of restaurants and the garden to the east are left out. `along` runs east, `out` south.
"""
import math

HALLS = [
    # the theatre, north-east: corners (x, y, height), then its triangles
    ([(765, 195, 21), (945, 97, 27), (1100, 85, 19), (1198, 147, 29), (1165, 240, 36), (1247, 290, 4), (1250, 490, 23),
      (1150, 575, 21), (1035, 500, 16), (1020, 395, 33), (908, 295, 26), (776, 295, 21)],
     [(0, 1, 11), (1, 10, 11), (1, 9, 10), (1, 4, 9), (1, 2, 4), (2, 3, 4), (3, 5, 4), (4, 5, 6), (4, 6, 9), (6, 7, 9), (7, 8, 9)]),
    # the hall in the middle, folded round its court
    ([(628, 347, 21), (755, 385, 20), (795, 393, 5), (770, 535, 8), (745, 545, 25), (850, 610, 20), (970, 558, 14), (1005, 695, 13),
      (895, 790, 13), (780, 805, 14), (573, 700, 25), (905, 600, 19)],
     [(0, 1, 4), (0, 4, 10), (1, 2, 3), (1, 3, 4), (4, 5, 10), (5, 9, 10), (5, 8, 9), (5, 11, 8), (11, 7, 8), (11, 6, 7)]),
    # the third
    ([(195, 755, 7), (325, 662, 9), (420, 725, 20), (495, 718, 8), (523, 960, 5), (505, 1020, 8), (447, 1070, 9), (320, 940, 14),
      (315, 828, 15), (355, 800, 17), (200, 790, 7)],
     [(0, 1, 10), (1, 9, 10), (1, 2, 9), (2, 3, 4), (2, 4, 9), (9, 4, 7), (9, 7, 8), (4, 5, 7), (5, 6, 7), (10, 9, 8)]),
    # the fourth, south-west
    ([(40, 765, 13), (150, 800, 14), (205, 945, 6), (205, 1072, 18), (100, 1172, 17), (60, 1030, 14), (320, 1045, 17), (330, 993, 5),
      (400, 1078, 4), (345, 1130, 12), (210, 1190, 12), (232, 1032, 8)],
     [(0, 1, 5), (1, 3, 5), (1, 2, 3), (3, 4, 5), (3, 10, 4), (3, 6, 10), (6, 9, 10), (6, 8, 9), (6, 7, 8), (3, 11, 6), (11, 7, 6)]),
]


def draw(h):
    s = h.site(90, 29.3592, 47.9552)

    def xy(q):
        return ((q[0] - 700) / 4, (q[1] - 700) / 4)
    p, o = [], []
    for corners, faces in HALLS:
        for f in faces:
            t = [(*xy(corners[i]), corners[i][2]) for i in f]
            (x0, y0, z0), (x1, y1, z1), (x2, y2, z2) = t
            det = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
            gx = ((z1 - z0) * (y2 - y0) - (z2 - z0) * (y1 - y0)) / det
            gy = ((x1 - x0) * (z2 - z0) - (x2 - x0) * (z1 - z0)) / det
            down = round(math.degrees(math.atan2(-gx, gy))) % 360     # the way it falls: x is east, y is south
            top, low = max(z0, z1, z2), min(z0, z1, z2)
            q = h.part(s.ring([(x, y) for x, y, _ in t]), 0, top)
            if top > low:
                q[3], q[4], q[5] = top - low, 'skillion', down
            p.append(q)
    # The ground: each hall's corners in order, without those that lie inside it.
    for (corners, _), inside in zip(HALLS, ((4, 9), (4, 11), (2, 9), (3, 6))):
        o.append(s.ring([xy(c) for i, c in enumerate(corners) if i not in inside]))
    # From the water: the theatre's long crest on the left, the smaller folded halls falling away to the right.
    mark = ['.##........',
            '######.....',
            '########...',
            '#.######.#.',
            '##.##.#####',
            '###########']
    return {'o': o, 'p': p, 'v': 145, 'g': mark}
