"""National Museum of Colombo, Sir Marcus Fernando Mawatha (James George Smither; the front block opened in 1877).

The plan is read off Esri World Imagery to about a metre; OpenStreetMap's outline (relation 20242910) agrees but runs a
metre or two wide and joins the ranges, which from above are separate blocks tied by short links round two courts.
Heights are scaled from a square-on photograph of the front (Wikimedia Commons, SL_Colombo_asv2020-01_img10) against its
52 m width: porch 8.4 m, end arcades 11.6, the parapet between the pavilions 12.6, the pavilions 13.9, the middle gable
15. The front wings show the same storeys and pavilions in photographs of their sides. Estimated: the height of the rear
wings and of the two halls across the courts, seen only from above, and the pitch of the low roofs.

`along` runs with the front (bearing 100), `out` runs south from it to the lawn; both from the record's pin.
"""


def draw(h):
    s = h.site(100, 6.91, 79.860833)
    b, part = s.box, h.part
    p = []

    def add(a0, a1, o0, o1, z0, z1, roof=0, shape=''):
        p.append(part(b(a0, a1, o0, o1), z0, z1, roof, shape))

    # The front block, its two open galleries between the pavilions upstairs and the arcades on its ends.
    add(-17.5, 28.5, -9.5, 0.6, 0, 12.6)
    for a0, a1 in ((-9, 0.4), (10.6, 20)):
        add(a0, a1, .6, 2.6, 0, 7)
        add(a0, a1, .6, 2.6, 11, 12.6)
        for k in (1, 2):
            a = a0 + (a1 - a0) * k / 3
            add(a - .35, a + .35, 1.9, 2.6, 7, 11)
    for a0, a1, c in ((-20.6, -17.5, -20.6), (28.5, 31.8, 31.1)):
        add(a0, a1, -9.5, 5, 0, 1.2)
        add(a0, a1, -9.5, 5, 5.2, 7)
        add(a0, a1, -9.5, 5, 10.4, 11.6)
        for k in range(5):
            o = -9.5 + k * 3.45
            add(c, c + .7, o, o + .7, 1.2, 10.4)
    # End pavilions and the middle, each with its gable to the lawn.
    for a0, a1, m0, m1 in ((-17.5, -9, -16.6, -11.4), (20, 28.5, 22.4, 27.6)):
        add(a0, a1, -10.4, 5.2, 0, 13.6)
        p.append(part(b(m0, m1, 3.2, 6), 0, 14.4, 1.1, 'gabled'))
        p[-1][5] = 10
    add(0.4, 10.6, -17.5, 5.2, 0, 13.2)
    p.append(part(b(.4, 10.6, -17.5, 5.5), 13.2, 15, 1.8, 'gabled'))
    p[-1][5] = 10
    p.append(part(b(-9, 20, -7, .6), 12.6, 14, 1.4, 'gabled'))
    p[-1][5] = 100
    # The porch, a storey high with a balustrade round its terrace.
    add(1, 11.6, 5.2, 10.6, 0, 1.2)
    add(1, 11.6, 5.2, 10.6, 6, 8.4)
    for a in (1, 4.3, 7.5, 10.8):
        add(a, a + .8, 9.8, 10.6, 1.2, 6)
    # The front wings: a pavilion at each end, a lower range with galleries on both sides between them.
    for a0, a1, r0, r1 in ((-33.2, -16.6, -30, -21), (28.6, 45.2, 31.5, 40.8)):
        add(a0, a1, -47, -11, 0, 12.2)
        for o0, o1 in ((-45.6, -37), (-21.8, -13)):
            add(a0 - .4, a1 + .2, o0, o1, 12.2, 13.6)
            p.append(part(b(a0 + .6, a1 - .8, o0 + .8, o1 - .8), 13.6, 15, 1.4, 'hipped'))
        p.append(part(b(r0, r1, -36.6, -22.2), 12.2, 14.2, 1.6, 'hipped'))
    # The rear wings, and their verandahs on the outer side.
    for a0, a1, v0, v1 in ((-28.8, -16.6, -32.6, -28.8), (29.4, 41, 41, 45.4)):
        p.append(part(b(a0, a1, -96, -55.2), 0, 13.8, 2, 'hipped'))
        add(v0, v1, -95.5, -55.2, 0, 11)
    # The two halls across the courts.
    for o0, o1 in ((-59.5, -42), (-97.5, -81.5)):
        p.append(part(b(-11.5, 24.4, o0, o1), 0, 13, 1.8, 'gabled'))
        p[-1][5] = 10
    # The links that tie the blocks together.
    for a0, a1, o0, o1 in ((-16.6, -11.5, -50, -47), (24.4, 30, -50, -46), (-16.6, -11.5, -95, -91.5), (24.4, 29.4, -95, -91),
                           (-26, -22, -55.2, -47), (35, 38.6, -55.2, -47), (-19.5, -16.6, -11, -9.5), (28.5, 31.8, -11, -9.5)):
        add(a0, a1, o0, o1, 0, 10)
    outline = [s.ring([(1, 5.2), (1, 10.6), (11.6, 10.6), (11.6, 5.2), (31.8, 5.2), (31.8, -11), (45.4, -11), (45.4, -96), (29.4, -96),
                       (24.4, -97.5), (-11.5, -97.5), (-16.6, -96), (-32.6, -96), (-32.6, -47), (-33.6, -47), (-33.6, -11),
                       (-20.6, -11), (-20.6, 5.2)])]
    # The front: pavilions at both ends, the gable in the middle over its porch, arches upstairs.
    mark = ['.....#.....',
            '##..###..##',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '###########',
            '###.#.#.###',
            '###########']
    return {'o': outline, 'p': p, 'v': 10, 'g': mark}
