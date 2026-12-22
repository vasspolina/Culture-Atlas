"""Galerie Rudolfinum, in the Rudolfinum, Alsovo nabrezi 12, Prague (Josef Zitek and Josef Schulz, built 1876 to
1884, opened 8 February 1885; restored for the Czech Philharmonic in 1990 to 1992).

The gallery is a unit of the Czech Philharmonic and holds the northern half of the building, the Philharmonic the
southern half with the Dvorak Hall; the record stands for the whole house, so the whole Rudolfinum is drawn. No other
drawing covers it.

The building is a neo-Renaissance block on the Vltava, about 100 m long and 60 m wide, two tall storeys over a
rusticated base. Its show front faces south onto Jan Palach Square: a broad flight of steps, end pavilions and a
curved middle bay whose attic, panelled, rises above the balustrade around the Dvorak Hall, under a low green roof
with a cresting. Behind it, the concert hall's long roof runs north to the middle; the northern half (the gallery)
has a large dark hipped roof over its central hall, lower glazed roofs, and small pyramid roofs on the corner
pavilions. Sources: OpenStreetMap's outline and roof parts (kept here, measured from the pin), and two Wikimedia
Commons photographs, "Praha Rudolfinum front.jpg" (the south front from the square) and "Praha Rudolfinum
isometric.jpg" (the river and south fronts from Letna).

Published: none of the heights. Estimated: the main cornice and balustrade at 18 m (as OpenStreetMap gives it; the
front photograph, scaled by the 44 m south front, agrees), the hall's attic to 25.5 m with its roof to 29 m (read
from both photographs; OpenStreetMap gives 30 m), the other roofs at OpenStreetMap's heights. The gallery's central
hall roof is hipped (the aerial view shows a ridge), not pyramidal as mapped. A raised mapped strip at the south-east
corner is left in the main block.

The frame is plain east and north from the pin (bearing 0): `along` runs north, `out` east; points below are written
(east, north). The pin stands inside the building, on its middle, so it is on the building.
"""

OUTLINE = [
    (-21.8, -48.4), (-22.8, -48.0), (-19.6, -36.5), (-18.6, -36.8), (-16.5, -29.1), (-11.4, -30.5), (-10.1, -26.2),
    (-9.5, -23.8), (-15.5, -22.2), (-12.9, -12.7), (-11.7, -13.0), (-9.3, -4.0), (-10.1, -3.8), (-7.1, 7.5), (-6.1, 7.2),
    (-3.8, 16.1), (-4.9, 16.5), (-2.2, 25.9), (7.2, 23.3), (6.9, 22.4), (18.9, 19.0), (19.5, 21.3), (31.6, 17.9),
    (30.9, 15.7), (42.9, 12.4), (43.1, 13.4), (52.6, 10.7), (50.0, 1.3), (48.9, 1.7), (45.3, -11.4), (46.1, -11.7),
    (45.1, -14.8), (44.4, -14.7), (40.6, -27.7), (41.8, -28.1), (39.2, -37.4), (33.2, -35.7), (31.3, -42.3),
    (36.5, -43.7), (34.3, -51.5), (40.4, -53.3), (37.2, -64.6), (31.2, -62.9), (29.1, -70.6), (24.1, -69.4),
    (21.8, -77.3), (13.1, -74.9), (13.3, -74.3), (7.6, -74.0), (0.0, -72.5), (-6.1, -70.5), (-11.9, -67.1),
    (-12.1, -67.8), (-21.0, -65.6), (-18.8, -57.6), (-23.8, -56.1)]

CORNICE = 18.0

# The Dvorak Hall: the curved attic over the south front and the hall behind it.
HALL = [(-6.3, -33.1), (24.8, -42.0), (17.1, -68.5), (15.1, -67.9), (11.4, -68.6), (5.6, -68.2), (-0.4, -66.6),
        (-5.2, -64.7), (-9.5, -62.2), (-11.9, -60.1), (-13.9, -59.6)]
HALL_NORTH = [(1.4, -14.8), (-1.6, -25.2), (25.8, -32.8), (28.8, -22.6)]
# The gallery's central hall, under its dark hipped roof.
GALLERY = [(8.8, 11.2), (36.1, 3.5), (28.8, -22.6), (1.4, -14.8)]
NORTH_BAY = [(19.5, 21.3), (31.6, 17.9), (28.6, 7.2), (16.6, 10.6)]
PAVILIONS = [
    [(41.8, -28.1), (32.5, -25.5), (29.9, -34.8), (39.2, -37.4)],
    [(52.6, 10.7), (43.1, 13.4), (40.6, 4.0), (50.0, 1.3)],
    [(-2.2, 25.9), (-4.9, 16.5), (4.6, 13.8), (7.2, 23.3)],
    [(-6.0, -24.8), (-3.4, -15.3), (-12.9, -12.7), (-15.5, -22.2)]]
TURRETS = [
    [(31.6, -36.2), (30.1, -41.4), (24.1, -39.6), (25.6, -34.4)],
    [(-8.4, -25.0), (-2.6, -26.5), (-4.0, -31.8), (-9.7, -30.3)]]


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    p = [part(ring(OUTLINE), 0, CORNICE)]
    p.append(part(ring(HALL), CORNICE, 29.0, 3.5, 'mansard'))
    p.append(part(ring(HALL_NORTH), CORNICE, 25.0, 3.0, 'hipped'))
    p.append(part(ring(GALLERY), CORNICE, 25.0, 3.0, 'hipped'))
    p.append(part(ring(NORTH_BAY), CORNICE, 25.0, 3.3, 'mansard'))
    for q in PAVILIONS:
        p.append(part(ring(q), CORNICE, 22.0, 2.9, 'pyramidal'))
    for q in TURRETS:
        p.append(part(ring(q), CORNICE, 21.0, 1.6, 'pyramidal'))
    return {
        'o': [ring(OUTLINE)],
        'p': p,
        'v': 5,
        'g': [
            '...#####...',
            '..#######..',
            '..#.#.#.#..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '...#####...',
            '.#########.',
        ],
    }
