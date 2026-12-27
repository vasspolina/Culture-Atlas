"""Derby Museum and Art Gallery: the red brick library and museum on the Wardwick given by Michael Thomas Bass (Richard
Knill Freeman, 1876-79) with its clock tower and spire, the Art Gallery behind it on The Strand (1882-83), and the
extension of 1964 on the corner of Museum Square. They are one joined building and are drawn whole.

Sources: English Wikipedia (Knill Freeman, Bass, the dates); OpenStreetMap's outline; the Environment Agency's
1 m lidar surface model; Esri's aerial view; Wikimedia Commons photographs of the Wardwick front from the west, the door
under the tower, the 1964 fronts and The Strand front.
Measured: the plan (OpenStreetMap) and the roofs (lidar): library ridges about 13.5 m, the west block 10.3 m with its top-lit
gallery to 14.3 m, the 1964 galleries 12.2 to 13.5 m and their entrance block 11.7 m. The lidar has no return on the tower,
only its place. Estimated: the tower's heights, scaled from two photographs (the clock at about 20 m, the spire to
33.5 m, the finial 36 m; perhaps 2 m either way), the bays' roofs and the chimneys.
`along` runs up the Wardwick front from the tower end to Museum Square (bearing 300); `out` runs back from that front.
"""


def draw(h):
    s = h.site(300, 52.92292, -1.48003)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    def ring(pts, base, top, roof=0, shape=''):
        p.append(part(s.ring(pts), base, top, roof, shape))
    # the library of 1879: a range on the street and three roofs running back from it
    box(-51.0, -24.8, -30.6, -23.6, 0, 13.7, 2.5, 'hipped')
    box(-49.2, -43.4, -23.6, -5.0, 0, 13.6, 2.7, 'gabled')
    box(-43.4, -33.6, -23.6, -5.0, 0, 13.0, 2.0, 'gabled')
    box(-33.6, -25.8, -23.6, -5.0, 0, 13.1, 2.2, 'gabled')
    box(-40.2, -36.2, -22.5, -13.5, 12.0, 13.9)                                                   # the lantern on the middle roof
    ring([(-51.4, -30.0), (-49.7, -31.4), (-46.0, -31.5), (-45.1, -30.6), (-45.1, -25.4), (-51.4, -25.4)], 0, 14.7, 3.2, 'pyramidal')
    ring([(-31.5, -30.4), (-29.6, -31.6), (-26.4, -31.8), (-24.9, -30.6), (-24.9, -25.0), (-31.5, -25.0)], 0, 14.8, 3.3, 'pyramidal')
    # the tower over the door
    t, o = -38.6, -28.6
    box(-41.4, -35.6, -33.1, -28.0, 0, 6.6)                                                       # the porch and the stair bay
    p.append(part(s.circle(-36.0, -31.6, 1.4, 8), 6.6, 13.6, 1.6, 'cone'))
    box(t - 2.8, t + 2.8, o - 2.8, o + 2.8, 0, 21.2)
    box(t - 3.1, t + 3.1, o - 3.1, o + 3.1, 17.4, 18.0)
    box(t - 3.1, t + 3.1, o - 3.1, o + 3.1, 21.2, 21.8)
    box(t - 2.2, t + 2.2, o - 2.2, o + 2.2, 21.8, 24.2)                                           # the open bell stage
    box(t - 2.4, t + 2.4, o - 1.5, o + 1.5, 24.2, 26.4, 2.2, 'gabled')
    box(t - 1.5, t + 1.5, o - 2.4, o + 2.4, 24.2, 26.4, 2.2, 'gabled')
    box(t - 1.2, t + 1.2, o - 1.2, o + 1.2, 25.6, 27.6)
    p.append(part(s.circle(t, o, 1.5, 8), 27.6, 33.6, 6.0, 'cone'))
    box(t - 0.15, t + 0.15, o - 0.15, o + 0.15, 33.0, 36.0)
    # the west block on the corner, its battlements and the long top-lit gallery
    box(-24.8, -8.0, -31.0, -13.2, 0, 10.6)
    box(-24.8, -8.0, -31.0, -30.4, 10.6, 11.3)
    box(-8.6, -8.0, -30.4, -13.2, 10.6, 11.3)
    ring([(-14.6, -31.0), (-13.5, -32.0), (-10.4, -32.0), (-9.4, -31.0)], 0, 11.3)
    box(-26.0, -8.0, -24.0, -13.0, 10.6, 11.9)
    box(-25.8, -8.8, -21.8, -14.6, 11.9, 14.3, 2.3, 'gabled')
    box(-8.8, -8.0, -21.0, -15.4, 11.9, 14.0)
    for a, b in ((-24.8, -26.6), (-33.6, -24.6), (-42.8, -24.6)):                                 # chimneys
        box(a - 0.7, a + 0.7, b - 0.6, b + 0.6, 12.0, 17.0)
    # the links round the small court
    box(-25.8, -19.0, -13.0, -8.0, 0, 7.2)
    ring([(-14.5, -13.2), (-8.4, -13.2), (-10.6, -3.0), (-14.5, -6.6)], 0, 11.8)
    # the Art Gallery on The Strand
    gallery = [(-25.7, -8.8), (-19.0, -7.8), (-10.6, -3.4), (-5.5, 6.8), (-25.7, -0.4)]
    ring(gallery, 0, 11.6)
    ring([(-24.8, -7.2), (-18.6, -6.2), (-11.6, -2.4), (-7.6, 4.7), (-24.6, -1.2)], 11.6, 13.4)
    # the extension of 1964: two galleries under long roof lights and the entrance block
    ring([(-8.4, -12.9), (12.0, -4.2), (9.5, 12.1), (-5.5, 6.8), (-10.8, -3.4)], 0, 12.3)
    ring([(-7.2, -11.2), (10.8, -3.8), (8.8, 2.2), (-9.4, -4.2)], 12.3, 13.5)
    ring([(-2.8, 0.2), (11.2, 4.5), (9.0, 11.2), (-5.0, 6.4)], 12.3, 13.4)
    ring([(12.0, -4.2), (22.8, 0.5), (17.8, 13.5), (10.0, 10.5)], 0, 11.7)
    ring([(12.4, -0.2), (15.8, 1.1), (14.6, 4.4), (11.4, 3.0)], 11.7, 14.3)
    out = [(-8.4, -12.9), (22.8, 0.5), (17.8, 13.5), (10.1, 10.4), (9.5, 12.1), (-25.7, -0.4), (-25.8, -4.9),
           (-49.2, -5.0), (-49.2, -23.6), (-51.4, -23.7), (-51.4, -30.6), (-49.7, -31.4), (-46.0, -31.5), (-45.1, -30.7),
           (-41.4, -30.6), (-41.4, -33.1), (-35.6, -33.1), (-35.6, -30.9), (-31.3, -30.6), (-29.6, -31.6), (-26.4, -31.8),
           (-24.7, -30.9), (-14.6, -31.0), (-13.5, -32.0), (-10.4, -32.0), (-9.4, -31.0), (-8.0, -31.1), (-8.0, -14.5)]
    court = [(-13.2, -13.1), (-14.5, -6.5), (-18.8, -7.8), (-19.1, -13.1)]
    mark = ['.......#...',
            '.......#...',
            '......###..',
            '......###..',
            '......#.#..',
            '......###..',
            '####.#####.',
            '###########',
            '#.#.#.###.#',
            '###########',
            '#.#.#.#.#.#']
    return {'o': [s.ring(out), s.ring(court)], 'p': p, 'v': 65, 'g': mark}
