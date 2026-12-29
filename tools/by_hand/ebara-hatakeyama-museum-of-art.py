"""Ebara Hatakeyama Museum of Art, Shirokanedai, Tokyo: the 1964 hall with deep eaves and a balcony all round (the former
Hatakeyama Memorial Museum), and the tile-clad new wing of 2024 behind it, joined by a passage.

New wing: basic design New Material Research Laboratory (Hiroshi Sugimoto, Tomoyuki Sakakida), detailed design Taisei
(taisei-design.jp, whose site plan gives the arrangement; bijutsutecho.com). Measured: outlines from the city's 3D model
(Project PLATEAU, 2025) and the aerial of Japan's mapping agency; its middle roof level is 36.4 m above sea, about 10.5 m above
the hall's door. Estimated from photographs: the balcony (4 m), the hall's eaves (9 m), the passage (4.2 m), the sunk roof yard.
The site falls some 6 m from the hall's door to the street behind. All heights here are above the hall's door, so the new
wing is 8.4 m: its street wall, scaled from a photograph by its measured 16 m width, is about 14.8 m from the pavement, and
its lower south corner 2.7 m less. In truth, as here, the hall's roof stands about 2 m above the wing's.
The tea houses in the garden are left out.
`along` runs south-east from the entrance end (135 degrees), `out` runs south-west.
"""


def draw(h):
    s = h.site(135, 35.632306, 139.72689)
    walls = [(-14, -8.4), (11.2, -7.5), (10.8, 7.4), (-9.8, 6), (-9.7, 0.7), (-13.8, 0.5)]
    balcony = [(-15.7, -10.2), (13, -9.2), (12.5, 9.2), (-11.5, 7.7), (-11.4, 2.4), (-15.5, 2.2)]
    wing = [(13.1, 14.5), (36.1, 5.7), (41.9, 20.8), (28.6, 25.9), (30.1, 29.3), (15.5, 26.4), (11.9, 16.9)]
    yard = [(17, 17.2), (29.3, 12.4), (31.8, 13.8), (34.4, 20.4), (21, 25)]
    corner = [(39.5, 21.7), (40.9, 25.2), (30.1, 29.3), (28.6, 25.9)]
    link = [(-1.2, 6.7), (-1.2, 10.8), (11.9, 16.9), (13.1, 14.5), (8, 12.4), (7, 7.1)]
    p = [
        h.part(s.ring(walls), 0, 9),
        h.part(s.ring(balcony), 3.7, 4.1),
        h.part(s.ring([(-16.5, -11), (-12.9, -10.9), (-12.6, 3.2), (-16.2, 3)]), 8.8, 9.2),
        h.part(s.ring([(-12.9, -10.9), (13.8, -10), (13.3, 10), (-12.6, 8.9)]), 9, 10.6, 1.3, 'hipped'),
        h.part(s.ring(wing), 0, 6.2),
        [[s.ring(wing), s.ring(yard)], 6.2, 8.4, 0, '', None, 0],
        h.part(s.ring(corner), 0, 5.7),
        h.part(s.ring(link), 0, 4.2),
    ]
    mark = ['...#####...',
            '.#########.',
            '###########',
            '..#..#..#..',
            '..#..#..#..',
            '###########',
            '.#########.',
            '..#.....#..',
            '..#.....#..']
    outline = [[(-14, -8.4), (11.2, -7.5), (10.8, 7.4), (7, 7.1), (8, 12.4), (13.1, 14.5), (36.1, 5.7), (41.9, 20.8), (39.5, 21.7), (40.9, 25.2),
                (30.1, 29.3), (15.5, 26.4), (11.9, 16.9), (-1.2, 10.8), (-1.2, 6.7), (-9.8, 6), (-9.7, 0.7), (-13.8, 0.5)]]
    return {'o': [s.ring(r) for r in outline], 'p': p, 'v': 158, 'g': mark}
