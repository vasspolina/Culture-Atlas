"""Tokyo Fuji Art Museum, Yano-machi, Hachioji (opened 1983; new wing, with the entrance, by AXS Satow, 2008).

Two long stone-clad bars with a glazed slot between them, their curved ends carried out over a glass ground floor: that
is the entrance front, at the lower end of the site. Behind them the older building bends up the hill. The plan is
OpenStreetMap's outline (way 161334750) put right from Esri World Imagery, which leans: roofs read off it are moved back
about 6 m in both directions for the new wing and 3 m for the old one. Five photographs of the entrance front, on the
museum's own site and four others; the old building is known here from above only. Estimated: the new wing's 17.5 m and
its soffit at 5.5 m, from the width of the bars in the photographs; the roofs of the old building. The state's lidar
puts the ground at the old building's west side 8 m above the entrance; every height here is from the entrance, so the
west end stands taller in this drawing than it looks from the car park beside it.

`along` runs towards the entrance front (bearing 28), `out` runs to the east-south-east; both from the record's pin.
"""


def draw(h):
    s = h.site(28, 35.686455, 139.329493)
    p = []

    def add(pts, z0, z1, da=0, do=0):
        p.append(h.part(s.ring([(a + da, o + do) for a, o in pts]), z0, z1))

    # The old building, west to east: the big hall with its raised middle, the link, the workshops and the turned square.
    old = (-3, -3.5)
    add([(-57, -36), (-21, -41), (-20.5, -29), (-1.5, -11), (21, -12.7), (22, -3.6), (-23, -1.4), (-27, -4), (-57, 0)], 0, 16.5, *old)
    add([(-49, -36.5), (-40, -37.4), (-39.5, -29), (-33.5, -29.5), (-31, -3.4), (-47.5, -1.6)], 16.5, 18, *old)
    add([(-24, -1.4), (22, -3.6), (22.5, 12), (20, 15), (-5, 17), (-5, 20.5), (-23, 22.5)], 0, 14.5, *old)
    add([(-5, -2), (21, -3.4), (21.5, 6), (-4.4, 8)], 14.5, 16.5, *old)
    add([(-14, 3), (-6, 2.4), (-5.4, 11), (-13, 11.8)], 14.5, 17, *old)
    add([(20, -12.7), (27.5, -29), (54, -9), (45, 3), (33, 16.5), (22, 11)], 0, 16.5, *old)
    add([(31, -19.5), (43.5, -11), (37.5, -3.5), (25, -12)], 16.5, 18.6, *old)
    add([(24, -5), (36, 4), (32.5, 9), (23, 4)], 16.5, 17.8, *old)
    # The slanting wall and canopy along the road side.
    add([(29, -27.5), (31.7, -31.3), (50, -18), (47.5, -14.5)], 0, 9)
    add([(43, -25.4), (58.7, -22.2), (59.4, -17.5), (48, -17)], 0, 4)

    # The new wing: two bars and the slot, in a frame of its own turned 5 degrees.
    lon, lat = s.at(93.4, -7.6)
    w = h.site(22.8, lat, lon)      # the middle of the front, between the bars

    def bar(o0, o1, back, z0, z1, bulge=0):
        """A bar from its back end to the front, the front bent out by bulge."""
        m = o1 - o0
        front = [(-1 + bulge * 4 * t * (1 - t), o0 + m * t) for t in (0, .2, .4, .6, .8, 1)]
        p.append(h.part(w.ring([(back, o0)] + front + [(back, o1)]), z0, z1))

    for o0, o1, back in ((-13.4, -2.7, -46), (2.9, 13.6, -54)):
        bar(o0, o1, back, 5.5, 17.5, 1.3)
        p.append(h.part(w.box(back, -9, o0 + .6, o1 - .6), 0, 5.5))
        for o in (o0 + 2, o1 - 2):
            p.append(h.part(w.circle(-3.6, o, .9, 12), 0, 5.5))
        # The lower strip of roof behind the raised front edge.
        p.append(h.part(w.box(back + 3, back + 10, o0 + 1.5, o1 - 1.5), 17.5, 19))
    p.append(h.part(w.box(-46, -4, -2.7, 2.9), 5, 15.6))
    p.append(h.part(w.box(-40, -11, -1.8, 2), 15.6, 16.4))
    p.append(h.part(w.box(-46, -7, -2.7, 2.9), 0, 5))
    outline = [s.ring([(-60, -39.5), (-24, -44.5), (-23.5, -32.5), (-4.5, -14.5), (17, -16.2), (24.5, -32.5), (29.1, -27.5), (31.7, -31.3),
                       (43, -23), (43, -25.4), (58.7, -22.2), (59.4, -17.5)]) [:-1] +
               w.ring([(-1, -13.4), (-1, 13.6), (-54, 13.6)])[:-1] +
               s.ring([(30, 13), (17, 11.5), (-8, 13.5), (-8, 17), (-26, 19), (-26, -5), (-30, -7.5), (-60, -3.5), (-60, -39.5)])[:-1]]
    # The entrance front: two stone blocks held up over glass, the glazed slot between them.
    mark = ['......####.',
            '####..####.',
            '####..#####',
            '####.######',
            '####..#####',
            '####.######',
            '####..#####',
            '...........',
            '.#..#..#.#.',
            '.#..#..#.#.',
            '###########']
    return {'o': outline, 'p': p, 'v': 190, 'g': mark}
