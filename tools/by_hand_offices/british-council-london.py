"""1 Redman Place, Stratford, London: the British Council's end of 2 Redman Place (Rogers Stirk Harbour + Partners, 2019).

Plan: OpenStreetMap's outline and its five parts, with the levels each part has (ten in all, as the architects say).
From the architects' photographs: the red fins on four floors, the terrace floor behind round columns under a deep concrete
roof, the red louvred stair on the south-east end, the green louvred one on the railway side, the glass block and the glass box
over the roof, the stone base with rounded windows, the three machines on top.
Estimated: storey heights (5.2 m, then 4.1 m), the depth of the set-back floors, the louvres' spacing. The fins are 1.65 m apart,
counted on a photograph.
`along` is metres east of the pin, `out` metres south of it.
"""


def draw(h):
    s = h.site(90, 51.542484, -0.011231)
    part = h.part
    def flip(pts):
        return [(x, -y) for x, y in pts]
    def ring(pts):
        return s.ring(flip(pts))
    p = []
    g, f = 5.2, 4.1
    level = lambda n: round(g + f * n, 2)
    # The long low block: glass at the ground, four floors of fins, a terrace floor, the roof.
    west, bend, south, east, north = (-38.1, 19.2), (-7.9, 50.7), (24.4, 63.5), (43.7, 45.2), (-9.5, -7.0)
    low = [west, bend, south, east, north]
    mid = (3, 25)
    p.append(part(s.ring(s.inset(low, 3)), 0, g))
    for n in range(4):
        p.append(part(s.ring(low), level(n), level(n + 1)))
    p.append(part(s.ring(s.inset(low, 3)), level(4), level(5)))
    p.append(part(s.ring([(-15.3, 39.9), bend, (24.8, 64.4), (45.0, 45.2), (9.4, 10.5)]), level(5), level(5) + 1.7))
    for a, b in ((west, bend), (bend, south), (south, east), (east, north)):
        front = s.front(a, b, mid)
        stop = front.long - (8 if b == north else 0)
        count = int((stop - 0.8) / 1.65)
        for i in range(count + 1):
            x = 0.4 + (stop - 0.8) * i / count
            if a == south and 6.2 < x < 13.6:
                continue                                                        # the red stair stands here
            p.append(part(front(x - 0.09, x + 0.09, 0, 0.45), g + 0.2, level(4) + 0.3))
        p.append(part(front(0, front.long, -0.15, 0), level(4), level(4) + 1.1))   # the terrace's glass rail
        posts = max(2, round(front.long / 8.4))
        for i in range(posts):
            x, o = front.at(1.2 + (front.long - 2.4) * i / posts, -1.2)
            p.append(part(s.circle(x, o, 0.5, 12), 0, g))
            if a != west:
                p.append(part(s.circle(x, o, 0.45, 12), level(4), level(5)))
    stair = s.front(south, east, mid)
    for i in range(20):
        z = 1.42 * i
        p.append(part(stair(6.8, 13.2, 0, 3.6), round(z, 2), round(z + 1.02, 2)))
        p.append(part(stair(7, 13, 0, 3.4), round(z + 1.02, 2), round(z + 1.42, 2)))
    # The stone base towards the railway.
    base = [(-50.9, 19.8), (-56.1, 24.6), (-48.4, 32.5), (-38.8, 36.7), (-16.9, 46.2), (-7.9, 50.7), (-17, 41.5), (-22.8, 35), (-38.1, 19.2), (-42.8, 23.5), (-48.7, 17.6)]
    p.append(part(s.ring(base), 0, 4.4))
    for a, b, spots in (((-48.4, 32.5), (-38.8, 36.7), (2, 4, 6, 8)), ((-38.8, 36.7), (-16.9, 46.2), (2, 4.5, 14, 16.5, 20.5)), ((-16.9, 46.2), (-7.9, 50.7), (1.5, 3, 4.5, 6, 7.5))):
        front = s.front(a, b, mid)
        for x in spots:
            for half, z0, z1 in ((0.28, 1.0, 1.3), (0.42, 1.3, 3.1), (0.28, 3.1, 3.4)):
                p.append(part(front(x - half, x + half, 0, 0.1), z0, z1))
        if spots[0] == 2 and len(spots) == 5:
            p.append(part(front(6, 12.8, 0, 0.1), 0, 3.2))
    # The glass block, ten floors, with its two stairs.
    block = [(-37.2, 18.4), (-44, 11.5), (-51.6, 18.9), (-67.0, 3.8), (-36.9, -26.0), (-9.8, -6.9)]
    for n in range(10):
        p.append(part(s.ring(block), 0 if n == 0 else level(n - 1), level(n)))
    for a, b in (((-51.6, 18.9), (-67.0, 3.8)), ((-67.0, 3.8), (-36.9, -26.0)), ((-36.9, -26.0), (-22.2, -11.6))):
        front = s.front(a, b, (-40, 0))
        count = round(front.long / 3)
        for i in range(count + 1):
            x = min(max(front.long * i / count, 0.06), front.long - 0.06)
            p.append(part(front(x - 0.06, x + 0.06, 0, 0.15), 0, level(9)))
    p.append(part(ring([(-21.7, 11.7), (-15.8, 18.2), (-7.1, 9.2), (-13, 3.7)]), 0, 44.5))          # the concrete lift tower
    green = [(-38.1, 19.2), (-42.8, 23.5), (-48.7, 17.6), (-44, 13)]
    for i in range(30):
        p.append(part(s.ring(green), round(1.42 * i + 0.4, 2), round(1.42 * i + 0.95, 2)))
    p.append(part(s.ring(s.inset(green, 0.5)), 0, 43.2))
    # The glass box over the roof, four floors on short columns.
    box = [(-37.6, 18.7), (-22.8, 35.0), (6.5, 6.7), (-8.1, -8.3)]
    for n in range(5, 9):
        p.append(part(s.ring(box), level(n) + (0.02 if n == 5 else 0), level(n + 1)))
    for a, b in ((box[0], box[1]), (box[1], box[2]), (box[2], box[3])):
        front = s.front(a, b, (-15, 13))
        count = round(front.long / 3)
        for i in range(count + 1):
            x = min(max(front.long * i / count, 0.06), front.long - 0.06)
            p.append(part(front(x - 0.06, x + 0.06, 0, 0.15), level(5) + 0.02, level(9)))
    ridge = s.front(box[1], box[2], (-15, 13))
    for x in (6, 15, 24):
        p.append(part(ridge(x, x + 4.6, -9, -5.5), level(9), level(9) + 2.3))
    outline = [(-50.9, -19.8), (-67.0, -3.8), (-36.9, 26.0), (-21.7, 11.7), (-15.8, 18.2), (-7.1, 9.2), (43.7, -45.2), (24.4, -63.5), (-7.9, -50.7), (-38.8, -36.7), (-48.4, -32.5), (-56.1, -24.6)]
    mark = ['####.......',
            '#######....',
            '#######....',
            '#######....',
            '###########',
            '####.#.#.#.',
            '###########',
            '####.#.#.##',
            '####.#.#.##',
            '###########',
            '####.#.#.##']
    return {'o': [ring(outline)], 'p': p, 'v': 330, 'g': mark}
