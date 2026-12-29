"""Duff House, Banff (William Adam; architect and the date 1749 as OpenStreetMap gives them): a tall block with a tower at each corner,
a pediment in the middle and two curved stairs to the first floor.

Measured: heights and position from the Scottish Government's open lidar surface model (phase 1, 1 m grid), above the drive
(4.4 m): attic parapet 20 m, tower cornices 23 m, tower domes 24.4 m, chimneys 25 to 26.5 m. The sizes in plan are OpenStreetMap's; the lidar
puts the house about 2 m north-north-east of that outline and its position is used.
Estimated from photographs square to the front (Flickr 3915852393, 14018201515; also 8102196064, the corner): the main cornice (15.6 m), the
pediment, the height of the landing (4.2 m) and the stairs' curve, which the lidar only hints at.
`along` runs up the front to the east-south-east (bearing 113), `out` to the forecourt (south-south-west).
"""


def draw(h):
    s = h.site(113)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', down=None):
        q = part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[5] = down
        p.append(q)
    # The main block up to its cornice, the attic behind the balustrade, the roof.
    box(-7.5, 21.9, -14.3, 7.6, 0, 15.6)
    box(-7.9, 22.3, -14.7, 8.0, 15.6, 16.1)
    box(-7.2, 21.6, -14.0, 7.3, 16.1, 19.0)
    rim = part(s.box(-7.4, 21.8, -14.2, 7.5), 19.0, 20.2)
    rim[0].append(s.box(-6.7, 21.1, -13.5, 6.8))
    p.append(rim)
    box(-5.2, 19.6, -12.0, 5.3, 19.0, 22.0, 2.6, 'hipped')
    for a, o in ((-1.0, -7.2), (2.6, -9.0), (12.8, -9.0), (16.2, -7.2), (-1.0, -0.4), (2.2, 0.8), (13.2, 1.0), (16.2, -0.8)):
        box(a - 0.8, a + 0.8, o - 1.0, o + 1.0, 19.0, 24.6)
    # Four towers, each with a cornice at the main one's height and another at the top, a low dome and a chimney through it.
    for a0, a1 in ((-10.6, -3.4), (17.8, 25.0)):
        for o0, o1 in ((-16.9, -9.6), (2.7, 9.5)):
            box(a0, a1, o0, o1, 0, 15.6)
            box(a0 - 0.5, a1 + 0.5, o0 - 0.5, o1 + 0.5, 15.6, 16.2)
            box(a0 + 0.4, a1 - 0.4, o0 + 0.4, o1 - 0.4, 16.2, 22.4)
            box(a0, a1, o0, o1, 22.4, 23.0)
            am, om = (a0 + a1) / 2, (o0 + o1) / 2
            box(a0 + 0.9, a1 - 0.9, o0 + 0.9, o1 - 0.9, 23.0, 24.4, 1.4, 'dome')
            p.append(part(s.box(am - 0.9, am + 0.9, om - 0.9, om + 0.9), 23.0, 26.6))
    # The middle of the front steps forward under its pediment.
    box(1.2, 13.2, 7.6, 8.6, 0, 15.6)
    box(0.8, 13.6, 4.0, 9.0, 15.6, 18.7, 2.7, 'gabled', 113)
    # The landing on its arches: piers and the deck, and the two stairs curling down from its ends.
    for a0, a1 in ((1.2, 2.4), (4.5, 5.7), (8.7, 9.9), (12.0, 13.2)):
        box(a0, a1, 8.6, 11.0, 0, 3.2)
    box(1.2, 13.2, 8.6, 11.0, 3.2, 4.2)
    N = 6
    for k in range(N):
        d0, d1 = -90 + 170 * k / N, -90 + 170 * (k + 1) / N
        top = 4.0 - 3.6 * k / (N - 1)
        p.append(part(s.arc(13.6, 12.4, 1.6, 3.8, d0, d1, 4), 0, top))
        p.append(part(s.arc(0.8, 12.4, 1.6, 3.8, 180 - d0, 180 - d1, 4), 0, top))
    o = [(-10.6, -16.9), (-3.4, -16.9), (-3.4, -14.3), (17.8, -14.3), (17.8, -16.9), (25.0, -16.9), (25.0, -9.6), (21.9, -9.6), (21.9, 2.7), (25.0, 2.7),
         (25.0, 9.5), (17.4, 9.5), (17.4, 13.0), (14.2, 16.2), (13.2, 11.0), (1.2, 11.0), (0.2, 16.2), (-3.0, 13.0), (-3.0, 9.5), (-10.6, 9.5), (-10.6, 2.7), (-7.5, 2.7),
         (-7.5, -9.6), (-10.6, -9.6)]
    mark = ['.#.......#.',
            '###.....###',
            '#.#.#.#.#.#',
            '###########',
            '#.#..#..#.#',
            '###.###.###',
            '#.###.###.#',
            '#.#.#.#.#.#',
            '#.#######.#',
            '###.#.#.###']
    # From the forecourt, a little from the left.
    return {'o': [s.ring(o)], 'p': p, 'v': 34, 'g': mark}
