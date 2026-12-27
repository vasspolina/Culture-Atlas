"""Centro Cultural Sesc Glória (the former Teatro Glória), Avenida Governador Bley 101 at Praça Costa Pereira, Vitória.

Five storeys on a wedge of ground between two avenues: a ground floor under a balustrade, three storeys between
pilasters up to a heavy cornice, a last storey above it, and a dome on the rounded corner that looks at the square.
The local press (Folha Vitória) calls it the city's first five-storey building. Drawn from OpenStreetMap's outline (the
city's own survey), photographs of the corner and of both fronts (Flickr) and a satellite view (Esri World Imagery) that
shows the dome, two glazed skylights and a white plant block along the west side. No height is published: balcony 5.6 m,
main cornice 16.9 m, parapet 20.8 m and dome 25.4 m are scaled from people at the doors. The two sides against the
neighbours are not seen; the plant block's height is estimated from its top showing over the parapet.
Points are (east, north) in metres from the pin's place on 27 Dec 2026.
"""

RING = [(-25.6, 1.1), (-5.7, 8.9), (-2.5, 9.5), (0.4, 8.4), (1.8, 6.9), (18.5, -21.7), (16.7, -26.2),
        (-10.8, -32.0), (-13.2, -26.5), (-15.1, -27.4), (-23.4, -8.4), (-22.2, -7.9)]


def grown(pts, d):
    """The outline (clockwise from above) moved out by d on the street sides, the party walls on the west left alone."""
    out, n = [], len(pts)
    for i in range(n):
        lines = []
        for a, b, k in ((pts[i - 1], pts[i], (i - 1) % n), (pts[i], pts[(i + 1) % n], i)):
            x, y = b[0] - a[0], b[1] - a[1]
            r = (x * x + y * y) ** .5
            nx, ny = -y / r, x / r                   # to the left of travel: outward
            m = d if k <= 6 else 0
            lines.append((nx, ny, nx * a[0] + ny * a[1] + m))
        (a1, b1, c1), (a2, b2, c2) = lines
        t = a1 * b2 - a2 * b1
        out.append(((c1 * b2 - c2 * b1) / t, (a1 * c2 - a2 * c1) / t))
    return out


def draw(h):
    s = h.site(90, -20.320617, -40.335304)
    part = h.part

    def ring(pts):
        return s.ring([(e, -n) for e, n in pts])

    p = [part(ring(RING), 0, 5.0),
         part(ring(grown(RING, 0.9)), 5.0, 5.6),            # the balcony over the ground floor
         part(ring(grown(RING, -0.4)), 5.6, 16.2),
         part(ring(grown(RING, 0.7)), 16.2, 16.9),          # the main cornice
         part(ring(grown(RING, -0.4)), 16.9, 20.0),
         part(ring(grown(RING, 0.3)), 20.0, 20.5)]          # the top cornice

    # The parapet, as a rim round the roof.
    p.append([[ring(grown(RING, 0.0)), ring([(-24.0, 0.6), (-5.4, 7.9), (-2.6, 8.4), (0.0, 7.4), (1.0, 6.3), (17.3, -21.7),
                                             (15.9, -25.3), (-10.2, -30.8), (-12.6, -25.2), (-14.6, -26.0), (-22.0, -8.8),
                                             (-20.9, -8.2)])], 20.5, 21.1, 0, '', None, 0])
    # Piers that break the parapet along the two fronts.
    for (x0, y0), (x1, y1), marks in (((-25.6, 1.1), (-5.7, 8.9), (.04, .36, .68, .97)),
                                      ((1.8, 6.9), (18.5, -21.7), (.03, .27, .5, .73, .97))):
        for t in marks:
            e, n = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            p.append(part(s.circle(e, -n, 0.75, 8), 20.5, 22.0))
    # The dome over the corner: a low drum, the dome, its lantern.
    e, n = -3.0, 4.6
    p += [part(s.circle(e, -n, 5.0), 20.5, 21.3), part(s.circle(e, -n, 4.4), 21.3, 25.4, 3.5, 'dome'),
          part(s.circle(e, -n, 0.6, 10), 25.2, 26.4), part(s.circle(e, -n, 0.8, 10), 26.4, 27.2, 0.8, 'cone')]
    # On the roof: the plant block on the west side and the two skylights.
    p.append(part(ring([(-19.6, -4.4), (-13.6, -2.0), (-7.4, -17.3), (-13.4, -19.8)]), 20.0, 23.4))
    for cx, cy in ((-5.0, -5.3), (-1.4, -14.4)):
        p.append(part(ring([(cx - 4.2, cy + 1.7), (cx + 2.0, cy + 4.1), (cx + 4.2, cy - 1.7), (cx - 2.0, cy - 4.1)]), 20.0, 21.4))

    # Its mark: the rounded corner under its dome, the two fronts falling back.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Opens from the square, on the corner with the dome.
    return {'o': [ring(RING)], 'p': p, 'v': 200, 'g': mark}
