"""Abashiri City Museum of Art: a low concrete range with a square porch, and a tall windowless block of dark red brick across the end.

Opened in 1972 (the record's source).
Plan traced on the aerial of Japan's mapping agency; OpenStreetMap's outline has the brick block about 2 m too far north. No
height is published and the city has no 3D model. Off photographs: the porch 4.7 m and the front 4.5 m, scaled from the
entrance doors; the brick block about 9.3 m and its lower half 8.6 m, from the street photograph against the known depths.
The east side and the south street side were seen only from the air: the back range, 4.8 m, is a guess from its not showing above
the front. Left out: the brick chimney, the plant on the roof, the sculptures and planters in front.
`along` runs almost east (bearing 81.9) from the middle of the building, `out` runs south; the entrance faces west.
"""


def draw(h):
    s = h.site(81.9, 44.019346, 144.267521)
    p = [
        # The concrete range, with a deep recess under the roof edge beside the porch.
        h.part(s.box(-6.4, 1.5, -21.6, -8), 0, 4.5),
        h.part(s.box(-3.9, 1.5, -8, 10.8), 0, 4.5),
        h.part(s.box(-8.4, -6.4, -21.6, -18.6), 0, 4.5),
        h.part(s.box(-8.4, -6.4, -18.6, -13.6), 3.3, 4.5),
        h.part(s.ring([(1.5, -21.6), (13.7, -21.6), (13.7, 23), (5, 23), (5, 12.6), (1.5, 12.6)]), 0, 4.8),
        # The porch: a flat slab on corner piers, up three steps.
        h.part(s.box(-10.2, -4, -13.7, -7.8), 3.4, 4.7),
        h.part(s.box(-10.2, -6.4, -13.7, -7.8), 0, 0.5),
        h.part(s.box(-10.2, -8.8, -13.7, -13), 0.5, 3.4),
        h.part(s.box(-10.2, -9.3, -8.7, -7.8), 0.5, 3.4),
        # The brick block.
        h.part(s.box(-18.8, -3.2, 10.8, 22.6), 0, 9.3),
        h.part(s.box(-3.2, 5, 15.4, 22.6), 0, 8.6),
    ]
    o = [(-8.4, -21.6), (13.7, -21.6), (13.7, 23), (5, 23), (5, 22.6), (-18.8, 22.6), (-18.8, 10.8), (-3.9, 10.8), (-3.9, -7.8),
         (-10.2, -7.8), (-10.2, -13.7), (-8.4, -13.7)]
    # The low front and its porch, the brick block behind.
    mark = ['......#####',
            '......#####',
            '......#####',
            '......#####',
            '###########',
            '###########',
            '##..##.####',
            '##..##.####']
    return {'o': [s.ring(o)], 'p': p, 'v': 150, 'g': mark}
