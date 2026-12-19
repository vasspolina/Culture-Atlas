"""Imperial War Museum London, Lambeth Road: the old Bethlem Royal Hospital (James Lewis, 1815; Sydney Smirke's
wings, 1835-40, and his copper dome over the chapel, 1844-46). The hospital's long side wings were pulled down in the
1930s; the courtyard behind the front was covered in 1986-89 (Arup Associates) and again rebuilt in 2014 (Foster).

The footprint is OpenStreetMap's (way 8614496, "Imperial War Museum London"), which matches the Esri aerial: a front
range across the north end about 60 m long, with a central projection, the six-column portico on it, the dome behind
the pediment, and behind them a block about 115 m deep. The record's pin (51.49694, -0.10981) lies about 150 m to the
north-west, in the park; the building is drawn where it stands. Sources: that aerial (the hipped slate roofs of the front
range and the stubs of Smirke's wings, the long barrel vault down the middle of the covered courtyard, the dark-roofed
block at the south-east), photographs on Wikimedia Commons ("Front elevation of Imperial War Museum - geograph 3244568",
"Imperial War Museum London Front.JPG" from the north, the side view from Geraldine Mary Harmsworth Park, geograph
1225749, and the rear of the vault, geograph 1225734), and the Wikipedia article (three storeys over a basement; the
front parallel to Lambeth Road). No heights are published: all are estimates, scaled from the front photographs against
three storeys of about 4.5 m: the parapet at 17 m, the pediment to 20 m, the attic to 22.5 m, the drum to 30 m, the
dome to 40.5 m and the lantern to about 44 m; the vault's arch (a semicircle 13 m across, from the rear photograph) to
about 25 m; the five-storey block at the south-east about 20 m.

`along` runs east along the front, `out` runs south, away from it: in this file (x, y) are metres east and north of the
footprint's middle, (51.495842, -0.108628), so along = x and out = -y. The front wall stands at y = 42 to 48, the
portico's steps at y = 53.
"""


def draw(h):
    s = h.site(90, 51.495842, -0.108628)
    part = h.part

    def B(x0, x1, y0, y1):
        return s.box(x0, x1, -y1, -y0)

    def C(x, y, r, n=32):
        return s.circle(x, -y, r, n)

    p = []
    # The front range: three storeys over a basement, a balustrade on top; the middle stands forward of the two ends.
    p.append(part(B(-27.3, 32.5, 34.0, 42.0), 0, 17.0))
    p.append(part(B(-18.0, 23.2, 34.0, 48.0), 0, 17.0))
    # Low hipped slate roofs behind the balustrade, as the aerial shows them over the two ends.
    p.append(part(B(-27.0, -18.5, 34.5, 41.5), 17.0, 18.6, 1.6, 'hipped'))
    p.append(part(B(23.5, 32.2, 34.5, 41.5), 17.0, 18.6, 1.6, 'hipped'))
    # The stubs of Smirke's wings, running back from the two ends of the front.
    p.append(part(B(-26.4, -19.0, 22.0, 34.0), 0, 16.5))
    p.append(part(B(22.5, 29.8, 22.0, 34.0), 0, 16.5))
    # The portico: a podium of steps, six Ionic columns, the entablature and the pediment (its ridge runs out from the front).
    p.append(part(B(-7.8, 13.1, 48.0, 53.2), 0, 1.6))
    for i in range(6):
        p.append(part(C(-6.3 + i * 3.62, 51.6, 0.75, 12), 1.6, 14.6))
    p.append(part(B(-7.8, 13.1, 48.0, 53.0), 14.6, 16.4))
    q = part(B(-7.8, 13.1, 47.0, 53.0), 16.4, 19.8, 3.4, 'gabled')
    q[6] = 1
    p.append(q)
    # The square attic behind the pediment, then the drum, its cornice, the dome with its oculi zone, and the lantern.
    dx, dy = 2.6, 39.5
    p.append(part(B(dx - 7.5, dx + 7.5, dy - 7.5, dy + 7.5), 17.0, 22.5))
    p.append(part(C(dx, dy, 6.6), 22.5, 29.4))
    p.append(part(C(dx, dy, 7.1), 29.4, 30.2))
    p.append(part(C(dx, dy, 6.3), 30.2, 32.6))
    p.append(part(C(dx, dy, 6.3), 32.6, 40.5, 7.9, 'dome'))
    p.append(part(C(dx, dy, 1.4, 16), 40.5, 43.0))
    p.append(part(C(dx, dy, 1.6, 16), 43.0, 44.2, 1.2, 'dome'))
    # The covered courtyard: flat roofs either side of the long barrel vault, which ends to the south in a glazed half-round.
    p.append(part(B(-26.4, -5.3, -42.0, 34.0), 0, 16.5))
    p.append(part(B(7.9, 29.0, -13.0, 34.0), 0, 16.5))
    p.append(part(B(-5.3, 7.9, -42.0, 34.0), 0, 16.5))
    p.append(part(B(-5.3, 7.9, -41.5, 34.0), 16.5, 23.1, 6.6, 'round'))
    # The block at the south-east: five storeys of brick with bands (the 1960s extension), its dark roof on the aerial.
    p.append(part(B(7.9, 28.5, -57.0, -13.0), 0, 20.0))
    p.append(part(B(15.0, 28.0, -62.3, -57.0), 0, 12.0))
    # The low buildings along the south end.
    p.append(part(B(-26.5, 7.9, -51.0, -42.0), 0, 12.0))
    p.append(part(B(6.5, 15.0, -54.6, -42.0), 0, 12.0))

    # The ground the building covers, as OpenStreetMap outlines it, in metres east and north of the footprint's middle.
    ring = [(-24.9, 29.5), (-24.9, 27.9), (-25.4, 27.9), (-26.0, -7.2), (-26.1, -17.2), (-25.9, -17.2), (-26.0, -23.3),
            (-26.2, -23.3), (-26.3, -30.8), (-26.6, -49.3), (-26.6, -51.6), (-19.0, -51.7), (-18.9, -47.5), (-13.0, -47.6),
            (-13.0, -51.3), (-5.1, -51.4), (-5.1, -50.9), (6.5, -51.1), (6.5, -54.6), (13.8, -54.7), (13.8, -59.2),
            (15.1, -59.3), (15.0, -62.3), (28.0, -62.5), (28.7, -21.2), (28.2, -21.2), (28.2, -18.7), (29.2, -18.7),
            (30.0, 27.0), (29.6, 27.0), (29.6, 28.9), (30.9, 29.3), (31.6, 29.9), (32.2, 30.9), (32.4, 31.9), (32.5, 41.5),
            (23.2, 41.5), (23.3, 47.8), (13.1, 47.9), (13.1, 53.1), (2.7, 53.2), (-7.8, 53.3), (-7.9, 48.1), (-17.9, 48.2),
            (-18.0, 42.2), (-27.3, 42.3), (-27.3, 32.5), (-27.2, 31.5), (-26.6, 30.6), (-25.8, 29.9)]
    o = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in ring]

    # Its mark: the dome on its drum and attic over the pediment and the six columns.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '...#####...',
            '...#.#.#...',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # The portico faces north, onto the park and Lambeth Road: the camera looks south at it.
    return {'o': [o + [o[0]]], 'p': p, 'v': 180, 'g': mark}
