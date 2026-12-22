"""Arsenal, Nizhny Novgorod Kremlin, Kremlin building 6 (designed by A. L. Leer and P. D. Gotman, built 1840 to 1843;
restored and opened in 2015 as the National Centre for Contemporary Arts, now the Volga-Vyatka branch of the Pushkin
Museum).

A long two-storey classicist block standing against the inside of the Kremlin's east wall, between the Dmitrievskaya
and Porokhovaya towers. Sources: the OpenStreetMap multipolygon "Арсенал" (relation 2906498: two levels, hipped green
roof), whose outline is kept as it is; Wikimedia Commons photographs "The Arsenal in Nizhny Novgorod Kremlin.jpg" (the
west front from the south, with the south and middle pavilions) and "Dmitrievskaya Tower and the Arsenal.jpg" (the
pediment of the north pavilion); tourist guides give the length as 184 m (the mapped outline measures 190 m) and the
floor area as about 7000 m2. Published: the length and the two storeys. Estimated from the photographs: the wings'
eaves at 11 m under a low roof to 14 m, the two end pavilions a little higher (eaves 12.5 m) with pediments facing the
court and ridges to 16.5 m; ventilation stacks along the wings' ridges, as the photographs show. The middle projection on the west front is mapped but not clearly photographed; it is
given the wings' height.

`along` runs north-north-east (bearing 31.5) along the east wall, from a point on the east face beside the north
pavilion; `out` runs east-south-east, so the court front facing the Kremlin interior lies at negative `out`
(wings 11.8 m deep, pavilions 21 to 24 m deep). The camera opens looking east-south-east, at the west front.
"""

B = 31.5


def draw(h):
    s = h.site(B, 56.3284811, 44.0071176)
    parts = [
        h.part(s.box(-38.4, 20.4, -11.8, 0), 0, 14, 3, 'hipped'),        # north wing
        h.part(s.box(-68.1, -38.4, -11.8, 0), 0, 14, 3, 'hipped'),       # middle, behind the projection
        h.part(s.box(-127.2, -68.1, -11.8, 0), 0, 14, 3, 'hipped'),      # south wing
        h.part(s.box(-68.1, -38.4, -16.7, -11.8), 0, 13, 2, 'hipped'),   # middle projection on the court front
    ]
    for a in (-120, -107, -94, -81, -26, -13, 0, 13):                    # ventilation stacks on the ridge (photo)
        parts.append(h.part(s.box(a - 0.6, a + 0.6, -6.5, -5.3), 12, 15.2))
    for a0, a1, o0 in ((20.4, 41.7, -23.8), (-148.3, -127.2, -22.8)):      # north and south pavilions
        p = h.part(s.box(a0, a1, o0, 0), 0, 16.5, 4, 'gabled')
        p[5] = B          # slopes fall north-north-east and south-south-west: pediments face the court and the wall
        parts.append(p)
    o = [s.ring([(10.6, 0), (41.6, 0), (41.7, -23.8), (20.4, -23.8), (20.4, -11.7), (-38.4, -11.8), (-38.4, -16.7),
                 (-68.1, -16.7), (-68.1, -11.8), (-127.2, -11.8), (-127.1, -22.8), (-148.3, -22.9), (-148.3, 0)])]
    g = ['...........',
         '...........',
         '.#.......#.',
         '###.....###',
         '###########',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '...........']
    return {'o': o, 'p': parts, 'v': 121.5, 'g': g}
