"""Certosa e Museo di San Martino, Naples: the charterhouse under Castel Sant'Elmo, four courts and a church in one block.

The outer line and the four courts are OpenStreetMap's (relation 6451203, with way 1313338246
on the entrance court); every range inside them is traced from the
Esri picture released on 4 September 2025, taken from almost straight above, where the mapped courts and the roofs agree
to about a metre. East of the great cloister the wall is set 3 m inside the mapped line, where that picture has it.
Photographs seen: the whole from the air from the east and south-east, the great cloister from inside (dreamstime, alamy), the entrance
court with the church front, and the roofs from Castel Sant'Elmo.
Estimated: all heights. The west side of the great cloister, 58 m long on the plan, gives the scale in a photograph taken
straight at it: arcade 7.8 m, roof edge of the other three sides 12.5 m, the raised west wall 19.5 m, the bell gable 29 m.
The church front was scaled from the 15 m width of its nave: porch 8.5 m, front 22 m, ridge 23.5 m. The lesser ranges are
judged by eye against these. Heights count from the floor of the courts: the hill falls away on the east and south, so
the tall arched footing under those sides is not drawn. The arcade's bays (14 by 16) are counted roughly, and the small
end turrets on the west wall are left out.
`along` runs east-south-east, `out` south-south-west; the great cloister is at along 16 to 68.
"""


