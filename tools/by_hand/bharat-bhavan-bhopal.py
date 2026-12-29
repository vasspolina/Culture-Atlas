"""Bharat Bhavan, Bhopal (Charles Correa, completed 1982): terraces and sunken courts stepping down to the Upper Lake.

From Correa's plan and long section on ArchDaily, the photographs with them (the white shells over the brick walls seen
from the road, the grass roofs, the courts, the amphitheatre above the lake) and Esri's aerial picture, on which every terrace, court
and shell can be placed. OpenStreetMap maps only the fence. Plan positions are read off the aerial, good to about 1 m.
Heights are measured on the section, scaled by matching its length to the aerial: road and grass roofs 3.8 m above the
court floors, the upper block's walls 8.2 m, its shells 13.2 m. The real ground falls about 8 m to the lake; the map is
flat, so the court floors are taken as the ground and the rooms below them on the lake side are left out, as are the
sheds added later beside the lake. `along` runs down to the lake (bearing 320), `out` runs north-east; zero is the pin.
"""
import math


def draw(h):
    s = h.site(320, 23.246949, 77.3921165)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(part(s.box(a0, a1, o0, o1), base, top))

    def shell(a0, a1, o0, o1, ca, co, base, top, n=6):
        """A concrete shell: a square foot drawn in, step by step, to a round skylight that sits off its middle."""
        m = 24
        for k in range(n):
            t = (k + 0.5) / n
            pts = []
            for i in range(m):
                x = 2 * math.pi * i / m
                c, q = math.cos(x), math.sin(x)
                f = 1 / max(abs(c), abs(q))
                foot = ((a0 + a1) / 2 + c * f * (a1 - a0) / 2, (o0 + o1) / 2 + q * f * (o1 - o0) / 2)
                eye = (ca + 1.5 * c, co + 1.5 * q)
                pts.append((foot[0] + (eye[0] - foot[0]) * t, foot[1] + (eye[1] - foot[1]) * t))
            p.append(part(s.ring(pts), base + (top - base) * k / n, base + (top - base) * (k + 1) / n))

    # The upper block along the south-west: galleries and theatre under paved roofs, with the two big shells.
    box(-53, -30, -26, -2, 7.6)
    box(-53, -38, -2, 10.5, 7.6)
    box(-30, -17, -50, -1, 8.2)
    box(-17, 8, -38, -0.5, 8.2)
    box(8, 19, -38, -2, 7.2)
    shell(-51, -41, -25, -13, -43.5, -16.5, 7.6, 13.2)
    shell(-29, -17, -15, -2, -20.5, -9, 8.2, 13.2)
    # The square block at the corner with its four small skylights.
    box(-60, -34, -53, -29, 8.2)
    for a in (-52.5, -43):
        for o in (-47, -38):
            box(a - 2, a + 2, o - 2, o + 2, 9.2, 8.2)
    # The grass roofs, level with the road, round the three sunken courts.
    box(-38, -3, -1, 21, 3.8)
    box(-3, 19, -1, 8.5, 3.8)
    box(-6.5, -2, 21, 44, 3.8)
    box(-2, 18, 31, 44, 3.8)
    box(18, 33.5, 19, 43, 3.8)
    box(-38, -6.5, 41, 43.5, 3.8)
    box(-28, -12.5, 43.5, 78.5, 3.8)
    box(9, 21, 44, 78.5, 3.8)
    box(-12.5, 9, 66.5, 78.5, 3.8)
    box(21, 33.5, 52.5, 77.5, 3.0)
    shell(0, 9.5, 67, 76.5, 7.8, 73.5, 3.8, 8.8)
    # The entrance: the landing at the road's level and the broad steps down into the first court, with its planter.
    box(-46, -38, 10.5, 43.5, 3.6)
    for k in range(4):
        box(-38 + 3 * k, -35 + 3 * k, 21, 41, 2.9 - 0.75 * k)
    box(-19, -13, 28, 34.5, 0.7)
    box(-17.5, -14.5, 7.5, 11, 4.9, 3.8)
    # The amphitheatre: a quarter circle of rows stepping down from the terrace to the stage by the lake.
    ca, co = 55.0, 20.0

    def bow(r, d0, d1, n=14):
        return [(ca + r * math.cos(math.radians(d0 + (d1 - d0) * i / n)), co + r * math.sin(math.radians(d0 + (d1 - d0) * i / n)))
                for i in range(n + 1)]
    p.append(part(s.ring([(19, -15), (56, -15), (56, -1)] + bow(21, 270, 180) + [(31, 20), (31, 17), (19, 17)]), 0, 3.8))
    n = 6
    for k in range(n):
        r = 10.5 + 10.5 * k / n
        p.append(part(s.arc(ca, co, r, 10.5 + 10.5 * (k + 1) / n, 180, 270, 14), 0, round(0.8 + 0.5 * k, 2)))
    p.append(part(s.ring([(63, 29), (44.5, 29), (44.5, 20)] + bow(10.5, 180, 270)[1:] + [(63, 9.5)]), 0, 0.4))
    outline = [(-60, -53), (-34, -53), (-34, -50), (-17, -50), (-17, -38), (19, -38), (19, -15), (56, -15), (56, 9.5), (63, 9.5),
               (63, 29), (44.5, 29), (44.5, 20), (33.5, 20), (33.5, 77.5), (21, 78.5), (-28, 78.5), (-28, 43.5), (-46, 43.5),
               (-46, 10.5), (-53, 10.5), (-53, -29), (-60, -29)]
    # Its mark: the white shells over the long terrace walls.
    mark = ['...#.......',
            '..###...#..',
            '..###..###.',
            '.#####.###.',
            '###########',
            '######.....',
            '###########',
            '###########']
    # Seen from the road, as in the photograph of the shells: the camera looks north-west to the lake.
    return {'o': [s.ring(outline)], 'p': p, 'v': 340, 'g': mark}
