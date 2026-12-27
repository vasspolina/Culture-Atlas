"""Natural History Museum at Tring: Walter Rothschild's zoological museum, built in 1889 and opened in 1892 (Wikipedia).

The galleries with their shaped gables stand along Akeman Street, the keeper's cottages at the corner of Park Street, and a
long L of half-timbered gables round the lawn behind.
Sources: the Environment Agency's 1 m lidar surface model for the plan and the heights, taken above 139 m above sea level (the
lawn lies about 1 m higher, Akeman Street 1.7 m lower); photographs on Flickr from Akeman Street on both sides, from Park Street and from the
lawn; Esri's aerial picture. OpenStreetMap's outline has the right shape but lies up to 3 m east of the lidar, so every
wall was set by the lidar, good to about half a metre.
Measured: the ridges of the galleries (15 m), the L (16.8 and 15.5 m), the cottages (12.3 and 9.5 m); the eaves; the gables every 6 m along
the east wing. Read off the photographs: the shaped gables, the timbered gables, the porches, the cottages' gables and
chimneys. Estimated: the top of the spirelet (20.7 m; the lidar has 19.6 m), the chimney tops, the sizes of the bays.
`along` runs from Akeman Street eastwards (bearing 77); `out` runs from the car park towards Park Street.
"""


