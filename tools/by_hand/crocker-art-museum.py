"""Crocker Art Museum, 216 O Street, Sacramento: the E. B. Crocker Art Gallery (Seth Babson, 1871-74), the Crocker
mansion beside it (1853, rebuilt behind its front in 1989), the Herold Wing behind them (1969) and the Teel Family
Pavilion (Gwathmey Siegel, 2010).

Sources: the Historic American Buildings Survey drawings of the gallery (CAL-1885, sheet 5: the north (O Street)
elevation, 63 ft wide; sheet 6: the transverse section, grade to cornice 46 ft 2 in by its figured storeys, the ridge
about 61 ft by its scale, roof pitch 5 in 12); photographs on Wikimedia Commons ("Crocker Art Museum old and new",
"Crocker Art Museum - old building", "Crocker Art Museum modern addition" (the Herold Wing from the south, 2007),
"Crocker Museum Sacramento, CA, New Building"); Gwathmey Siegel's own photographs of the pavilion from O Street and from
the west (the freeway), and its note that the pavilion has three floors with 18 ft galleries lit by north-facing
sawtooth clerestories on the top floor; Esri aerial imagery. Footprints are OpenStreetMap's (way 120722554, gallery,
connector and mansion; way 181658954, the Herold Wing; way 181658956, the pavilion), which sit on the aerial roofs.
Published: the gallery's width, cornice and ridge (from the HABS drawings). Estimated from photographs: the mansion
(eaves 13.5 m, roof to 17 m), the connector (12 m), the Herold Wing (13 m block, 5 m annex) and every pavilion height
(walls 13.5 to 14.5 m, the curved north block 17 m, the entrance drum 14.5 m, six sawtooth teeth to 19.5 m, read off the
west elevation photograph at about 5 m a tooth).
`along` runs east along O Street (bearing 108.4, the city grid); `out` runs south, away from O Street, into the block.
The pin, on the gallery, is the origin.
"""
import math


