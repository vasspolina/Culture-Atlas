"""Felix-Nussbaum-Haus, Lotter Strasse 2, Osnabrueck: Daniel Libeskind's first finished building (1998), with his
entrance building of 2011, joined to the old Kulturgeschichtliches Museum. The record also goes by the name of the
whole, Museumsquartier Osnabrueck, so the old museum is drawn with it; the separate Villa Schlikker and Akzisehaus of
the same quarter are left out.

Measured: the plan, OpenStreetMap relation 7636918 and way 24865562 with their parts; it fits Lower Saxony's aerial
photograph (DOP20). Heights are from Lower Saxony's laser surface model (DOM1, one-metre cells, 2023), over the
forecourt at 65.3 m: long wooden wing 10.8 m, zinc-clad pieces 11.8 m, the narrow concrete Nussbaum passage 13.6 m,
entrance building 9.8 m, glass bridge 4.6 m, old museum 19 m at the ridge and about 15.5 m at the eaves.
From photographs (Studio Libeskind's project pages: an aerial view of 1998, the forecourt, the 2011 entrance front): the
passage as a thin blade cutting between the wings, the zinc pieces lifted clear of the ground, the free-standing
concrete stair tower where the old bridge crosses, the roof edges. Estimated: the height of that tower (9 m; trees hide
it in the surface model), the 3 m under the zinc pieces, the roof light on the old museum's west wing.
`along` runs east and `out` runs south from the record's coordinates of December 2026 (52.27522, 8.03851).
"""


def draw(h):
    s = h.site(90, 52.27522, 8.03851)
    p = []

    def add(pts, base, top, roof=0, shape=''):
        p.append(h.part(s.ring(pts), base, top, roof, shape))

    # The old museum: main range, cross wing with its roof light, the shallow bay to the street.
    add([(12.3, -53.0), (24.0, -15.7), (8.6, -10.9), (-3.0, -48.2)], 0, 19, 3.5, 'hipped')
    add([(-8.8, -33.6), (12.0, -40.1), (16.0, -27.0), (-4.7, -20.6)], 0, 19, 3.5, 'gabled')
    add([(16.0, -41.3), (18.2, -42.0), (22.2, -28.9), (20.1, -28.4)], 0, 15.5)
    add([(-3.2, -33.0), (5.0, -35.6), (7.0, -29.2), (-1.2, -26.6)], 17, 19.4)
    # The long wooden wing, and the raised rims of its roof lights.
    add([(-23.7, -23.8), (-7.7, -13.3), (4.0, 7.5), (5.4, 10.2), (10.1, 17.1), (2.5, 21.4), (-1.0, 16.8), (-5.2, 9.0)], 0, 10.8)
    add([(-5.2, 9.0), (-1.0, 16.8), (-4.3, 18.5)], 0, 10.8)
    add([(-19.2, -17.5), (-17.7, -18.4), (-2.6, 3.7), (-4.2, 4.8)], 10.8, 11.4)
    # The Nussbaum passage: a blade of concrete 50 m long.
    add([(-27.8, -26.6), (-25.0, -28.7), (7.9, -7.8), (20.1, -0.2), (18.4, 2.7), (6.9, -4.0), (-7.7, -13.3), (-23.7, -23.8)], 0, 13.6)
    # The zinc-clad pieces either side of it, lifted off the ground.
    add([(6.9, -4.0), (14.4, 0.3), (11.4, 11.9), (5.4, 10.2), (3.4, 9.7), (4.0, 7.5)], 3, 11.8)
    add([(8.6, -10.9), (17.8, -13.8), (15.3, -3.3), (7.9, -7.8)], 3, 11.8)
    # The free-standing stair tower and the bridge that crosses from it to the passage and the entrance.
    add([(-35.9, -35.8), (-37.7, -32.6), (-34.3, -30.5), (-31.6, -33.0)], 0, 9)
    add([(-34.3, -30.5), (-31.6, -33.0), (-25.0, -28.7), (-27.8, -26.6)], 0, 4.6)
    add([(-32.8, -29.5), (-30.2, -28.2), (-34.2, -24.5), (-36.1, -26.4)], 0, 4.6)
    add([(-29.9, -31.9), (-14.3, -47.2), (-11.0, -46.6), (-27.7, -30.5)], 0, 4.6)
    # The entrance building of 2011.
    add([(-14.3, -47.2), (-9.4, -46.4), (-3.0, -48.2), (8.8, -51.9), (8.0, -54.3), (-6.2, -56.9), (-12.3, -58.0)], 0, 9.8)
    outline = [s.ring([(-34.3, -30.5), (-37.7, -32.6), (-35.9, -35.8), (-29.9, -31.9), (-14.3, -47.2), (-12.3, -58.0),
                       (8.0, -54.3), (8.8, -51.9), (12.3, -53.0), (16.0, -41.3), (18.2, -42.0), (22.2, -28.9),
                       (20.1, -28.4), (24.0, -15.7), (17.8, -13.8), (15.3, -3.3), (20.1, -0.2), (18.4, 2.7),
                       (14.4, 0.3), (11.4, 11.9), (5.4, 10.2), (10.1, 17.1), (2.5, 21.4), (-1.0, 16.8), (-4.3, 18.5),
                       (-5.2, 9.0), (-23.7, -23.8), (-30.2, -28.2), (-34.2, -24.5), (-36.1, -26.4)]),
               s.ring([(6.9, -4.0), (4.0, 7.5), (-7.7, -13.3)]),
               s.ring([(8.6, -10.9), (4.7, -23.6), (-4.7, -20.6), (-8.8, -33.6), (0.6, -36.6), (-3.0, -48.2),
                       (-11.0, -46.6), (-27.7, -30.5), (-25.0, -28.7), (7.9, -7.8)])]
    # Its mark: the wooden wing with its slanting window, the zinc piece lifted beside it, the concrete blade behind.
    mark = ['........###',
            '..##....###',
            '.####...###',
            '###########',
            '###.#######',
            '##..#######',
            '##.########',
            '#..########',
            '######..###',
            '#####...###',
            '#####...###']
    # Seen from the forecourt, looking north-north-west.
    return {'o': outline, 'p': p, 'v': 330, 'g': mark}
