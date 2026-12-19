"""Fondazione Prada, Largo Isarco 2, Milan (a 1910 gin distillery rebuilt by OMA, opened 2015; the Torre added in 2018).

The record stands for the whole walled complex: seven old distillery buildings and three new ones (Podium, Cinema,
Torre) round a courtyard. OpenStreetMap outlines every building well (checked against Esri aerial imagery) but gives
only the Torre a height, so the outlines are kept here, one part per building, and stood up from photographs: views
across the courtyard and of the Cisterna, the Haunted House, the Torre and the Deposito on Wikimedia Commons ("Fondazione
prada, milano, cortile 01/02", "Milano - Fondazione Prada - Torre", "Torre and Dposito of Fondazione Prada in Milan",
"P za Olivetti, fondaz Prada LU02687", the Haunted House category, "Symbiosis @ Piazza Adriano Olivetti"), Bas Princen's
view over the Cinema to the Podium, and the aerial view.
Published: the Torre is 60 m high on nine floors whose clear height rises from 2.7 m to 8 m, half on a rectangular plan
and half on a trapezoidal one (OMA, ArchDaily, Arch2O), with a panoramic lift in a diagonal structure on its south side
toward the Deposito; the Haunted House has four storeys. Estimated from the photographs: everything else. The Haunted
House about 20 m at its south block, stepping down to the north (to the Podium) in two terraces; the Podium about 15 m
(glazed ground floor, aluminium-foam box above, running north over a passage to the Galleria Nord); the Cisterna about
15 m with its rounded north end; the Deposito two gabled halls, eaves about 12 m, ridges about 15.5 m, gables to the
south; the Galleria Sud a row of small gabled bays facing Piazza Olivetti; the Cinema a low 8 m box with a planted roof;
the Galleria Nord a single tall storey. Which Torre floors are trapezoidal is not published: here the ground floor
follows OpenStreetMap's wedge and the rest alternate, the top two rectangular. The lift head's height (64 m) and place
are estimates; the diagonal structure is left out.
Positions are metres east (e) and north (n) of the pin, which sits on the small building at the complex's northeast
corner on Largo Isarco. The buildings run with the street grid, about 3.4 degrees off north.
"""

TORRE_WEDGE = [(-128.2, -14.9), (-127.8, -22.8), (-127.2, -32.8), (-144.4, -33.8), (-161.4, -34.6), (-161.6, -32.9),
               (-162.1, -25.9), (-144.8, -20.6)]
TORRE_FULL = [(-128.2, -14.9), (-127.8, -22.8), (-127.2, -32.8), (-144.4, -33.8), (-161.4, -34.6), (-161.6, -32.9),
              (-162.1, -25.9), (-162.6, -16.9)]
BUILDINGS = {
    'corner': [(-6.1, 4.5), (-0.2, 4.9), (0.0, 0.0), (0.1, -2.5), (-5.8, -3.0)],
    'house': [(-20.4, 3.9), (-19.4, -8.4), (-5.5, -7.4), (-5.8, -3.0), (-6.1, 4.5)],
    'nord': [(-20.4, 3.9), (-78.8, 0.3), (-77.8, -12.1), (-19.4, -8.4)],
    'nord_w': [(-96.5, -5.5), (-78.8, 0.3), (-77.8, -12.1), (-96.2, -13.1)],
    'nord_end': [(-96.5, -5.5), (-96.2, -13.1), (-116.3, -14.3), (-116.8, -11.6)],
    'east': [(3.0, -50.0), (1.3, -20.1), (-8.7, -20.9), (-7.2, -50.8), (-6.8, -56.3), (-6.2, -69.8), (-5.9, -73.1),
             (-5.8, -75.9), (4.2, -74.3), (4.1, -71.1)],
    'podium': [(-35.6, -22.4), (-18.9, -21.5), (-17.0, -55.1), (-33.1, -55.9)],
    'podium_w': [(-35.6, -22.4), (-33.1, -55.9), (-33.2, -56.5), (-45.9, -57.2), (-50.3, -57.2), (-52.4, -23.7)],
    'podium_bridge': [(-52.4, -23.7), (-53.4, -11.5), (-36.3, -10.4), (-35.6, -22.4)],
    'passage': [(-45.9, -57.2), (-44.2, -82.6), (-48.9, -83.5), (-49.0, -78.7), (-50.3, -57.2)],
    'haunted': [(-16.1, -68.9), (-17.0, -55.1), (-33.1, -55.9), (-33.2, -56.5), (-32.7, -69.7)],
    'tickets': [(-6.2, -69.8), (-16.1, -70.3), (-16.1, -68.9), (-32.7, -69.7), (-31.9, -80.1), (-5.8, -75.9), (-5.9, -73.1)],
    'shed': [(-31.9, -80.1), (-44.2, -82.6), (-45.9, -57.2), (-33.2, -56.5), (-32.7, -69.7)],
    'cinema': [(-87.9, -22.4), (-84.7, -67.3), (-84.8, -71.2), (-73.6, -70.6), (-73.9, -66.9), (-76.9, -21.5)],
    'sud_e': [(-73.5, -80.1), (-49.0, -78.7), (-48.9, -83.5), (-72.7, -87.7)],
    'cisterna': [(-102.3, -32.7), (-99.6, -71.9), (-107.1, -72.4), (-110.2, -71.5), (-111.4, -70.4), (-113.5, -67.4),
                 (-115.3, -40.6), (-114.3, -36.6), (-112.1, -34.2), (-109.4, -33.1)],
    'deposito_e': [(-140.2, -99.1), (-123.2, -96.4), (-124.1, -83.4), (-127.2, -32.8), (-144.4, -33.8)],
    'deposito_w': [(-157.4, -101.9), (-140.2, -99.1), (-144.4, -33.8), (-161.4, -34.6)],
}
# The Galleria Sud: its corners, cut below into gabled bays.
SUD = ((-124.1, -83.4), (-73.5, -80.1), (-72.7, -87.7), (-123.2, -96.4))   # NW, NE, SE, SW


