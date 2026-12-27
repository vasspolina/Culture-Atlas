"""National Crafts Museum, Bhairon Road, New Delhi (Charles Correa, 1975 to 1990).

A low spread of flat-roofed galleries threaded on a line of open courts, with tiled lean-to roofs round the courts and
along the north-west side, like a village street. One larger hall with a pale ribbed roof stands a little higher.

The plan is read from Esri's satellite picture turned square to the building (28 degrees); its limits agree with
OpenStreetMap's outline (112 x 62 m), which has no heights. Photographs seen: two tiled verandas on posts, the Tulsi
court, the open court with the pigeon house, the garden front with its tiled pavilion. Estimated: all heights (eaves near
3 m, galleries 4.2 to 5.5 m, the hall 7.5 m), and the galleries along the south-east side, which stand under trees in the
satellite picture. The village huts and tiled sheds to the north and the long tiled shed on the north-east edge are left out.
`along` runs north-north-east (28 degrees), `out` east-south-east. The museum is entered from the road on the south.
"""


def draw(h):
    b = 28
    s = h.site(b, 28.61362, 77.24256)
    part, box = h.part, s.box
    p = []

    def lean(ring, base, top, roof, way):
        q = part(s.ring(ring), base, top, roof, 'skillion')
        q[5] = (b + way) % 360                                   # the bearing the roof falls towards
        p.append(q)

    def court(a0, a1, o0, o1, d):
        """An open court inside a tiled veranda of depth d, its roofs falling to the court."""
        i0, i1, j0, j1 = a0 + d, a1 - d, o0 + d, o1 - d
        lean([(a0, o0), (i0, j0), (i0, j1), (a0, o1)], 2.7, 4.4, 1.5, 0)
        lean([(a1, o0), (a1, o1), (i1, j1), (i1, j0)], 2.7, 4.4, 1.5, 180)
        lean([(a0, o0), (a1, o0), (i1, j0), (i0, j0)], 2.7, 4.4, 1.5, 90)
        lean([(a0, o1), (i0, j1), (i1, j1), (a1, o1)], 2.7, 4.4, 1.5, 270)
        for a, o in ((i0, j0), (i1, j0), (i0, j1), (i1, j1)):
            p.append(part(box(a - 0.15, a + 0.15, o - 0.15, o + 0.15), 0, 2.7))

    # Galleries, from the road northwards: (along from, to, out from, to, height).
    for a0, a1, o0, o1, t in ((-58, -39.3, -30, 0, 4.2),
                              (-39.3, -27.9, -30.4, -21.7, 4.6), (-27.9, -14.5, -30.4, -10.9, 4.6),
                              (-39.3, -17.6, -10.9, -3.7, 4.6), (-39.3, -34.5, -3.7, 24, 5.0),
                              (-34.5, -17.6, 13.9, 24, 4.6), (-17.6, -4.3, -10.9, 14, 4.6),
                              (-14.5, 8.7, -17.4, -10.9, 4.6), (-4.3, 8.7, -10.9, -7.4, 4.6),
                              (-4.3, 13, 4.3, 10, 4.6), (8.7, 16, -17.4, 4.3, 5.2),
                              (16, 32.5, -13.6, 7.4, 5.5), (13, 25.4, 7.4, 17.4, 4.2),
                              (32.5, 52, -13.6, 0.6, 5.0), (32.5, 35, 0.6, 13.6, 5.0),
                              (43, 52, 0.6, 13.6, 5.0), (35, 43, 10, 13.6, 5.0)):
        p.append(part(box(a0, a1, o0, o1), 0, t))
    court(-39.3, -27.9, -21.7, -10.9, 2.7)
    court(-4.3, 8.7, -7.4, 4.3, 2.7)
    for a0, a1, o0, o1 in ((-34.5, -17.6, -3.7, -3.2), (-34.5, -17.6, 13.4, 13.9), (-18.1, -17.6, -3.7, 13.9), (-34.5, -34, -3.7, 13.9)):
        p.append(part(box(a0, a1, o0, o1), 0, 5.4))              # the walls of the large clay-floored court
    # The hall and the tiled roofs along it.
    p.append(part(box(-14.5, 16.7, -33.5, -17.4), 0, 7.5))
    lean([(-5, -36), (22, -36), (22, -33.5), (-5, -33.5)], 2.7, 4.6, 1.6, 270)
    lean([(16.7, -33.5), (22, -33.5), (22, -15), (16.7, -15)], 2.7, 4.9, 2.0, 0)
    p.append(part(box(22, 30, -26, -20), 0, 4.8, 1.8, 'gabled'))
    p.append(part(box(28, 32.4, -41, -30.5), 2.4, 4.6, 1.9, 'gabled'))   # the open pavilion by the garden
    for a in (28.5, 31.6):
        for o in (-40.5, -31.3):
            p.append(part(box(a, a + 0.3, o, o + 0.3), 0, 2.4))
    # The blue-grey sheds standing on the flat roofs.
    for a0, a1, o0, o1, z in ((17, 21.5, -13, 6, 5.5), (23.5, 25.5, -13, 6, 5.5), (28, 31.5, -13, 6, 5.5), (-38.8, -35.6, -0.6, 23.5, 5.0),
                              (-26, -15.5, -29, -21, 4.6)):
        p.append(part(box(a0, a1, o0, o1), z, z + 0.7))
    mark = ['....###....',
            '..#######..',
            '###########',
            '.#..#..#.#.',
            '.#..#..#.#.',
            '...........',
            '###########',
            '#.........#',
            '#..#...#..#',
            '#..#...#..#',
            '###########']
    outline = [s.ring([(-58, -30), (-39.3, -30.4), (-14.5, -30.4), (-14.5, -33.5), (-5, -36), (22, -36), (22, -26), (30, -26),
                       (30, -20), (22, -20), (22, -13.6), (52, -13.6), (52, 13.6), (32.5, 13.6), (25.4, 17.4), (13, 17.4),
                       (13, 10), (-4.3, 14), (-17.6, 14), (-17.6, 24), (-39.3, 24), (-39.3, 0), (-58, 0)])]
    return {'o': outline, 'p': p, 'v': 60, 'g': mark}
