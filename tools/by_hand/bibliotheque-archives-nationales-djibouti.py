"""Bibliothèque et Archives nationales de Djibouti, Balbala (a gift of China, built 2017-2019, opened 28 December 2020).

The plan and the roofs are from Esri World Imagery, which is sharp here; OpenStreetMap maps the three volumes as one outline,
about 2 m west of where the imagery shows them, and the drawing is set between the two. The fronts are from photographs on the
archives' own Facebook page and one of the finished building from the forecourt: two flat-roofed blocks, each with a solid outer
corner and tall piers under a deep eave, and between them a taller hall with six pointed arches on its gently curved front and
six more on its flat back, facing the court. The library block (east) is seen whole; the archives block is drawn as its mirror.
No height is published. They are read off the photographs against the mapped widths: the hall 13.6 m (its back is 36 m
wide), the blocks 11.5 m (their fronts are 42 m wide), the links about 9 m. The low wings behind are seen from above only: 7.8 m, from their shadows
against those of the blocks.
The separate service buildings to the south are left out. `along` runs north, from the back to the front on the forecourt;
`out` runs east.
"""
import math


def draw(h):
    s = h.site(349, 11.54543, 43.12129)
    p = []

    def box(a0, a1, o0, o1, z0, z1, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), z0, z1, roof, shape))

    # The two blocks: the wall set back behind piers on the front, a solid outer corner, the eave over them.
    piers = (9.0, 11.1, 13.2, 17.3, 25.4, 29.3, 31.6, 33.7, 35.7, 37.7, 39.7, 41.6)      # metres from the outer corner, on the photograph
    for a0, o0, o1, sky, huts, outer, way in ((-29.9, -64.7, -22.8, (-48.5, -40.3), (-53, -34), -64.7, 1),
                                              (-21.5, 27.3, 69.7, (44.5, 52.5), (38.8, 56.5), 69.7, -1)):
        box(a0, 43.0, o0, o1, 0, 11.5)
        box(43.0, 46.4, o0, o1, 9.8, 11.5)
        box(43.0, 46.4, *sorted((outer, outer + 7.8 * way)), 0, 9.8)
        for q in piers:
            o = outer + q * way
            box(44.6, 46.4, o - 0.4, o + 0.4, 0, 9.8)
        for i in range(8):
            a = -9.0 + 4.4 * i
            box(a, a + 4.4, *sky, 11.5, 12.1)
            box(a, a + 1.7, *sky, 12.1, 12.7)
        for o in huts:
            box(7.5, 12.5, o - 2.4, o + 2.4, 11.5, 13.5)
    # The hall between them: a flat back to the court, a shallow curve to the front with six pointed arches before the glass.
    ca, co, r = 13.0, 2.6, 39.2
    def bow(r):
        return [(ca + r * math.cos(math.radians(t)), co + r * math.sin(math.radians(t))) for t in [-26.7 + 53.4 * i / 14 for i in range(15)]]
    arc = bow(r)
    p.append(h.part(s.ring([(20.4, -15.0), (46.5, -15.0)] + bow(r - 1.5)[1:-1] + [(46.5, 20.2), (20.4, 20.2)]), 0, 13.6))
    deg = lambda x: math.degrees(math.asin(x / r))
    def skin(x0, x1, z0, z1):
        p.append(h.part(s.arc(ca, co, r - 1.6, r, deg(x0), deg(x1), 14 if x1 - x0 > 9 else 2), z0, z1))
    skin(-17.6, 17.6, 12.0, 13.6)
    for i in range(7):
        c = -15.15 + 5.05 * i
        for half, z0, z1 in ((0.5, 0, 8.8), (0.9, 8.8, 10.0), (1.4, 10.0, 11.0), (2.0, 11.0, 12.0)):
            skin(-17.6 if i == 0 else c - half, 17.6 if i == 6 else c + half, z0, z1)
    # The low links that join the hall to the blocks.
    box(34.7, 46.0, -22.8, -15.0, 0, 9)
    box(34.7, 46.0, 20.2, 27.3, 0, 9)
    # The low wings behind the blocks, each on a short passage.
    box(-46.6, -38.4, -64.3, -23.0, 0, 7.8)
    box(-38.4, -29.9, -56.8, -53.4, 0, 7)
    box(-39.4, -30.1, 28.0, 70.0, 0, 7.8)
    box(-30.1, -21.5, 59.0, 62.6, 0, 7)
    ring = [(46.6, -64.7), (46.6, -15.0)] + arc + [(46.6, 20.2), (46.6, 69.7), (-21.5, 69.7), (-21.5, 62.6), (-30.1, 62.6), (-30.1, 70),
            (-39.4, 70), (-39.4, 28), (-30.1, 28), (-30.1, 59), (-21.5, 59), (-21.5, 27.3), (34.7, 27.3), (34.7, 20.2), (20.4, 20.2),
            (20.4, -15), (34.7, -15), (34.7, -22.8), (-29.9, -22.8), (-29.9, -53.4), (-38.4, -53.4),
            (-38.4, -23), (-46.6, -23), (-46.6, -64.3), (-38.4, -64.3), (-38.4, -56.8), (-29.9, -56.8), (-29.9, -64.7)]
    # Two colonnaded blocks and the taller arcaded hall between them.
    mark = ['...#####...',
            '####.#.####',
            '#####.#####',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########']
    return {'o': [s.ring(ring)], 'p': p, 'v': 169, 'g': mark}