def draw(h):
    s = h.site(0)          # along = north, out = east, at the pin
    part = h.part

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    p = []

    def add(name, top, roof=0, shape='', base=0):
        p.append(part(ring(BUILDINGS[name]), base, top, roof, shape))

    # Along Largo Isarco: the corner lodge, the three-storey house under a hipped roof, the long gabled wing (bar, library).
    add('corner', 4.5)
    add('house', 13.5, 3.0, 'hipped')
    add('east', 11.0, 3.0, 'gabled')
    # The north range: the Galleria Nord, one tall storey; to the west a gabled two-storey block and a low shed.
    add('nord', 7.5)
    add('nord_w', 9.0, 2.5, 'gabled')
    add('nord_end', 5.0)
    # The Podium: one 15 m box over the glazed ground floor, its north end raised over the passage to the Galleria Nord.
    add('podium', 15.0)
    add('podium_w', 15.0)
    add('podium_bridge', 15.0, base=6.5)
    add('passage', 5.0)
    # The Haunted House: four storeys at its south end, stepping down to the north in two terraces.
    def hh_band(n0, n1, top):
        # the house between two lines across it (n measured as a share of its depth from the south side)
        sw, se, ne, nw = (-32.7, -69.7), (-16.1, -68.9), (-17.0, -55.1), (-33.1, -55.9)
        lerp = lambda a, b, t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
        pts = [lerp(sw, nw, n0), lerp(se, ne, n0), lerp(se, ne, n1), lerp(sw, nw, n1)]
        p.append(part(ring(pts), 0, top))
    hh_band(0.0, 0.52, 20.0)
    hh_band(0.52, 0.78, 15.2)
    hh_band(0.78, 1.0, 10.4)
    # The ticket hall in front of it and the old shed with its tiled roof beside it.
    add('tickets', 5.5)
    add('shed', 7.5, 2.0, 'hipped')
    # The Cinema, a low box with a planted roof, in the courtyard.
    add('cinema', 8.0)
    # The Cisterna, with its rounded north end.
    add('cisterna', 15.0, 2.0, 'hipped')
    # The Deposito: two long gabled halls side by side, gables to Piazza Olivetti.
    add('deposito_e', 15.5, 3.5, 'gabled')
    add('deposito_w', 15.5, 3.5, 'gabled')
    # The Galleria Sud: a row of seven small gabled bays, and its plainer east end.
    nw, ne, se, sw = SUD
    lerp = lambda a, b, t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    for i in range(7):
        t0, t1 = i / 7, (i + 1) / 7
        pts = [lerp(nw, ne, t0), lerp(nw, ne, t1), lerp(sw, se, t1), lerp(sw, se, t0)]
        p.append(part(ring(pts), 0, 9.0, 2.5, 'gabled'))
    add('sud_e', 8.0, 2.0, 'gabled')
    # The Torre: nine floors, rising in height, alternately on OpenStreetMap's wedge and on the full rectangle.
    tops = [3.6, 8.1, 13.2, 18.9, 25.2, 31.9, 39.4, 48.6, 60.0]
    z = 0.0
    for i, top in enumerate(tops):
        plan = TORRE_FULL if i % 2 or i == len(tops) - 1 else TORRE_WEDGE
        p.append(part(ring(plan), z, top))
        z = top
    # The panoramic lift on its south side, rising past the roof terrace.
    p.append(part(ring([(-157.0, -34.4), (-152.5, -34.2), (-152.5, -38.4), (-157.0, -38.6)]), 0, 64.0))

    outline = [ring(TORRE_FULL)] + [ring(v) for v in BUILDINGS.values()]
    # The mark: the Torre with its lift head, the Deposito's gable, the Haunted House, the low sheds, seen from the south.
    mark = ['..#........',
            '.###.......',
            '.###.......',
            '.###.......',
            '.###.......',
            '.###...###.',
            '.###...###.',
            '####...###.',
            '#####.####.',
            '###########',
            '###########']
    # Seen from Piazza Olivetti, looking north up the street grid at the Deposito, the Haunted House and the Torre.
    return {'o': outline, 'p': p, 'v': 357, 'g': mark}
