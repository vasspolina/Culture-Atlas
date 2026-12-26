"""Wales Millennium Centre, Cardiff Bay (Percy Thomas Architects, Jonathan Adams, 2004; second phase with Hoddinott Hall, 2009).

The plan is OpenStreetMap's four joined outlines: the theatre under the bronze shell, the slate and timber block toward
the bay, the 2009 block with Hoddinott Hall to the north, the Urdd's wing to the south-east. No height is published where
I could find one, and no open height survey was found, so all heights are estimates: read from how far each roof leans in
a satellite view, scaled on the Water Tower beside it (21 m), and checked against storeys and people in photographs on
Wikimedia Commons (the inscribed front, the rear, the north end, the side to the bay, the view across the water). They
should be right to 2 or 3 m: shell 32 m, bay-side block 17.5 m, slate terraces about 12.5 m, Hoddinott Hall 16 m,
Urdd wing 14.5 m. The shell's curve between its edges is estimated from the same photographs. `x` is metres east, `y`
metres north of the pin.
"""


def draw(h):
    s = h.site(90, 51.465038888, -3.163533333)
    part = h.part

    def ring(pts):
        return s.ring([(x, -y) for x, y in pts])

    def box(x0, x1, y0, y1, base, top):
        p.append(part(ring([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]), base, top))
    p = []
    mid, half = -18.0, 26.5         # the shell's long axis and half its width

    def front(y, back=0.0):         # the curved west front
        return -30.3 + back + ((y - mid) / half) ** 2 * 5.0

    def crown(x):                   # height along the ridge: low at the front, highest past the middle
        return 32 - 11 * ((22 - x) / 52) ** 2 if x < 22 else 32 - 2 * ((x - 22) / 38) ** 2

    def width(x, z):                # half the shell's width at height z
        drop = 2.5 + 12.5 * min(1, (x + 30.3) / 45)
        return half * min(1, max(0, (crown(x) - z) / drop)) ** (1 / 3)
    ys = [mid - half + 2 * half * i / 12 for i in range(13)]
    # The glass foyer under the overhang, then the inscribed front leaning out over it, and the theatre behind.
    p.append(part(ring([(front(y, 8.5), y) for y in ys] + [(-10, ys[-1]), (-10, ys[0])]), 0, 7.0))
    box(-12, 60, mid - half, mid + half, 0, 17.0)
    for i in range(5):
        p.append(part(ring([(front(y, 6.0 - 1.4 * i), y) for y in ys] + [(-10, ys[-1]), (-10, ys[0])]), 7.0 + 2 * i, 9.0 + 2 * i))
    # The shell above, in level steps.
    z = 17.0
    while z < 31.6:
        top = min(z + 1.0, 32.0)
        side = []
        for i in range(46):
            x = -30.3 + i * 2.0
            x = min(x, 60.0)
            w = min(width(x, z + 0.5), half * (max(0, (x + 30.3)) / 5.0) ** 0.5)
            if crown(x) > z + 0.5 and w > 0.5:
                side.append((x, w))
        if len(side) > 2:
            p.append(part(ring([(x, mid - w) for x, w in side] + [(x, mid + w) for x, w in reversed(side)]), round(z, 1), round(top, 1)))
        z += 1.0
    # Toward the bay: the timber-faced block, the plant roof between it and the shell, the slate terraces beside it.
    box(13.6, 58.2, -94.5, -59.0, 0, 17.5)
    box(13.6, 58.0, -59.0, -44.5, 0, 14.0)
    box(-13.1, 13.6, -64.0, -44.8, 0, 13.5)
    box(-9.1, 13.6, -77.8, -64.0, 0, 12.5)
    box(-4.9, 13.6, -93.5, -77.8, 0, 11.5)
    # The slate walls that close to a point at the south, stepping up to the glass entrance between them.
    p.append(part(ring([(13.6, -94.5), (13.8, -97.7), (33.5, -118.4), (33.8, -94.5)]), 0, 10.0))
    p.append(part(ring([(22.0, -106.2), (33.5, -118.4), (33.8, -106.2)]), 10.0, 11.5))
    p.append(part(ring([(39.0, -94.5), (39.4, -118.5), (58.5, -97.1), (58.5, -94.5)]), 0, 10.0))
    p.append(part(ring([(39.2, -106.2), (39.4, -118.5), (50.2, -106.2)]), 10.0, 11.5))
    box(33.8, 39.0, -115.4, -94.5, 0, 8.0)
    # The Urdd's red wing, a long block set at an angle.
    p.append(part(ring([(58.6, -90.7), (58.0, -74.5), (94.4, -29.2), (118.3, -29.1), (60.6, -94.6)]), 0, 14.5))
    # The north side: the slate office block in steps, a low link, and Hoddinott Hall with its curved red wall.
    p.append(part(ring([(-14.8, 25.3), (-14.4, 8.5), (13.6, 8.9), (13.3, 30.0), (-10.8, 30.1), (-10.6, 25.3)]), 0, 13.5))
    p.append(part(ring([(-10.8, 30.1), (13.3, 30.0), (13.3, 38.2)]), 0, 12.5))
    p.append(part(ring([(13.3, 14.0), (23.0, 14.0), (23.0, 40.2), (13.3, 37.2)]), 0, 8.0))
    hall = [(23.0, 40.2), (28.6, 41.7), (34.6, 43.6), (39.5, 45.1), (44.2, 46.0), (48.5, 46.1), (53.3, 45.6), (58.4, 44.5), (64.2, 42.3),
            (68.5, 39.5), (73.4, 35.3), (77.8, 28.3), (65.6, 14.5), (23.0, 14.0)]
    p.append(part(ring(hall), 0, 15.5))
    p.append(part(ring([(25, 20), (30, 16.5), (56, 16.5), (61, 21), (61, 34), (55, 40), (36, 40), (25, 34)]), 15.5, 17.0))
    outline = [(-13.1, -45), (-24.5, -44.5), (-27.2, -38.3), (-29.3, -31.5), (-30.3, -19.6), (-29.8, -12.2), (-29.0, -5.8), (-27.4, 0.9),
               (-25.5, 5.3), (-21.4, 6.9), (-14.4, 8.5), (-14.8, 25.3), (-10.8, 30.1), (13.3, 38.2)] + hall[:-1] + [
               (59, 14.3), (60.0, 5), (60.6, -38.4), (58.0, -44.1), (58.0, -74.5), (94.4, -29.2), (118.3, -29.1), (60.6, -94.6),
               (58.5, -97.1), (39.4, -118.5), (33.5, -118.4), (13.8, -97.7), (12.7, -94.5), (-4.5, -93.5), (-4.9, -77.8), (-9.1, -77.8),
               (-9.1, -64), (-13.1, -64)]
    # Its mark: the round shell with its lines of writing, over the glass, slate walls to the right.
    mark = ['...#####...',
            '.########..',
            '##########.',
            '#.#.#.####.',
            '###########',
            '#.#.#.###.#',
            '.##########',
            '..######.##',
            '..#.#.#####',
            '..#.#.###.#']
    # Seen from the square in front: the camera looks east-north-east at the inscribed front.
    return {'o': [ring(outline)], 'p': p, 'v': 70, 'g': mark}
