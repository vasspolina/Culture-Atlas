"""Denver Performing Arts Complex, home of the Denver Center for the Performing Arts, 14th and Curtis Streets.

The complex fills four blocks between 14th Street, Arapahoe Street, Champa Street and Speer Boulevard: the Municipal
Auditorium (Robert Willison, 1908; remade inside as the Ellie Caulkins Opera House, 2005, with a new fly tower), the
Helen Bonfils Theatre Complex (the DCPA's own theatres, 1979), Boettcher Concert Hall (Hardy Holzman Pfeiffer, 1978) and
the Buell Theatre (1991, on the site of the 1953 arena), joined by the Galleria, the old line of Curtis Street under a
glass barrel vault. The parking garage on the vault's northwest side belongs to the complex but is left to the map.
The record's pin stands in the Galleria beside the Buell.

OpenStreetMap outlines each building well but gives them all one height, 20 m. Outlines are kept from it; the parts on
them come from the Esri aerial view (the vault's line and width, the Bonfils' stepped roof, the opera house's fly tower)
and from photographs on Wikimedia Commons: "Denverperformingartscomplexoutside.JPG" (the vault's end on 14th Street),
"Denver Municipal Auditorium.JPG" (the auditorium from 14th and Champa), "Dcpa2 - Flickr - socialgalavant.jpg",
"Denver Performing Arts Complex.jpg" and "Denverperformingartscomplexbackview.JPG" (the Bonfils from Speer). Published:
the glass roof 80 ft (24 m) high (Wikipedia); the auditorium's walls 75 ft (23 m) (STRUCTURE magazine). Estimated from
the photographs: the vault's spring, the fly tower (35 m), the Buell (27 m), Boettcher (25 m), the Bonfils' blocks
(26 m at the top, 12 m at the foot) and the low curved vault round the Bonfils (16 m).

`along` runs up the Galleria northeast to 14th Street (a = 93); `out` runs southeast towards Champa Street (o = 93 at the
Buell's and the opera house's back walls). The vault lies between out = -12 and 8 beside the Buell, -18 and 0.5 beside Boettcher.
"""

BONFILS = [(-104.998956, 39.744542), (-104.998758, 39.744391), (-104.999042, 39.74417), (-104.999089, 39.744153), (-104.999146, 39.744142), (-104.99923, 39.744142), (-104.999299, 39.744156), (-104.999361, 39.744182), (-104.99955, 39.744319), (-104.999646, 39.744312), (-104.999571, 39.744381), (-104.999589, 39.744393), (-104.99962, 39.744397), (-104.999636, 39.744399), (-104.99964, 39.744513), (-104.999663, 39.744544), (-104.999672, 39.744555), (-104.999678, 39.744567), (-104.999679, 39.744572), (-104.99968, 39.744579), (-104.999679, 39.744591), (-104.999677, 39.744602), (-104.999672, 39.744611), (-104.999664, 39.74462), (-104.999656, 39.744628), (-104.999649, 39.744633), (-104.999502, 39.744707), (-104.999498, 39.744734), (-104.999236, 39.74488), (-104.998998, 39.744721), (-104.998998, 39.744666), (-104.998978, 39.744647), (-104.99898, 39.744594), (-104.998958, 39.744577), (-104.998956, 39.744542)]
BUELL = [(-104.998182, 39.744396), (-104.998145, 39.744423), (-104.998167, 39.74444), (-104.997691, 39.744811), (-104.997025, 39.7443), (-104.997072, 39.744265), (-104.997083, 39.744176), (-104.99718, 39.744183), (-104.997544, 39.743906), (-104.998099, 39.744333), (-104.998182, 39.744396)]
OPERA = [(-104.997691, 39.744811), (-104.997658, 39.744837), (-104.997223, 39.745171), (-104.996558, 39.74466), (-104.996624, 39.744609), (-104.996653, 39.744632), (-104.996682, 39.744586), (-104.996717, 39.744544), (-104.996759, 39.744505), (-104.996801, 39.744474), (-104.996846, 39.744447), (-104.996895, 39.744424), (-104.996948, 39.744405), (-104.996918, 39.744383), (-104.997025, 39.7443), (-104.997691, 39.744811)]
BOETTCHER = [(-104.998559, 39.744301), (-104.998931, 39.744012), (-104.999056, 39.743912), (-104.998603, 39.743568), (-104.998048, 39.743999), (-104.998168, 39.744089), (-104.99822, 39.744048), (-104.998559, 39.744301)]
# The Galleria's floor as OpenStreetMap outlines it: the ground between the buildings under the glass.
GALLERIA = [(-104.999236, 39.74488), (-104.998998, 39.744721), (-104.998998, 39.744666), (-104.998978, 39.744647), (-104.99898, 39.744594), (-104.998958, 39.744577), (-104.998956, 39.744542), (-104.998758, 39.744391), (-104.999042, 39.74417), (-104.999089, 39.744153), (-104.999146, 39.744142), (-104.99923, 39.744142), (-104.999299, 39.744156), (-104.999361, 39.744182), (-104.99955, 39.744319), (-104.999646, 39.744312), (-104.999571, 39.744381), (-104.999589, 39.744393), (-104.99962, 39.744397), (-104.999698, 39.744334), (-104.999579, 39.744236), (-104.999557, 39.744251), (-104.999439, 39.744157), (-104.999392, 39.744132), (-104.999338, 39.744108), (-104.999281, 39.744093), (-104.999223, 39.744088), (-104.999165, 39.744088), (-104.999117, 39.744091), (-104.999059, 39.744109), (-104.999046, 39.744099), (-104.999005, 39.744068), (-104.998931, 39.744012), (-104.998559, 39.744301), (-104.99822, 39.744048), (-104.998168, 39.744089), (-104.998296, 39.744186), (-104.99829, 39.74419), (-104.998221, 39.744242), (-104.998148, 39.744297), (-104.998099, 39.744333), (-104.998182, 39.744396), (-104.998145, 39.744423), (-104.998167, 39.74444), (-104.997691, 39.744811), (-104.997658, 39.744837), (-104.997223, 39.745171), (-104.997298, 39.745229), (-104.997389, 39.745299), (-104.99774, 39.745029), (-104.997786, 39.745064), (-104.998079, 39.744838), (-104.998379, 39.744607), (-104.998432, 39.744647), (-104.998509, 39.744588), (-104.998552, 39.744621), (-104.998557, 39.744625), (-104.998702, 39.744736), (-104.998811, 39.744652), (-104.999156, 39.74492), (-104.999197, 39.744899), (-104.99923, 39.744883), (-104.999236, 39.74488)]


