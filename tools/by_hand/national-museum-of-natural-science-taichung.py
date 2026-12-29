"""National Museum of Natural Science, Guanqian Road, Taichung (built in four phases; the first opened in 1986).

Known from the plaza on Guanqian Road: a long tiled slab with a rounded end and four bands of windows, standing on
columns over the way through, a windowless box standing forward of it on columns, and a rounded stair tower behind.
From a night photograph on trip.com, the banner and history pictures on the museum's own site (nmns.edu.tw) and two
photographs on bunnyann.tw, which show the slab from the west and from the east; an interior view there shows the curved
window wall of the dinosaur hall. The rest of the museum, to the north, is drawn from Esri's satellite picture only.
The plan follows OpenStreetMap's outlines. No height is published: the slab's 29.5 m, the box's 16 m and the tower's
34 m are estimated from the storeys and the people in the photographs; the halls to the north, 5.5 to 16 m, are a
looser estimate. The oval in the middle court is a sunken floor, so it is not drawn. The greenhouse and the
botanical garden across the tram-lined road are separate buildings and are left out.
`along` runs 60 degrees (from the plaza through the slab), `out` runs 150 degrees, along the slab.
"""
import math


def draw(h):
    s = h.site(60, 24.1575, 120.66638889)
    p = []

    def add(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    def poly(pts, base, top):
        p.append(h.part(s.ring(pts), base, top))

    def half(a, o, r, d0, d1, n=12):
        return [(a + r * math.cos(math.radians(d0 + (d1 - d0) * i / n)), o + r * math.sin(math.radians(d0 + (d1 - d0) * i / n)))
                for i in range(n + 1)]

    # The slab: solid at both ends, open below between them.
    poly(half(-13.7, 107.4, 7.3, 180, 360) + [(-6.4, 119), (-21, 119)], 0, 29.5)
    add(-21, -6.4, 119, 148, 6.8, 29.5)
    add(-21, -6.4, 148, 176, 0, 29.5)
    for a in (-19.5, -8):
        for o in (126.5, 134, 141.5):
            add(a - 0.6, a + 0.6, o - 0.6, o + 0.6, 0, 6.8)
    # The stair tower on its far side.
    poly([(-6.4, 142.5), (-1, 143.2), (1.7, 146), (2.6, 149), (1.7, 152), (-1, 154.4), (-6.4, 154.4)], 0, 34)
    # The box in front, its near part on columns.
    add(-45.8, -21, 149, 158, 6.8, 16)
    add(-45.8, -21, 158, 192, 0, 16)
    for a in (-44.8, -37, -29):
        add(a - 0.6, a + 0.6, 149.6, 150.8, 0, 6.8)
    # The science centre and theatres north of the slab, with their terraces and inner court.
    add(-64.5, 4, 47, 57, 0, 14)
    add(-64.5, -47, 57, 100.5, 0, 14)
    add(-47, -21, 71, 100.5, 0, 14)
    add(-21, 4, 57, 95.5, 0, 14)
    add(4, 16, 77.5, 95.5, 0, 11)
    add(-55.3, -21.3, 100.5, 108, 0, 6.5)
    add(-76, -64.5, 56, 85, 0, 6.5)
    add(4, 9.5, 41, 77.5, 0, 6.5)
    # The west hall and its curved bay.
    add(-103, -60, -10, 46, 0, 15)
    poly([(-103, -2.2), (-115.4, -2.1), (-117, 2.2), (-118.2, 6.4), (-117.8, 12.3), (-117.3, 16.7), (-116.1, 20.3), (-114, 24.2),
          (-103, 24.2)], 0, 9)
    add(-101.6, -70, -30, -10, 0, 9)
    add(-104.5, -76, -68, -37, 0, 14)
    # The north hall.
    add(-70.3, -9, -78.5, -36, 0, 16)
    add(-76, -70, -46, -30, 0, 9)
    add(-60, -8.3, -36, -29.6, 0, 9)
    add(-62.6, -17.5, -92.6, -78.5, 0, 12)
    poly(half(-39.4, -92.6, 8, 180, 360), 0, 12)
    # The dinosaur hall: a quarter circle with a curved window wall.
    poly([(-9, -36.7), (-9, -76), (3.1, -76.6), (12.4, -72.9), (19.6, -68.2), (25, -60.1), (28.7, -52.1), (28.8, -36.7)], 0, 8.5)
    poly([(-8.5, -42)] + half(-8.5, -42, 25, 270, 360), 8.5, 12.5)
    # The entrance hall on the garden side, under a pyramid of glass, and its curved porch.
    add(-8.3, 7.2, -36, -28, 0, 8.5)
    add(-8.3, 8.4, -8, 20, 0, 8.5)
    add(-2.8, 7.2, 1.5, 12.5, 8.5, 12, 3.5, 'pyramidal')
    poly([(8.4, -10.8), (12.7, -10.9), (17.2, -4.1), (19.6, 1.6), (19.4, 8.7), (16.4, 15.4), (13, 19.7), (8.4, 19.8)], 0, 5.5)
    add(-8.3, -6, -28, -8, 0, 5.5)
    add(-8.3, -6, 20, 47, 0, 5.5)
    south = s.ring([(-84, 46), (9, 41), (9.5, 77.5), (16, 77.5), (16, 95.5), (-6.4, 100.5), (-6.4, 142.5), (2.6, 149), (-6.4, 154.4), (-6.4, 176),
                    (-21, 176), (-21, 192), (-45.8, 192), (-45.8, 149), (-21, 149), (-21, 108), (-55.3, 108), (-55.3, 100.5),
                    (-64.5, 100.5), (-64.5, 85), (-76, 85), (-76, 56)])
    west = s.ring([(-60, 46), (-103, 46), (-103, 24.2), (-114, 24.2), (-118.2, 6.4), (-115.4, -2.2), (-103, -2.2), (-101.6, -37), (-104.5, -37),
                   (-104.5, -68), (-76, -68), (-76, -37), (-70, -30), (-60, -10)])
    north = s.ring([(-70.3, -29.6), (-70.3, -78.5), (-62.6, -78.5), (-62.6, -92.6), (-39.4, -100.6), (-17.5, -92.6), (-17.5, -78.5), (3.1, -76.6),
                    (19.6, -68.2), (28.8, -52), (28.8, -36.7), (7.2, -36.7), (8.4, -10.8), (19.6, 1.6), (13, 19.7), (8.4, 20), (-8.3, 41), (-8.3, -29.6)])
    mark = ['...##......',
            '.##########',
            '.#.........',
            '.##########',
            '.#.........',
            '.##########',
            '.#.....####',
            '.##########',
            '.##.#..####',
            '.##.#..#.#.']
    return {'o': [south, west, north], 'p': p, 'v': 70, 'g': mark}