def draw(h):
    s = h.site(77, 51.7908, -0.661368)
    b, part = s.box, h.part
    ALONG, OUT = 167, 77          # the roof falls square to its ridge: ridge along, ridge out

    def roof(a0, a1, o0, o1, eave, top, ridge, shape='gabled'):
        return [[b(a0, a1, o0, o1)], eave, top, round(top - eave, 1), shape, ridge, 0]

    p = [
        # The galleries on Akeman Street, the flat-roofed room beside them and the low one on the street.
        part(b(-0.2, 11.8, -18.0, 7.6), 0, 8.9),
        roof(-0.2, 11.8, -17.6, 7.2, 8.9, 15.0, OUT),
        part(b(11.8, 16.8, -13.0, 3.6), 0, 8.9),
        part(b(13.0, 14.6, -11.0, 2.4), 8.9, 9.9),
        part(b(11.8, 14.4, 3.6, 6.8), 0, 8.7),
        part(b(-6.6, -0.2, -18.6, -11.2), 0, 5.1),
        # The north range of the L, with its porch and spirelet.
        part(b(12.2, 43.0, -18.0, -5.8), 0, 11.4),
        roof(12.2, 43.0, -18.0, -5.8, 11.4, 16.8, ALONG, 'hipped'),
        part(b(27.6, 39.0, -21.6, -18.0), 0, 11.0),
        part(b(23.4, 28.4, -5.8, -3.4), 0, 6.6),
        part(b(27.0, 28.4, -12.9, -11.5), 15.8, 18.0),
        part(b(26.6, 28.8, -13.3, -11.1), 18.0, 20.7, 2.7, 'pyramidal'),
        # The east wing, with its porch and the bay to Park Street.
        part(b(32.6, 43.0, -5.8, 26.4), 0, 11.4),
        roof(32.6, 43.0, -10.0, 26.6, 11.4, 15.5, OUT),
        part(b(29.8, 32.6, 19.0, 22.8), 0, 6.3),
        part(b(35.4, 40.4, 26.4, 27.8), 0, 9.6, 1.4, 'skillion'),
    ]
    p[-1][5] = 167
    # The shaped gables at both ends of the galleries.
    for o0, o1 in ((-18.2, -17.6), (7.2, 7.8)):
        for half, z0, z1 in ((6.1, 8.9, 10.2), (4.6, 10.2, 12.0), (3.3, 12.0, 13.6), (2.1, 13.6, 15.2), (1.1, 15.2, 16.0)):
            p.append(part(b(5.8 - half, 5.8 + half, o0, o1), z0, z1))
    for o in (-12.0, -5.5, 1.5):
        p.append(part(s.circle(5.8, o, 0.45, 10), 14.6, 16.0))
    # The timbered gables: three over the lawn and two to the north on one range, five through the other.
    for a in (20.1, 25.1, 30.1):
        p.append(roof(a - 2.5, a + 2.5, -12.0, -5.6, 11.4, 14.9, OUT))
    for a in (19.6, 24.6):
        p.append(roof(a - 2.5, a + 2.5, -18.2, -13.0, 11.4, 14.6, OUT))
    for a in (30.4, 36.2):
        p.append(roof(a - 2.8, a + 2.8, -21.6, -13.0, 11.0, 14.3, OUT))
    for o in (-2.0, 4.0, 10.0, 16.0, 22.0):
        p.append(roof(32.4, 43.2, o - 3.0, o + 3.0, 11.4, 14.8, ALONG))
    # The cottages: the tall gable to Park Street with its bay, the cross roof, and the lower pair of gables.
    p += [
        part(b(-0.2, 10.0, 7.6, 9.6), 0, 8.0),
        part(b(-5.4, 3.6, 9.0, 19.6), 0, 7.6),
        roof(-5.4, 3.6, 9.0, 19.8, 7.6, 12.3, OUT),
        roof(-6.2, -0.9, 13.4, 19.4, 7.6, 11.6, ALONG),
        part(b(-6.2, -5.4, 13.4, 19.4), 0, 7.6),
        part(b(-3.0, 1.2, 19.6, 21.0), 0, 8.4, 1.6, 'gabled'),
        part(b(3.6, 5.6, 9.6, 17.6), 0, 7.2),
        roof(-0.9, 5.6, 9.6, 17.6, 7.2, 11.4, ALONG),
        part(b(5.6, 13.8, 9.4, 18.2), 0, 5.6),
        roof(5.6, 13.8, 9.4, 18.2, 5.6, 9.5, ALONG),
        roof(5.8, 9.6, 13.8, 18.4, 5.6, 8.6, OUT),
        roof(9.6, 13.6, 13.8, 18.4, 5.6, 8.8, OUT),
        part(b(13.8, 16.0, 11.0, 16.6), 0, 4.2, 1.8, 'skillion'),
        part(b(4.6, 5.8, 12.8, 14.4), 7.2, 13.8),
        part(b(13.6, 14.7, 12.8, 14.6), 0, 12.0),
        part(b(-6.9, -5.9, 15.6, 17.2), 0, 13.8),
    ]
    p[-4][5] = 77
    outline = s.ring([(-6.6, -18.6), (-0.2, -18.2), (12.2, -18.2), (27.6, -18.0), (27.6, -21.6), (39.0, -21.6), (39.0, -18.0), (43.0, -18.0), (43.0, 26.4), (40.4, 27.8), (35.4, 27.8),
                      (32.6, 26.4), (32.6, 22.8), (29.8, 22.8), (29.8, 19.0), (32.6, 19.0), (32.6, -5.8), (28.4, -5.8), (28.4, -3.4), (23.4, -3.4), (23.4, -5.8), (16.8, -5.8),
                      (16.8, 3.6), (14.4, 3.6), (14.4, 7.6), (13.8, 9.4), (16.0, 11.0), (16.0, 16.6), (13.8, 18.2), (3.6, 18.2), (3.6, 19.6), (1.2, 21.0), (-3.0, 21.0),
                      (-5.4, 19.6), (-6.9, 17.2), (-6.2, 13.4), (-5.4, 9.0), (-0.2, 7.6), (-0.2, -11.2), (-6.6, -11.2)])
    # Timbered gables in a row under the ridge with its spirelet, over the brick wall and porch.
    mark = ['.....#.....',
            '.....#.....',
            '###########',
            '.#...#...#.',
            '###.###.###',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': [outline], 'p': p, 'v': 347, 'g': mark}
