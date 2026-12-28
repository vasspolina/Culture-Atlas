"""Tokyo Photographic Art Museum (TOP Museum), Yebisu Garden Place: a long narrow block with a tall framed porch on two columns.

The plan is OpenStreetMap's outline and the roofs of the city's 3D model (Project PLATEAU), which agree with the aerial picture of
Japan's mapping agency. Heights are that model's, counted from the street before the porch (34.5 m above the sea on the agency's
lidar): main roof 19.9 m, plant rooms 22 to 23.6 m, the glazed bridge on the railway side 15.1 m. The plaza at the north end lies
4 m lower; the ground is drawn flat. The porch is measured on a square-on photograph, scaled to the 18 m front: floor 2.4 m,
soffit 12.8 m, columns 1.1 m thick. Its depth is estimated. The rest of Yebisu Garden Place, which stands against it, is left out.
`along` runs east-north-east (66.2 degrees) with the porch, `out` south-south-east through it to the street.
"""

def draw(h):
    s = h.site(66.2, 35.641712, 139.713295)
    body = [(-14, -30.4), (-7.7, -30.4), (-1.9, -32.7), (-0.9, -30.8), (-0.9, -21.8), (2.5, -21.8), (2.5, -13), (5.8, -13), (5.8, -4), (8.6, -4), (8.6, 19.5), (4.4, 19.5)]
    def ramp(a0, a1, top):
        q = h.part(s.box(a0, a1, 53, 58), 0, top, round(top - 0.1, 2), 'skillion')
        q[5] = 156.2
        return q
    p = [
        h.part(s.ring(body + [(4.4, 44.5), (-14, 44.5)]), 0, 19.9),
        h.part(s.ring([(-5.9, -16.7), (-3.1, -16.7), (-3.1, -21.8), (2.5, -21.8), (2.5, -13), (5.8, -13), (5.8, -7.2), (-5.9, -7.2)]), 19.9, 23.4),
        h.part(s.ring([(-2.6, -2), (3.8, -2), (3.8, 17.8), (0.5, 17.8), (0.5, 4.4), (-2.6, 4.4)]), 19.9, 22),
        h.part(s.box(-2.9, 4.4, 17.8, 22.4), 19.9, 23.4),
        h.part(s.box(-14, -9.3, 21.9, 32.9), 19.9, 23.6),
        h.part(s.box(-15.5, -14, -30.4, -3.5), 10.6, 15.1),      # the glazed bridge on the railway side
        # The porch: side walls, the deep frame over it, the gallery level behind, the bay on its two columns.
        h.part(s.box(-14, -12.4, 44.5, 50.1), 0, 16.7),
        h.part(s.box(2.8, 4.4, 44.5, 50.1), 0, 16.7),
        h.part(s.box(-14, 4.4, 44.5, 50.1), 16.7, 19.9),
        h.part(s.box(-14.3, 4.7, 44.5, 50.6), 18.5, 20.4),
        h.part(s.box(-12.4, 2.8, 44.5, 49.2), 12.2, 14.7),
        h.part(s.box(-10.2, 0.6, 49.2, 52.2), 12.8, 14.7),
        h.part(s.box(-10.2, 0.6, 51.9, 52.2), 14.7, 16),
        h.part(s.box(-10.2, 0.6, 51.9, 52.2), 18.3, 18.7),       # the open steel frame over the bay
        h.part(s.box(-10.2, -9.9, 51.9, 52.2), 16, 18.3),
        h.part(s.box(-4.95, -4.65, 51.9, 52.2), 16, 18.3),
        h.part(s.box(0.3, 0.6, 51.9, 52.2), 16, 18.3),
        h.part(s.box(-10.2, -9.9, 50.1, 51.9), 18.3, 18.7),
        h.part(s.box(0.3, 0.6, 50.1, 51.9), 18.3, 18.7),
        h.part(s.circle(-9.3, 51.3, 0.6, 16), 2.4, 12.8),
        h.part(s.circle(-0.3, 51.3, 0.6, 16), 2.4, 12.8),
        h.part(s.box(-14, 4.4, 44.5, 53), 0, 2.4),               # the porch floor, its steps and the banks beside them
        ramp(-5.6, -0.8, 2.4), ramp(-12.6, -5.6, 2.9), ramp(-0.8, 6, 2.9),
    ]
    o = body + [(4.4, 53), (6, 53), (6, 58), (-12.6, 58), (-12.6, 53), (-14, 53), (-14, -3.5), (-15.5, -3.5), (-15.5, -30.4)]
    mark = ['###########',
            '##.......##',
            '##.#####.##',
            '##.#.#.#.##',
            '###########',
            '#..#...#..#',
            '#..#...#..#',
            '#..#...#..#',
            '#..#...#..#',
            '#..#...#..#',
            '###########']
    return {'o': [s.ring(o)], 'p': p, 'v': 355, 'g': mark}