def draw(h):
    s = h.site(104.6, 40.8431, 14.2411)
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', across=0):
        q = h.part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[6] = across
        p.append(q)

    def ring(pts, base, top, roof=0, shape='', holes=()):
        p.append([[s.ring(pts)] + [s.box(*b) for b in holes], base, top, roof, shape, None, 0])

    # The great cloister: three ranges round the garden under tiled roofs, square bays at the two east corners.
    N, S, W, E = -42.2, 15.9, 16.5, 67.7
    ring([(W, -55.5), (83, -55.5), (83, 27.8), (40, 27.8), (27.5, 28.2), (W, 28.2)], 0, 12.5, 0, '', [(W + .01, E, N, S)])
    # Their roofs, meeting at the corners.
    box(23, 81.5, -53.6, N, 12.5, 15.5, 3.0, 'hipped')
    box(E, 81.5, -53.6, 26.6, 12.5, 15.5, 3.0, 'hipped')
    box(40, 81.5, S, 26.6, 12.5, 15.5, 3.0, 'hipped')
    box(28, 40, S, 27.5, 12.5, 15.8, 3.3, 'gabled', 1)
    box(76.5, 84, -56.5, -48.5, 0, 13.6)
    box(76.5, 84, 20.8, 28.8, 0, 13.6)
    # The arcade round the garden, carrying a terrace.
    a0, a1, o0, o1 = 20.1, 64.1, -38.6, 12.3
    p.append([[s.box(W, E, N, S), s.box(a0, a1, o0, o1)], 5.6, 7.8, 0, '', None, 0])
    r = 0.25
    for i in range(15):
        a = a0 + (a1 - a0) * i / 14
        for o in (o0 - .4, o1 + .4):
            box(a - r, a + r, o - r, o + r, 0, 5.6)
    for i in range(1, 16):
        o = o0 + (o1 - o0) * i / 16
        for a in (a0 - .4, a1 + .4):
            box(a - r, a + r, o - r, o + r, 0, 5.6)
    # The raised west side, with the bell gable: two arches below, one above.
    box(6, W, N, S, 0, 19.5)
    box(5.5, 8.0, -16.0, -13.8, 19.5, 25.0)
    box(5.5, 8.0, -12.1, -10.9, 19.5, 25.0)
    box(5.5, 8.0, -9.2, -7.0, 19.5, 25.0)
    box(5.5, 8.0, -16.0, -7.0, 23.8, 25.0)
    box(5.7, 7.8, -13.8, -12.6, 25.0, 28.0)
    box(5.7, 7.8, -10.4, -9.2, 25.0, 28.0)
    box(5.7, 7.8, -13.8, -9.2, 27.2, 29.0, 1.2, 'gabled', 1)
    # The church: porch, front, nave, and the lower chapels on both sides with the cross walls over them.
    box(-31.5, -24.5, -51, -20.5, 0, 8.5)
    box(-25, -23.4, -42.5, -26.5, 0, 22.0)
    box(-23.4, 7.5, -42.0, -27.0, 0, 23.5, 4.0, 'gabled')
    box(7.5, W, -40, -28, 19.5, 21.5, 2.0, 'gabled')
    box(-24.5, 7.5, -50.5, -42.0, 0, 11.0)
    box(-24.5, 7.5, -27.0, -20.5, 0, 11.0)
    for a in (-16.0, -9.0, -2.0, 5.0):
        for x0, x1, down in ((-50.0, -42.0, 14.6), (-27.0, -21.0, 194.6)):
            p.append([[s.box(a - .5, a + .5, x0, x1)], 11.0, 17.0, 6.0, 'skillion', down, 0])
    # The arcaded range on the north side of the entrance court, and the wall that ties it to the church.
    box(-43.8, -17.5, -76.5, -61.8, 0, 10.0)
    box(-26.5, -24.5, -61.8, -51, 0, 8.5)
    # The little church on the street, and the terrace beside the cloister.
    ring([(4.5, -45), (4.5, -70), (6.5, -73), (10, -74.5), (13, -74), (15.5, -71), (16, -45)], 0, 12.0)
    box(0.5, 4.5, -62, -54.5, 0, 9.5)
    # The entrance court's south side and the small cloister (its court is 16 m square).
    ring([(-45.8, -19.5), (-20, -19.5), (-20, 15.5), (-47.9, 15.5), (-56.7, 15.2), (-47.9, -5.3), (-46.1, -8.9)], 0, 10.5, 0, '',
         [(-42.9, -26.8, -4.1, 11.9)])
    ring([(-56.7, 15.2), (-47.9, -5.3), (-46.1, -8.9), (-43.4, -8.9), (-43.4, 15.2)], 10.5, 12.5)
    # The ranges between the small cloister and the great one, round a well and a terrace.
    box(-20, -14, -20.5, -9, 0, 11.0)
    box(-20, 6, -8.5, -3.5, 0, 14.0, 1.8, 'gabled')
    box(-19, 6, -3.5, 2.5, 0, 12.5)
    box(-11, 6, 2.5, 6.5, 0, 12.0)
    box(-11, 6, 6.5, 12.5, 0, 6.0)
    box(-20, -11, 2.5, 15.5, 0, 11.5)
    # The long strip south of them.
    box(-56, -35, 15.5, 24, 0, 13.5, 2.0, 'gabled')
    box(-35, -15.5, 15.5, 22.5, 0, 13.5, 1.8, 'gabled')
    box(-35, -15.5, 22.5, 28, 0, 11.0)
    box(-15.5, 6, 19, 28.5, 0, 12.0, 1.8, 'gabled')
    box(6, W, S, 25, 0, 14.0, 2.0, 'gabled', 1)
    box(W, 28, S, 24.5, 12.5, 15.0, 2.5, 'gabled')
    # The three big halls to the south-west.
    ring([(-62, 14.2), (-56, 15.5), (-56, 24), (-44, 24), (-44, 57.3), (-62.1, 57.6)], 0, 10.0)
    box(-62, -44, 24, 57.4, 10.0, 14.0, 4.0, 'gabled')
    box(-44, -34.5, 24, 49.5, 0, 13.5, 3.5, 'gabled')
    box(-34.5, -23, 28, 50, 0, 12.0, 3.0, 'gabled')
    box(-44, -13.5, 49.5, 55.2, 0, 8.0)
    # The prior's quarters towards the garden, round a second small court, with their lantern dome.
    box(-13.5, -3, 28.5, 55.5, 0, 9.5)
    p.append(h.part(s.circle(-8.4, 32.3, 3.6, 24), 9.5, 14.0, 3.0, 'dome'))
    box(-3, 18.5, 25, 37, 0, 10.0)
    box(-3, 18.5, 48, 56.5, 0, 9.5)
    box(8.8, 18.5, 37, 48, 0, 9.5)
    box(18.5, 27.2, 28.2, 56.9, 0, 12.0, 2.0, 'gabled')
    outline = [s.ring([(-62.1, 57.6), (-42, 57.2), (-42, 55.4), (27.1, 56.9), (27.2, 28.6), (84, 28.8), (84, -56.5), (16.2, -56.2),
                       (16, -71), (13, -74.2), (10, -74.5), (6.5, -73), (4.5, -70), (4.5, -62), (0.5, -62), (0.5, -51), (-24.5, -51),
                       (-24.5, -61.8), (-17.5, -61.8), (-17.5, -76.5), (-43.8, -76.5), (-43.8, -61.8), (-26.5, -61.8), (-26.5, -51), (-31.5, -51),
                       (-31.5, -19.5), (-45.8, -19.5), (-46.1, -8.9), (-47.9, -5.3), (-56.7, 15.2), (-61.5, 14.2)]),
               s.box(W, E, N, S), s.box(-42.9, -26.8, -4.1, 11.9), s.box(-23, -13.6, 31.5, 49.5), s.box(-3, 8.8, 37, 48)]
    # Its mark: the arcade of the great cloister under its raised wall and bell gable.
    mark = ['.....#.....',
            '....###....',
            '....#.#....',
            '.#########.',
            '.#########.',
            '.#.#.#.#.#.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # From the east, over the great cloister to the bell gable and the church.
    return {'o': outline, 'p': p, 'v': 285, 'g': mark}
