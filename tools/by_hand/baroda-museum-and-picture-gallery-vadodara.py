"""Baroda Museum and Picture Gallery, Sayaji Baug, Vadodara (museum opened 1894, picture gallery 1921).

The museum is a long red-brick and timber hall under steep tiled roofs with rows of dormers. A square tower with a tent
roof stands at each corner, two larger pairs stand where a cross hall meets the long one, and each end gable carries two
slim brick turrets. The stone picture gallery lies behind it to the north, joined by a middle block and a covered bridge.

The plan is read from two dated Esri satellite pictures that lean different ways, which also gives rough heights by
parallax: about 18 m for the large towers, 15 to 17 m for the gallery and the middle block. OpenStreetMap maps only the
yard as one shape. Photographs seen: the east end and south side from the gate (two), an end front, a side front, the
skyline at dusk. Estimated from them: end towers 16.4 m, ridge 18 m, turrets 21.5 m, domed lanterns 23 m. The place of the
gallery's own tower (23.5 m), seen from the gate, is uncertain by some metres. Only the lower row of dormers is drawn.
`along` runs east (75 degrees), `out` south, towards the garden.
"""


def draw(h):
    s = h.site(75, 22.31195, 73.18865)
    part, box = h.part, s.box
    p = []
    C, O = 2.5, 18.5                                     # the middle of the museum

    def slope(ring, base, top, roof, bearing):
        q = part(ring, base, top, roof, 'skillion')
        q[5] = bearing % 360
        p.append(q)

    # The long hall: walls, the lower roof on all sides, the upper storey and its ridge.
    p.append(part(box(C - 34.5, C + 34.5, O - 9.4, O + 9.4), 0, 8.4))
    slope(box(C - 30, C + 30, O + 4.6, O + 9.8), 8.4, 13.4, 5.0, 165)
    slope(box(C - 30, C + 30, O - 9.8, O - 4.6), 8.4, 13.4, 5.0, 345)
    slope(box(C + 29.5, C + 34.9, O - 6.5, O + 6.5), 8.4, 13.4, 5.0, 75)
    slope(box(C - 34.9, C - 29.5, O - 6.5, O + 6.5), 8.4, 13.4, 5.0, 255)
    p.append(part(box(C - 29.5, C + 29.5, O - 4.6, O + 4.6), 8.4, 18.0, 3.6, 'gabled'))
    # Dormers: six to each half of the long sides, three at each end.
    for sgn in (-1, 1):
        for i in range(6):
            a = C + sgn * (14.6 + i * 2.65)
            for o0, o1 in ((O + 6.2, O + 9.3), (O - 9.3, O - 6.2)):
                p.append(part(box(a - 0.75, a + 0.75, o0, o1), 8.4, 11.9, 0.9, 'hipped'))
        for o in (O - 3.6, O, O + 3.6):
            a = C + sgn * 32.6
            p.append(part(box(a - 1.8, a + 1.8, o - 0.9, o + 0.9), 8.4, 11.9, 0.9, 'hipped'))
        # The end towers.
        for o in (O - 8.6, O + 8.6):
            a = C + sgn * 32.2
            p.append(part(box(a - 2.8, a + 2.8, o - 2.8, o + 2.8), 0, 13.7))
            p.append(part(box(a - 3.3, a + 3.3, o - 3.3, o + 3.3), 13.7, 16.4, 2.6, 'pyramidal'))
        # The end gable between two turrets.
        a = C + sgn * 29.2
        p.append(part(box(a - 0.5, a + 0.5, O - 2.0, O + 2.0), 8.4, 18.8, 1.8, 'round'))
        for o in (O - 2.5, O + 2.5):
            p.append(part(box(a - 0.6, a + 0.6, o - 0.6, o + 0.6), 8.4, 20.0))
            p.append(part(s.circle(a, o, 0.6, 10), 20.0, 21.6, 0.7, 'dome'))
    # The cross hall and its four large towers.
    p.append(part(box(C - 4.2, C + 4.2, O - 13.5, O + 11.0), 0, 18.4, 4.0, 'gabled'))
    for o in (O - 10.2, O + 10.2):
        for a in (C - 8.4, C + 8.4):
            p.append(part(box(a - 4.2, a + 4.2, o - 4.2, o + 4.2), 0, 16.0))
            p.append(part(box(a - 4.7, a + 4.7, o - 4.7, o + 4.7), 16.0, 20.4, 4.2, 'pyramidal'))
    for a in (C - 5.6, C + 5.6):                         # the domed lanterns beside the cross hall's south gable
        p.append(part(box(a - 0.9, a + 0.9, O + 7.0, O + 8.8), 12, 19.4))
        p.append(part(s.circle(a, O + 7.9, 1.15, 12), 19.4, 23.0, 1.5, 'dome'))
    p.append(part(box(C - 2.8, C + 2.8, O + 11.0, O + 18.5), 0, 5.0))     # the garden porch
    # The link, the middle block and the low rooms beside it.
    p.append(part(box(C - 4.2, C + 4.2, -13.5, O - 13.5), 0, 9.0))
    p.append(part(box(-24.5, -11, -12.5, -4), 0, 4.5))
    p.append(part(box(C - 18.8, C + 18.8, -27.5, -12), 0, 16.8, 4.6, 'gabled'))
    p.append(part(box(C + 18.8, C + 27, -28, -12), 0, 8.0))
    p.append(part(box(23.0, 26.2, -26, -22.8), 0, 21.0))                  # the gallery's tower
    p.append(part(s.circle(24.6, -24.4, 1.6, 12), 21.0, 23.5, 1.6, 'dome'))
    # The picture gallery: flat roofs round a raised tiled one, and the bridge.
    p.append(part(box(C - 3.4, C + 3.4, -38.5, -27.5), 0, 14.0))
    p.append(part(box(5 - 23, 5 + 23, -58.8, -38.5), 0, 13.2))
    p.append(part(box(5 - 21.5, 5 + 21.5, -54.5, -43.3), 13.2, 16.6, 2.2, 'gabled'))
    mark = ['..#.#...#..',
            '..#.#..###.',
            '#.###..###.',
            '##########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    outline = [s.ring([(C - 35.5, O - 11.9), (C - 13.1, O - 9.4), (C - 13.1, O - 14.9), (C - 4.2, O - 14.9), (C - 4.2, -4), (-24.5, -4),
                       (-24.5, -12.5), (C - 18.8, -12.5), (C - 18.8, -27.5), (C - 3.4, -27.5), (C - 3.4, -38.5), (-18, -38.5), (-18, -58.8),
                       (28, -58.8), (28, -38.5), (C + 3.4, -38.5), (C + 3.4, -28), (C + 27, -28), (C + 27, -12), (C + 4.2, -12),
                       (C + 4.2, O - 14.9), (C + 13.1, O - 14.9), (C + 13.1, O - 9.4), (C + 35.5, O - 11.9), (C + 35.5, O + 11.9),
                       (C + 13.1, O + 9.4), (C + 13.1, O + 14.9), (C + 2.8, O + 14.9), (C + 2.8, O + 18.5), (C - 2.8, O + 18.5),
                       (C - 2.8, O + 14.9), (C - 13.1, O + 14.9), (C - 13.1, O + 9.4), (C - 35.5, O + 11.9)])]
    return {'o': outline, 'p': p, 'v': 310, 'g': mark}
