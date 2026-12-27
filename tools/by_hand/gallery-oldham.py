"""Gallery Oldham (Pringle Richards Sharratt with Arup, 1999-2002; newsteelconstruction.com, Wikipedia): one long bar on the
slope below Greaves Street, terracotta below and a metal vault above, with walkways slung down both sides inside steel hoops.

Only the gallery is drawn. The Oldham Library joined to its south side (2006) and the old library across the footbridge
are other buildings, and OpenStreetMap maps gallery and new library as one outline.
Measured: plan, vault, hoops and bridge from the Environment Agency's 1 m lidar surface model, above the ground beside
the middle of the bar (192 m); the ground is about 2 m higher at the Greaves Street end and 3.5 m lower at the other.
Estimated from photographs (Flickr 1491297898, 2898352147, 53397300328, 48545128802): where terracotta ends and the hoops begin,
the banner bay, and the number of hoops, which is reduced here.
`along` runs down the bar to the east-north-east (bearing 73), away from Greaves Street; `out` runs south, to the library.
"""


def draw(h):
    s = h.site(73)
    part = h.part
    c = 13.7                                # the bar's middle line
    p = []

    def bar(a0, a1, half, base, top, roof=0, shape=''):
        q = part(s.box(a0, a1, c - half, c + half), base, top, roof, shape)
        if shape:
            q[5] = 163                      # the vault falls to the two long sides
        p.append(q)
    bar(-51.2, 31.6, 5.5, 0, 9.3)                               # terracotta storeys
    bar(-51.2, 31.6, 5.5, 9.3, 17.0, 1.9, 'round')              # the metal box and its vault
    # The walkways on both sides, following the hoops: out from the foot of the box, up and back to the vault.
    prof = [(9.3, 10.0, 6.5), (10.0, 10.9, 7.3), (10.9, 13.0, 7.7), (13.0, 14.0, 7.2), (14.0, 14.8, 6.4)]
    for z0, z1, half in prof:
        bar(-49.6, 30.6, half, z0, z1)
    # Every third hoop or so, standing just proud of the glass.
    for k in range(9):
        a = -49.8 + k * 10.0
        for z0, z1, half in ((9.3, 10.4, 7.2), (10.4, 13.6, 8.1), (13.6, 15.0, 7.0)):
            bar(a, a + 0.4, half, z0, z1)
    p.append(part(s.box(-51.7, -51.2, 11.2, 16.2), 0, 12.9))    # the banner and window in the end wall
    p.append(part(s.box(-31.0, -27.5, 12.0, 15.2), 16.6, 18.2)) # plant on the ridge
    p.append(part(s.box(3.0, 6.0, -5.5, 6.4), 9.6, 12.9))       # the glazed footbridge to the old library
    out = [(-51.7, 6.0), (31.6, 6.0), (31.6, 21.4), (-51.7, 21.4)]
    mark = ['...#####...',
            '..#######..',
            '.#########.',
            '##.#####.##',
            '#..#...#..#',
            '#..#...#..#',
            '##.#...#.##',
            '.###...###.',
            '..##...##..',
            '..##...##..',
            '..#######..']
    # From Greaves Street: the banner end, with the hooped north side running away.
    return {'o': [s.ring(out)], 'p': p, 'v': 108, 'g': mark}
