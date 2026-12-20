"""Huis Jan de Jong, Rijksweg 56, Schaijk (Jan de Jong; house and office 1962 to 1968, entrance court about 1976,
extensions into the 1980s; the last dwelling, drawn by De Jong in 1982, built 2024 to 2025 for Hendrick de Keyser).

Sources: the PDOK aerial photograph (current), the Jan de Jong Stichting's 1980s aerial photograph from the south, its
photograph of the office wing from the forecourt and its site plan; OpenStreetMap's BAG footprints for the house, the
lichtdrukhuis, the atelier and the new dwelling. Published: the house is an L of about 25 by 16.5 m, two storeys, the
office to the west and the living wing along the north (Jan de Jong Stichting). Estimated from the photographs: eaves at
6.5 m and ridges at 10 m on both wings (hipped tiled roofs), the lean-to along the garden front, the one-storey flat-roofed
lichtdrukhuis, new dwelling, gallery and gatehouse at 3 to 3.6 m, and the atelier's two flat-roofed storeys at 6.8 m.
`along` runs east, `out` runs south, both in metres from the address point of no. 56 (inside the house); the Rijksweg
runs east-west some 32 m to the north.
"""


def draw(h):
    s = h.site(90, 51.7367376, 5.6593108)
    part = h.part

    def r(pts):                      # (east, north) pairs to a ring
        return s.ring([(e, -n) for e, n in pts])

    def b(e0, e1, n0, n1):
        return s.box(e0, e1, -n1, -n0)

    p = []
    # The house: the long living wing along the north and the office wing to the west, both hipped, two storeys.
    p.append(part(b(-3.5, 29.3, -9.3, 1.1), 0, 10.0, 3.5, 'hipped'))
    p.append(part(b(-3.6, 7.1, -14.9, 1.1), 0, 10.0, 3.5, 'hipped'))
    # The lean-to along the garden front, south of the living wing; the low entrance annex at the north-west corner.
    p.append(part(b(7.1, 29.3, -12.5, -9.3), 0, 3.6))
    p.append(part(b(-3.5, 3.0, 1.1, 3.6), 0, 3.0))
    # The low wing that closes the walled court on the east.
    p.append(part(b(29.3, 31.5, -16.5, -2.2), 0, 3.0))
    # South of the office wing: the lichtdrukhuis and, to its west, the dwelling finished in 2025 to De Jong's 1982 design.
    p.append(part(b(-0.5, 8.4, -23.8, -17.3), 0, 3.2))
    p.append(part(r([(-14.1, -26.3), (-13.7, -16.5), (-11.7, -16.6), (-11.9, -22.3), (-1.4, -22.7), (-1.6, -26.8)]), 0, 3.6))
    # The open gallery for wood along the forecourt's west side, and the gatehouse on the road.
    p.append(part(b(-19.8, -15.8, -21.0, -3.0), 0, 2.8))
    p.append(part(b(-11.0, -3.6, 16.0, 21.0), 0, 3.6))
    # The atelier, south-east: two flat-roofed storeys with one-storey wings to the west and east.
    p.append(part(b(27.9, 38.6, -33.6, -21.1), 0, 6.8))
    p.append(part(b(25.4, 27.9, -33.2, -25.2), 0, 3.0))
    p.append(part(b(35.4, 45.6, -21.1, -17.4), 0, 3.0))

    house = r([(-3.6, -14.1), (-3.5, 3.6), (3.0, 3.5), (3.0, 1.2), (29.1, 1.0), (29.1, -2.2), (29.4, -2.2), (29.3, -7.4),
               (31.6, -7.4), (31.5, -16.5), (29.3, -16.4), (29.3, -9.3), (7.2, -9.2), (7.1, -14.9)])
    atelier = r([(25.3, -33.2), (25.7, -25.2), (27.8, -25.3), (27.9, -22.7), (35.3, -23.1), (35.6, -17.3), (45.6, -17.9),
                 (45.6, -21.1), (38.9, -21.1), (38.2, -33.9)])
    o = [house, atelier, b(-0.5, 8.4, -23.8, -17.3), p[6][0][0], b(-19.8, -15.8, -21.0, -3.0), b(-11.0, -3.6, 16.0, 21.0)]
    # Its mark: the office wing as seen from the forecourt, hipped roof over two storeys, the low annex at its left.
    mark = ['...#####...',
            '.#########.',
            '###########',
            '..#.#.#.#.#',
            '..#########',
            '#.#########',
            '###########',
            '###.###.#.#',
            '###.###.#.#',
            '###########']
    # Seen from the south-south-west, as in the 1980s aerial photograph: the garden front and the office wing.
    return {'o': o, 'p': p, 'v': 25, 'g': mark}