def draw(h):
    s = h.site(108.4)
    part = h.part
    p = []

    # The gallery: a long hipped block, narrow end to O Street, with a pedimented front and an arcaded entrance porch.
    p.append(part(s.box(-9.4, 11.0, -16.9, 19.5), 0, 18.5, 4.4, 'hipped'))
    p.append(part(s.box(-5.0, 7.0, -16.9, -3.0), 0, 17.0, 2.4, 'gabled'))
    p.append(part(s.box(-5.4, 7.2, -19.8, -16.9), 0, 9.0))
    p.append(part(s.box(-1.4, 2.8, 19.5, 23.2), 0, 5.0))

    # The connector between gallery and mansion, with its porch to the north and a hipped stair bay to the south.
    p.append(part(s.ring([(11.0, -9.9), (17.6, -9.9), (17.5, -13.6), (21.6, -13.5), (21.6, -9.7), (28.0, -9.7),
                          (28.0, -3.3), (11.0, -3.6)]), 0, 12.0))
    p.append(part(s.ring([(14.5, -3.6), (24.6, -3.3), (24.5, 3.1), (21.6, 6.1), (17.2, 5.9), (14.4, 3.1)]), 0, 12.0, 3.0, 'pyramidal'))

    # The mansion: a square hipped block on the O Street side, a two-storey loggia on its north face.
    p.append(part(s.ring([(28.1, -14.3), (51.2, -13.2), (51.1, 4.6), (27.9, 3.7)]), 0, 17.0, 3.5, 'hipped'))
    p.append(part(s.box(32.5, 45.4, -16.0, -13.6), 0, 9.0))

    # The Herold Wing behind them: a concrete block and a one-storey annex to the south.
    p.append(part(s.ring([(-32.7, 29.1), (-24.4, 29.6), (-24.2, 26.5), (-4.8, 27.2), (-4.8, 23.5), (14.0, 23.2),
                          (14.0, 47.0), (-35.8, 47.0), (-36.7, 37.4), (-32.6, 37.2)]), 0, 13.0))
    p.append(part(s.ring([(-35.8, 47.0), (14.0, 47.0), (13.9, 57.6), (-8.4, 57.9), (-8.8, 69.9), (-34.4, 69.8)]), 0, 5.0))

    # The Teel Family Pavilion, west of the gallery.
    def west(o):          # its west wall, which slants with the old street line
        return -72.5 + (o + 7.9) * 0.186 if o > -7.9 else -72.3

    def east(o):          # the main block's east wall, behind the low entrance wing
        return -35.5 + (o + 13.0) * 0.118

    # The curved north block on O Street, the tallest part.
    p.append(part(s.ring([(-72.3, -17.0), (-71.8, -20.7), (-70.6, -23.7), (-68.3, -25.7), (-65.4, -27.3), (-60.2, -28.5),
                          (-54.5, -29.9), (-48.9, -30.1), (-42.0, -28.7), (-34.3, -29.1), (-33.8, -17.0)]), 0, 17.0))
    # The main block under the sawtooth roof, and the south block with its stair.
    p.append(part(s.ring([(west(-17), -17.0), (-33.8, -17.0), (east(-13), -13.0), (east(20), 20.0), (west(20), 20.0)]), 0, 13.5))
    p.append(part(s.ring([(west(20), 20.0), (east(20), 20.0), (-32.8, 20.0), (-32.8, 29.1), (-32.6, 37.2), (-36.7, 37.4),
                          (-60.4, 38.7), (-63.0, 37.8), (west(36.1), 36.1)]), 0, 14.5))
    # Six teeth of north-facing clerestories, each a tall north edge stepping down to the south.
    for i in range(6):
        o = -10.0 + 5.0 * i
        for j, top in enumerate((19.5, 17.5, 15.5)):
            o0, o1 = o + j * 1.67, o + (j + 1) * 1.67
            p.append(part(s.ring([(west(o0) + 1.5, o0), (east(o0) - 1.0, o0), (east(o1) - 1.0, o1), (west(o1) + 1.5, o1)]), 13.5, top))
    # The low wing with its glass garage doors, east of the main block.
    p.append(part(s.ring([(east(-9), -9.0), (-31.6, -8.6), (-27.1, 23.6), (-26.9, 25.0), (-32.8, 25.0), (east(20), 20.0)]), 0, 5.5))
    # The entrance on the plaza: a half-round canopy and the drum of windows above it.
    def half(r):          # a half-disc bulging east from the drum's middle
        return s.ring([(-31.5 + r * math.cos(math.radians(d)), -15.5 + r * math.sin(math.radians(d)))
                       for d in range(-90, 91, 12)])
    p.append(part(half(7.5), 0, 5.5))
    p.append(part(half(5.0), 5.5, 6.3))
    p.append(part(half(7.5), 6.3, 14.5))

    # The ground: OpenStreetMap's three outlines.
    def ring(pts):
        r = [s.at(a, o) for a, o in pts]
        return r + [r[0]]
    o = [ring([(-1.1, 23.3), (2.8, 23.1), (2.8, 19.1), (10.8, 19.2), (11.1, -3.6), (14.5, -3.6), (14.4, 3.1), (17.2, 5.9),
               (21.6, 6.1), (24.5, 3.1), (24.6, -3.3), (27.9, -3.3), (27.9, 3.7), (51.1, 4.6), (51.2, -12.9), (45.4, -13.5),
               (45.3, -15.7), (32.5, -16.1), (32.4, -14.1), (28.1, -14.3), (27.9, -9.7), (21.6, -9.7), (21.6, -13.5),
               (17.5, -13.6), (17.6, -9.9), (11.0, -9.9), (11.1, -16.8), (7.2, -16.8), (7.2, -19.7), (-5.4, -19.8),
               (-5.5, -16.9), (-9.4, -17.0), (-9.4, -5.6), (-10.3, -5.6), (-10.3, 20.3), (-1.4, 20.5)]),
         ring([(14.0, 23.2), (13.9, 57.6), (-8.4, 57.9), (-8.8, 69.9), (-34.4, 69.8), (-36.7, 37.4), (-32.6, 37.2),
               (-32.8, 29.1), (-24.4, 29.6), (-24.2, 26.5), (-4.8, 27.2), (-4.8, 23.5), (-1.1, 23.3), (2.8, 23.1)]),
         ring([(-64.3, 36.1), (-72.5, -7.9), (-71.8, -20.7), (-70.6, -23.7), (-68.3, -25.7), (-65.4, -27.3), (-60.2, -28.5),
               (-54.5, -29.9), (-48.9, -30.1), (-42.0, -28.7), (-34.3, -29.1), (-33.3, -22.4), (-29.7, -22.1), (-26.5, -20.4),
               (-23.9, -17.1), (-23.4, -14.1), (-24.1, -11.1), (-27.0, -11.6), (-29.3, -9.1), (-31.6, -8.6), (-27.1, 23.6),
               (-32.8, 24.7), (-32.8, 29.1), (-32.6, 37.2), (-36.7, 37.4), (-60.4, 38.7), (-63.0, 37.8)])]
    # Its mark: the gallery's O Street front, pediment, cornice, two storeys of windows, the arcaded porch and its stair.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '.#.#####.#.',
            '.#########.',
            '.#.#...#.#.',
            '.#########.',
            '.##.#.#.##.',
            '.####.####.',
            '###########']
    # Seen from O Street: the camera looks south-southwest at the gallery's front with the pavilion beside it.
    return {'o': o, 'p': p, 'v': 198, 'g': mark}
