"""Palau de la Musica de Valencia, Passeig de l'Albereda 30: the concert hall on the edge of the old Turia river bed.

Jose Maria Garcia de Paredes, opened on 25 April 1987 (search summaries of the city's tourism and news pages). A low barrel roof
covers the main hall between two flat-roofed side blocks. Towards the river a white canopy on ten tall columns stands in front of a
curved glass gallery, which runs out past the building on both sides as two glass pavilions.

Sources: photographs of the river front, the north and south sides (visitvalencia.com) and the cadastre's of the avenue corner; the
cadastre's parts (parcel 7121201YJ2772A); IGN's aerial and its lidar of about 2010. Measured: outline and pavilions; barrel 21 m at
the springing and 26.3 m at the crown; side blocks 17 m; canopy 17.4 m; glass vaults 14 m. Estimated: the glass vaults' profile, the canopy's west
edge (between the cadastre's and the aerial's) and the columns' spacing, read off the river photograph. The ground is the garden and avenue level;
the river bed lies about 5 m lower and its retaining wall is not drawn. Flag, solar panels and the sunken garden are left out.

Frame: h.site(67.5) at 39.466111, -0.360278: `along` runs east-north-east from the river to the avenue, `out` south-south-east.
"""
from math import sqrt


def draw(h):
    s = h.site(67.5, 39.46611111, -.36027778)
    P, b = h.part, s.box
    top = lambda t: round(t, 2)
    p = [
        # main block: side wings under one flat roof, and the angled front to the avenue
        P(s.ring([(-33, -31), (15.4, -30.9), (16.8, -25.7), (21.1, -9.9), (16.7, 4.6), (14.8, 10.8), (-33, 10.6)]), 0, 17),
        P(s.ring([(4, -31), (15.4, -30.9), (16.8, -25.7), (4, -25.7)]), 17, 17.9),
        P(s.ring([(4, 5.6), (16.4, 5.6), (14.8, 10.8), (4, 10.7)]), 17, 17.9),
        P(b(-29, -8, -34.1, -31), 0, 12.8),
        P(b(-29, -8.8, 10.6, 13), 0, 12.8)]
    c, w = -9.8, 14.6                                                       # middle and half-width of the hall
    n = 12
    for i in range(n):                                                      # the barrel roof, its west end bowed out
        o0, o1 = c - w + 2 * w * i / n, c - w + 2 * w * (i + 1) / n
        x = abs((o0 + o1) / 2 - c) / w
        p.append(P(b(-29 - 2.8 * (1 - x * x), 11.8, o0, o1), 17, top(21 + 5.3 * (1 - x * x))))
    # curved glass gallery and pavilions: a low glazed band, then the vault in steps
    p.append(P(b(-39.5, -17.1, -52.8, 30.9), 0, 2.6))
    m, z0, z1 = 9, 2.6, 14
    for i in range(m):
        d = 11.2 * (1 - sqrt(1 - ((i + .5) / m) ** 2))
        p.append(P(b(-39.5 + d, -17.1 - d, -52.8 + d, 30.9 - d), top(z0 + (z1 - z0) * i / m), top(z0 + (z1 - z0) * (i + 1) / m)))
    # canopy on ten columns, to the river
    p.append(P(b(-44.6, -31, -34.8, 12.7), 16.4, 17.4))
    for f in (0, .087, .19, .284, .38, .62, .716, .81, .913, 1):
        o = -34.5 + 46.9 * f
        p.append(P(b(-44.4, -43.8, o - .3, o + .3), 0, 16.4))
    o = [(-44.6, -34.8), (-39.5, -34.8), (-39.5, -52.8), (-17.1, -52.8), (-17.1, -34.1), (-8, -34.1), (-8, -31), (15.4, -30.9), (16.8, -25.7),
         (21.1, -9.9), (16.7, 4.6), (14.8, 10.8), (-8.8, 10.7), (-8.8, 13), (-17.1, 13), (-17.1, 30.9), (-39.5, 30.9), (-39.5, 12.7), (-44.6, 12.7)]
    return {'o': [s.ring(o)], 'p': p, 'v': 67, 'g': [
        '....###....',
        '..#######..',
        '..#######..',
        '..#.#.#.#..',
        '.##.#.#.##.',
        '###.#.#.###',
        '###.#.#.###',
        '###########']}
