"""Fundacio Miro Mallorca, Palma: the Moneo Building (Rafael Moneo, opened 1992), Joan Miro's studio by Josep Lluis Sert
(1954-56) and Son Boter, the old farmhouse he bought in 1959 as a second studio.

Sources: miromallorca.com (architects, dates, photographs of all three); arquitecturaviva.com for Moneo's roof plan and
cross-section; Flickr photographs of the studio's front and east end; OpenStreetMap's outlines; Esri's aerial view.
Measured: the Moneo Building's plan (roof plan scaled by the 67 m length of its roof in the aerial view) and heights (the
section at the same scale: 11.6 m above the garden, falling to 10.7 m; the star-shaped gallery and its water roof 6.3 m,
skylights 7.9 m). Estimated: the studio's heights, from its doors in photographs (first floor 2.7 m, vaults 6.4 m, gull
wings 8.1 m) and the widths of its bays; Son Boter's (eaves 8.8 m) in the same way; its low wings on the west side.
The hill is left out: the studio really stands a storey or more above the garden, Son Boter higher still. The shutters of
the gallery and the pools' depth are left out too.
Frame `m`: `along` runs east (bearing 85.6) from the north-west corner of Moneo's long block, `out` south into the garden.
Frame `t`: `along` runs east-south-east (bearing 108.6) on the studio's front from its west end, `out` south; the studio
lies at out < 0. Frame `b`: the same for Son Boter (bearing 75).
"""


def draw(h):
    lat, lon = 39.555, 2.60916667
    k = 85834.0

    def frame(b, e, n):
        return h.site(b, lat + n / 111320, lon + e / k)

    p = []
    m = frame(85.6, 14.6, -1.7)
    t = frame(108.6, -22.4, 24.9)
    b = frame(75, -39.6, 99.9)

    def add(s, a0, a1, o0, o1, lo, hi, roof=0, shape='', d=None):
        q = h.part(s.box(a0, a1, o0, o1), lo, hi, roof, shape)
        q[5] = d
        p.append(q)

    # Moneo's long block, its roof falling to the north
    L, W, up = 67.2, 10.0, 355.6
    add(m, 0, L, 0, W, 0, 5.9)
    add(m, 11, L, 0, W, 5.9, 11.6, 0.9, 'skillion', up)
    add(m, 0, 11, 0, W, 9.4, 11.6, 0.9, 'skillion', up)                       # the roof over the entrance porch
    add(m, 0, 0.9, 0, W, 5.9, 9.4)
    add(m, 0.9, 3.0, 0, 0.9, 5.9, 9.4)
    add(m, 9.6, 11, W - 0.8, W, 5.9, 9.4)
    for z in (8.2, 9.0, 9.8, 10.6):
        add(m, 12, L - 1, W, W + 0.35, z, z + 0.25)                           # the concrete sun-breakers
    add(m, L, L + 7.5, W - 0.6, W, 0, 5.9)                                    # the garden wall carried on
    # the star-shaped gallery under its sheet of water
    px = [(245, 783), (243, 812), (145, 825), (140, 855), (123, 866), (158, 1032), (265, 1082), (238, 1010), (275, 975), (304, 988), (302, 920), (336, 908), (370, 943), (385, 905), (463, 860), (340, 832), (315, 800), (313, 783)]
    star = [((x - 130) * 0.112, (y - 693) * 0.112) for x, y in px]
    p.append(h.part(m.ring(star), 0, 6.3))
    for x, y in ((207, 892), (234, 883), (327, 864)):
        a, o = (x - 130) * 0.112, (y - 693) * 0.112
        add(m, a - 0.85, a + 0.85, o - 0.85, o + 0.85, 6.3, 7.9)              # its skylights
    pool = [((x - 130) * 0.112, (y - 693) * 0.112) for x, y in [(313, 783), (555, 783), (497, 900), (498, 920), (408, 940), (417, 992), (304, 988), (302, 920), (336, 908), (370, 943), (385, 905), (463, 860), (340, 832), (315, 800)]]
    p.append(h.part(m.ring(pool), 0, 0.6))                                    # the pools at the foot of the star
    # Sert's studio: flat west bay, gull wings, low vault, gull wings, east bay
    D = 9.6
    x = (0, 3.0, 7.8, 12.8, 17.6, 21.6)
    add(t, 0, 21.6, -D, -1.0, 0, 2.7)
    for a in x:
        add(t, max(a - 0.2, 0), min(a + 0.2, 21.6), -1.0, 0, 0, 2.7)          # the piers of the recessed ground floor
    add(t, 0, x[1], -D, 0, 2.7, 6.0)
    add(t, 0, x[1], -D - 0.6, 0.6, 6.0, 6.3)
    add(t, 0, 0.25, -D - 0.6, 0.6, 6.3, 7.3)
    add(t, x[1] - 0.25, x[1], -D - 0.6, 0.6, 6.3, 7.3)
    for a0, a1 in ((x[1], x[2]), (x[3], x[4])):
        add(t, a0, a1, -D, 0, 2.7, 6.0)
        c = a0 + (a1 - a0) * 0.58
        for o0, o1, dz in ((-2.9, 0.7, 0), (-6.6, -2.9, -1.0), (-D - 0.7, -6.6, 0)):   # high at both ends, low between
            add(t, a0, c, o0, o1, 5.8, 8.1 + dz, 1.9 + dz, 'round')
            add(t, c, a1, o0, o1, 5.8, 7.4 + dz, 1.4 + dz, 'round')
    add(t, x[2], x[3], -D, 0, 2.7, 5.4)
    add(t, x[2], x[3], -D - 0.7, 0.7, 5.3, 6.4, 1.0, 'round')
    add(t, x[4], x[5], -D - 4.4, 0, 2.7, 5.4)
    add(t, x[4], x[5], -D - 4.4, -D, 0, 2.7)
    add(t, x[4], x[5], -D - 5.0, 0.7, 5.3, 6.4, 1.0, 'round')
    # Son Boter
    add(b, 0, 15.8, 0, 12.2, 0, 8.8)
    add(b, -0.4, 16.2, -0.4, 12.6, 8.7, 10.8, 2.1, 'hipped')
    add(b, -5.2, 0, 3.6, 12.0, 0, 4.2)
    add(b, -7.4, -5.2, 3.6, 12.0, 0, 3.2)
    mark = ['...........',
            '.##.....##.',
            '#####.#####',
            '#..#####..#',
            '###########',
            '#..#.#.#..#',
            '#..#####..#',
            '###########',
            '#.##...##.#',
            '#.##...##.#']
    out = [m.box(0, L, 0, W), m.ring(star), t.ring([(0, 0), (21.6, 0), (21.6, -14), (17.6, -14), (17.6, -D), (0, -D)]),
           b.ring([(-7.4, 3.6), (0, 3.6), (0, 0), (15.8, 0), (15.8, 12.2), (-7.4, 12)])]
    return {'o': out, 'p': p, 'v': 350, 'g': mark}
