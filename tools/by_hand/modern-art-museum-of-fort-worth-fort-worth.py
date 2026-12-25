"""Modern Art Museum of Fort Worth, 3200 Darnell Street, Fort Worth (Tadao Ando, opened 14 December 2002).

Five long flat-roofed pavilions side by side in an L, each a concrete box inside a glass or metal-panelled skin under a
concrete roof slab that reaches well out past it. The three northern ones, about 63 m long, run east into a reflecting
pond; the two southern ones run about 124 m. At the east end of each roof stands a Y-shaped concrete column. Lower links
close the gaps between them, and an oval cafe stands in the pond against the long pavilions. West of the three
short pavilions is a raised lawn behind concrete walls. The entrance is on the south, a recess in the glass under the main
roof with two square columns.

Sources: the USGS laser survey of 2018 (TX_Pecos_Dallas_B3_2018), which gives the heights and plan positions below; Esri
aerial imagery; photographs of the pond ends, the entrance, the east end and the west lawn (ArchDaily, and Mary Ann
Sullivan's set at Bluffton University); and the museum's own page (five Y-shaped columns, forty feet).

Measured, above the ground at the south front: roofs 12.6 m, 17.6 m wide with 1.8 m between; links 10.9 m; cafe roof 4.6 m;
raised lawn 5.8 m, its walls 7 to 8 m; the walls at the east end 5.4 m; the cafe terrace wall 3.3 m. From the
photographs, scaled by the spacing of the pavilions: the glass 12.2 m wide, so 2.7 m in from the slab's edges; the Y
columns fork at 5.6 m and spread 7 m at the roof. Estimated: the slab's thickness (0.5 m), the glass 6 m back from the
east ends and 3 m from the west ones, the depth of the entrance recess, and the cafe's hidden south edge. Left out: the
white sunshades on the cafe terrace, which are moved about, the hedge on the raised lawn, and the service yard's sheds.

`along` runs north, turned 0.85 degrees east as the roofs are, `out` runs east, both in metres from the record's pin,
which stands on the second pavilion from the north.
"""
import math


def draw(h):
    s = h.site(0.85)
    part = h.part
    p = []
    link, glass, top = 10.9, 12.1, 12.6
    west, short, long_ = -35.4, 28.0, 88.4
    # The five roof slabs, north to south: (south edge, north edge, east end).
    slabs = [(8.4, 26.0, short), (-11.2, 6.6, short), (-30.8, -13.0, short), (-50.4, -32.6, long_), (-70.0, -52.4, long_)]
    bodies = []
    for i, (a0, a1, east) in enumerate(slabs):
        p.append(part(s.box(a0, a1, west, east), glass, top))
        b0, b1, w, e = a0 + 2.7, a1 - 2.7, west + 3.0, east - 6.0
        if i == 4:      # the entrance recess in the south front, with its two columns
            body = s.ring([(b0, w), (b1, w), (b1, e), (b0, e), (b0, 33.0), (b0 + 6, 33.0), (b0 + 6, 18.5), (b0, 18.5)])
            for o in (23.0, 28.5):
                p.append(part(s.box(b0 + 0.6, b0 + 1.4, o - 0.4, o + 0.4), 0, glass))
        else:
            body = s.box(b0, b1, w, e)
        p.append(part(body, 0, glass))
        bodies.append(body)
        # The Y column in front of the glass at the east end: a stem, and two arms that open to the slab.
        am, oc = (a0 + a1) / 2, east - 4.0
        p.append(part(s.box(am - 0.45, am + 0.45, oc - 0.45, oc + 0.45), 0, 5.6))
        n = 5
        for j in range(n):
            z0, z1 = 5.6 + (glass - 5.6) * j / n, 5.6 + (glass - 5.6) * (j + 1) / n
            c0, c1 = 3.1 * j / n, 3.1 * (j + 1) / n
            for g in (-1, 1):
                x = sorted((am + g * c0, am + g * (c1 + 0.45)))
                p.append(part(s.box(x[0], x[1], oc - 0.4, oc + 0.4), z0, z1))
    # The links in the gaps between the pavilions.
    for i, e in enumerate((8.7, 8.7, 8.7, 71.7)):
        p.append(part(s.box(slabs[i + 1][1] - 2.7, slabs[i][0] + 2.7, -22.6, e), 0, link))
    # The oval cafe, in the pond against the fourth pavilion's glass; its long axis runs to the south-east.
    clip = slabs[3][1] - 2.7
    oval = []
    for k in range(40):
        t = 2 * math.pi * k / 40
        x, y = 7.0 * math.cos(t), 10.6 * math.sin(t)
        oval.append((max(clip, -27.9 - 0.922 * x + 0.387 * y), 54.4 - 0.387 * x - 0.922 * y))
    cafe = s.ring(oval)
    p.append(part(cafe, 0, 4.6))
    # The cafe terrace's walls.
    p.append(part(s.box(-16.1, -15.7, 53.6, 73.3), 0, 3.3))
    p.append(part(s.box(-32.0, -16.1, 72.9, 73.3), 0, 3.3))
    # The raised lawn on the west, its walls, and the plant yard north of it.
    lawn = s.box(-24.9, 21.6, -53.6, west + 3.0)
    p.append(part(lawn, 0, 5.8))
    p.append(part(s.box(-25.3, 37.5, -54.0, -53.6), 0, 8.0))
    p.append(part(s.box(-25.3, -24.9, -53.6, west), 0, 6.9))
    p.append(part(s.box(21.6, 22.0, -53.6, west), 0, 7.0))
    p.append(part(s.box(22.0, 36.0, -42.4, -42.0), 0, 7.3))
    # The concrete walls round the east end.
    p.append(part(s.box(-71.1, -70.6, 62.0, 100.5), 0, 5.4))
    p.append(part(s.box(-33.4, -32.9, 75.5, 91.5), 0, 5.4))

    # Its mark: a pavilion end over the pond, the roof slab on a Y column.
    mark = ['###########',
            '.##.....##.',
            '..##...##..',
            '...##.##...',
            '....###....',
            '.....#.....',
            '.....#.....',
            '.....#.....',
            '#.#.#.#.#.#']
    # Seen from across the pond to the north-east, as in the photographs: the three pavilion ends over the water.
    return {'o': bodies + [cafe, lawn], 'p': p, 'v': 235, 'g': mark}
