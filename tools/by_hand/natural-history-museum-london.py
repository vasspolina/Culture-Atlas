"""Natural History Museum, Cromwell Road, London (Alfred Waterhouse, 1881; later wings; Darwin Centre, 2002 and 2009).

Measured: the plan is OpenStreetMap's outline of the museum and of the first Darwin Centre block; every height is read
from the Environment Agency's 1 m lidar surface model (ground 7 m above datum), to about half a metre. The laser caught
the entrance towers at 55 m and not the tip of their spires, so 58 m is an estimate, as are the sizes of the towers'
upper stages. Shapes are from photographs on Wikimedia Commons (the front, the west pavilion, two views from the air in
2011) and a satellite view: the long front between two pavilions with steep roofs, the pair of spired towers over the
door, the central hall's high roof behind them, three barrel-roofed galleries on each side, the pair of slim towers at
the back, the glass Darwin Centre along the west side, the east wing on Exhibition Road. `along` runs up Cromwell Road
to the east, `out` runs south toward the road, both from the pin.
"""


def draw(h):
    s = h.site(81.5, 51.496111, -0.176111)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))
    # The front: two long ranges under pitched roofs, either side of the entrance.
    box(-106, -37.9, -5, 10.3, 0, 27.0, 5.5, 'gabled')
    box(-5, 65, -4, 11.5, 0, 27.0, 5.5, 'gabled')
    # The end pavilions: the block, the attic set back on it, and the steep roof.
    for a0, a1, o0, o1 in ((-123.5, -106, -11, 11), (65, 82, -7, 15.4)):
        box(a0, a1, o0, o1, 0, 26.5)
        box(a0 + 2, a1 - 2, o0 + 3, o1 - 3, 26.5, 47.5, 11.5, 'hipped')
        for a in (a0 + 1.4, a1 - 1.4):      # the corner turrets
            for o in (o0 + 1.4, o1 - 1.4):
                p.append(part(s.circle(a, o, 1.4, 8), 26.5, 33.0, 3.0, 'pyramidal'))
    # The entrance: the gabled bay with the great arch, between the two towers.
    box(-31, -13, 4, 18, 0, 32.0)
    box(-29, -15, 12, 18, 32.0, 36.0, 4.0, 'gabled')
    for a in (-34, -9.5):
        box(a - 3.9, a + 3.9, 10.3, 18.2, 0, 40.0)
        p.append(part(s.circle(a, 14.2, 3.6, 8), 40.0, 47.5))
        p.append(part(s.circle(a, 14.2, 3.3, 8), 47.5, 58.0, 10.5, 'pyramidal'))
        for da in (-3.1, 3.1):
            for do in (-3.1, 3.1):
                p.append(part(s.circle(a + da, 14.2 + do, 0.8, 8), 40.0, 45.0, 2.5, 'pyramidal'))
    # The central hall: aisles to 24 m, the nave's roof above them, and the lower hall behind.
    box(-37.5, -4, -41, 4, 0, 24.0)
    box(-27, -14, -41, 4, 24.0, 28.0, 3.5, 'gabled')
    box(-36, -5, -62, -41, 0, 20.5)
    # The two slim towers at the back.
    for a in (-31, -5.5):
        box(a - 2.6, a + 2.6, -67, -60, 0, 42.0)
        box(a - 2.2, a + 2.2, -66, -61, 42.0, 50.0, 6.0, 'pyramidal')
    # The galleries: three barrel roofs on each side of the hall.
    for a0, a1, o0, o1 in ((-97, -38, -66, -20), (-4, 57, -68, -20)):
        box(a0, a1, o0, o1, 0, 11.5)
        w = (a1 - a0) / 3
        for i in range(3):
            box(a0 + w * i + 2, a0 + w * (i + 1) - 2, o0, o1 + 1, 11.5, 17.0, 5.5, 'round')
    for a in (-85, -75, -65, -55, -45):     # the short links to the front range
        box(a - 2, a + 2, -19, -5, 0, 11.0)
    box(-4, 57, -20, -14, 0, 12.0)
    # The Darwin Centre along the west side (2009) and its first block (2002).
    box(-124, -101, -80.6, -11, 0, 28.5)
    box(-107.5, -102.5, -80, -20, 28.5, 32.5)
    box(-120.6, -99.5, -108, -80.6, 0, 30.0)
    box(-173.9, -121, -110, -81.3, 0, 26.0)
    box(-173.9, -121, -101, -86, 26.0, 31.0)
    # Behind the galleries: the low ranges and the two tall blocks that run back from them.
    box(-99.5, -60, -101, -78, 0, 12.0)
    box(-99.5, -61, -97, -88, 12.0, 20.0, 3.0, 'gabled')
    box(-60, -48.5, -104, -70, 0, 32.5)
    box(-48.5, 9, -100, -77, 0, 12.5)
    box(9, 21, -102, -70, 0, 32.0)
    box(21, 33, -101.5, -70, 0, 11.5)
    # The east wing: the tall block along the museum lane, the range on Exhibition Road, the galleries by the lawn.
    box(57.5, 152, -73, -44, 0, 27.5)
    box(127, 150.3, -44, -6, 0, 23.0)
    box(62, 127, -23, -6, 0, 20.8)
    box(62, 127, -33, -23, 0, 13.0)
    p.append(part(s.circle(137.7, 1.5, 6.2, 8), 0, 25.0, 4.0, 'pyramidal'))
    outline = [(152.5, -72.0), (57.7, -75.7), (57.5, -69.8), (33.1, -71.1), (33.5, -101.6), (-51.3, -103.8), (-60.2, -103.6),
               (-99.1, -104.9), (-99.3, -107.8), (-120.6, -108.1), (-173.7, -110.0), (-174.6, -82.5), (-121.5, -80.6),
               (-124.3, -22.3), (-124.3, 11.1), (-106, 11.1), (-106, 10.1), (-37.9, 10.1), (-37.9, 18.0), (-6.0, 18.5),
               (-6.0, 11), (65.0, 12.6), (65.0, 15.5), (82, 15.5), (82.9, -6.6), (132, -5.8), (132, 5), (134.4, 7.2),
               (141.2, 7.2), (143.5, 4.5), (143.5, -5.5), (150.0, -5.1)]
    # Its mark: the twin spired towers over the arch, and the steep roofs at the two ends.
    mark = ['...#...#...',
            '...#...#...',
            '#..#...#..#',
            '#..##.##..#',
            '##.#####.##',
            '###########',
            '#.#######.#',
            '####...####',
            '#.##...##.#',
            '####...####']
    # Seen from Cromwell Road: the camera looks north-north-west at the front.
    return {'o': [s.ring(outline)], 'p': p, 'v': 350, 'g': mark}