def ring(pts):
    r = [list(p) for p in pts]
    return r if r[0] == r[-1] else r + [r[0]]


def draw(h):
    s = h.site(45.0, 39.74466, -104.9981)
    part = h.part
    p = []
    # The Ellie Caulkins Opera House in the 1908 auditorium: brick walls to the cornice, a low hipped roof over the house,
    # the tall gabled fly tower towards Champa Street, and the pavilions at the corners on 14th Street.
    p.append(part(ring(OPERA), 0, 23.0))
    p.append(part(s.box(38, 92, 14, 48), 23.0, 27.0, 4.0, 'hipped'))
    p.append(part(s.box(46, 87, 48, 85), 0, 35.0, 4.0, 'gabled'))
    p.append(part(s.box(80, 93.3, 80, 93.3), 0, 27.5, 2.0, 'hipped'))
    p.append(part(s.box(81, 93.3, 13, 25), 0, 26.0, 1.5, 'hipped'))
    # The Buell Theatre: one dark flat-roofed box, its lobby balconies facing the Galleria.
    p.append(part(ring(BUELL), 0, 27.0))
    # Boettcher Concert Hall: a square hall with a lower band along Champa Street.
    p.append(part(ring(BOETTCHER), 0, 16.0))
    p.append(part(s.box(-115, -51, 1, 46), 16.0, 25.0))
    # The Helen Bonfils Theatre Complex: a low foot, then stepped blocks turned off the street grid, highest at the north.
    p.append(part(ring(BONFILS), 0, 12.0))
    p.append(part(s.ring([(-96, -75), (-80, -92), (-52, -85), (-50, -61), (-67, -39), (-80, -42)]), 12.0, 20.0))
    p.append(part(s.ring([(-94, -76), (-80, -89), (-57, -80), (-56, -67), (-76, -59)]), 20.0, 26.0))
    # The glazed atrium between the Bonfils and the garage.
    p.append(part(s.box(-62, -45, -50, -14), 0, 18.0, 4.0, 'round'))
    # The Galleria: the straight glass barrel from 14th Street past the Buell, 24 m at the crown, and on between the
    # Bonfils and Boettcher, where it narrows a little ...
    p.append(part(s.box(-24, 93.3, -12, 8), 0, 24.0, 10.0, 'round'))
    p.append(part(s.box(-92, -24, -18, 0.5), 0, 22.0, 9.0, 'round'))
    # ... the lobby fronts under it, along the Buell and the opera house ...
    p.append(part(s.box(-24, 93.3, 8, 13), 0, 18.0))
    # ... and its lower curved arm that wraps round the Bonfils towards Speer Boulevard, its vault in three steps.
    for r0, r1, z0, z1 in ((13, 27, 0, 12.0), (15.5, 24.5, 12.0, 14.5), (17.5, 22.5, 14.5, 16.0)):
        p.append(part(s.arc(-92, -36, r0, r1, 90, 180, 16), z0, z1))
        p.append(part(s.box(-92 - r1, -92 - r0, -70, -36), z0, z1))
    # Its mark: the end of the glass vault on 14th Street between the garage and the old auditorium.
    mark = ['....###....',
            '..##.#.##..',
            '.#..#.#..#.',
            '#.#.#.#.#.#',
            '###########',
            '##.......##',
            '##.......##',
            '##.......##',
            '##.......##']
    o = [ring(GALLERIA), ring(BONFILS), ring(BUELL), ring(OPERA), ring(BOETTCHER)]
    # Seen from 14th Street, looking southwest down the vault, with the auditorium's facade on the left.
    return {'o': o, 'p': p, 'v': 225, 'g': mark}
