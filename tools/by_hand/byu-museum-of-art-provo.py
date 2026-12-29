"""Brigham Young University Museum of Art, on the campus at Provo, Utah.

One tall block of pinkish stone, all at one height, with a many-cornered plan: two long arms west and east, a square one north
and a point south, joined by slanting walls, with small pointed corners of glass between. The entrance is a deep
opening in the slanting north-east wall, above a low raised forecourt. On the roof stand a glass pyramid over the middle of the building
and a V of ridged skylights over the north arm.

Measured, on the federal laser survey of 2013 (USGS_LPC_UT_WasatchFault_L3_2013), above the drive on the north side: walls
10.7 m, forecourt 1.3, skylight ridges 12.4, pyramid at least 14.4 (its tip drawn at 14.9); the walls' places too, since OpenStreetMap's outline (way 40746193) has the
same shape but is about 2 m short to the east and south. Photographs of the entrance side (worldatlas.com, movetoprovoutah.com, medicinemangallery.com), the
west garden (utahvalley.com), the overhanging point (magazine.byu.edu) and the university's own scanned model (3dbyu.byu.edu). Estimated from photographs: the entrance, 8.3 m wide and 8.4 high, its depth of 3, and
the south point's lower storey standing back under the one above, 3 m deep and up to 4.3.
Left out: the garden, the sunken yard on the north-west, planters, the sculptures in front, windows, plant on the roof.

`along` runs east (bearing 90) from the record's pin, `out` runs south.
"""


def draw(h):
    s = h.site(90, 40.25083333, -111.64805556)
    a = [(-10.8, -21.8), (0.9, -21.8), (6, -26.8), (11, -21.8), (22.6, -21.8), (22.6, -9.3)]     # north arm
    b = [(34.3, 2.4), (44.6, 2.4), (44.6, 10.8), (46.6, 13.1), (44.6, 15.4), (44.6, 26), (36, 26), (33.6, 28.3), (31.2, 26), (16.7, 26)]
    c = [(-4.1, 26.6), (-18.3, 26.6), (-20.9, 29), (-23.5, 26.6), (-32.8, 26.6), (-32.8, 16.4), (-34.6, 14.2), (-32.8, 12), (-32.8, 3.3), (-24.2, 3.3), (-10.8, -9.9)]
    door = [(26.7, -5.2), (24.6, -3.1), (30.5, 2.8), (32.6, 0.7)]                                # the deep entrance
    tip = [(6, 36.7)]
    low = [(12.7, 30), (6, 32.4), (-0.7, 30)]
    whole = a + b + tip + c
    p = [
        h.part(s.ring(a + door + b + low + c), 0, 4.3),
        h.part(s.ring(a + door + b + tip + c), 4.3, 8.4),
        h.part(s.ring(whole), 8.4, 10.7),
        h.part(s.ring([(22.6, -17), (26, -16), (31.5, -10), (33.5, -6), (38.5, -4.5), (39.5, 2.4), (34.3, 2.4)] + door[::-1] + [(22.6, -9.3)]), 0, 1.3),
        h.part(s.circle(6, 14, 4.9, 8), 10.7, 14.9, 4.2, 'pyramidal'),
    ]
    for x0, x1 in ((-5.8, 6), (17.8, 6)):           # the V of skylights, each a ridge falling to both sides
        d = 1 if x1 > x0 else -1
        y0, y1, w = -17.6, -5.8, 1.9
        q = h.part(s.ring([(x0 - d * w, y0 + w), (x0 + d * w, y0 - w), (x1 + d * w, y1 - w), (x1 - d * w, y1 + w)]), 10.7, 12.4, 1.7, 'gabled')
        p.append(q)
    return {'o': [s.ring(whole)], 'p': p, 'v': 225, 'g': [
        '.....#.....',
        '....###....',
        '###########',
        '###########',
        '####...####',
        '#.##...##.#',
        '#.##...##.#',
        '#.##...##.#',
        '###########']}
