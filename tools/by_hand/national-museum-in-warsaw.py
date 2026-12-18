"""National Museum in Warsaw, Aleje Jerozolimskie 3 (Tadeusz Tolwinski; designed 1926, built 1927 to 1938).

Not in the mapped set. OpenStreetMap outlines the whole building as one multipolygon (relation 2250401, way 1026716622
with the court 1026716621, tagged 4 levels and no height), and that outline matches the Esri aerial picture closely;
its many small notches are the stone pilasters of the facades. Here the outline is kept as its corners. One building
holds both museums: the National Museum in the west and middle, the Polish Army Museum in the east block around the
inner court. Both are drawn, since it is one building at one address.

Sources: Esri World Imagery (the glazed roofs form a U: up the middle wing, along the back of the forecourt and up the
third wing, with glass hipped roofs on the two wing ends facing the avenue; the west wing, the rear range and the
Army Museum have flat dark roofs; a lower block stands behind the centre); Wikimedia Commons views of the forecourt
with its eight-pillar portico and pool (Facade NMW 01, Muzeum Narodowe w Warszawie, Muzeum Narodowe Warszawa 2010a),
the avenue front from the east (Muzeum Narodowe Warszawa 2010c), the Army Museum front (Muzeum Wojska Polskiego
Warszawa 001, Vojenske muzeum) and a pre-1939 view along the avenue. Plan positions come from the mapped outline. No
published heights were found: the cornice of the forecourt and its wings, 18 m, is estimated from the doors and steps
in the photographs, with low glass roofs to about 20.5 m and the wing-end pavilions to 21 m; the Army Museum range,
which stands visibly lower than the third wing beside it, about 14 m; the west wing and rear range 17 m; the block
behind the centre 11 m.

`along` runs east-north-east along Aleje Jerozolimskie (bearing 73.5); `out` runs south-south-east, away from the
avenue. The facade on the avenue lies at out = -66; the forecourt opens between along = -106 and -71.
"""


def draw(h):
    s = h.site(73.5)
    part = h.part
    outline = [
        s.ring([(8.6, -66.5), (8.6, 14), (-70, 14), (-70, 29), (-108, 29), (-108, 14), (-186, 14), (-186, -66),
                (-169, -66), (-169, -3), (-123, -3), (-123, -66), (-106, -66), (-106, -14), (-71, -14), (-71, -66)]),
        s.ring([(-54, -49), (-9, -49), (-9, -4), (-54, -4)]),
    ]
    p = []
    # The west wing and the range along the back of the garden court: flat roofs.
    p.append(part(s.box(-186, -169, -66, -3), 0, 17.0))
    p.append(part(s.box(-186, -123, -3, 14), 0, 17.0))
    # The middle wing (west side of the forecourt): gallery under a glass ridge, and its pavilion on the avenue.
    p.append(part(s.box(-123, -106, -52, -3), 0, 20.5, 2.5, 'gabled'))
    p.append(part(s.box(-123, -106, -66, -52), 0, 21.0, 3.0, 'hipped'))
    p.append(part(s.box(-123, -106, -3, 14), 0, 18.0))
    # The portico block at the head of the forecourt: glass ridge along the front, flat behind.
    p.append(part(s.box(-106, -71, -14, -2), 0, 20.5, 2.5, 'gabled'))
    p.append(part(s.box(-106, -71, -2, 14), 0, 18.0))
    # The third wing (east side of the forecourt), and its pavilion on the avenue.
    p.append(part(s.box(-71, -54, -52, -4), 0, 20.5, 2.5, 'gabled'))
    p.append(part(s.box(-71, -54, -66, -52), 0, 21.0, 3.0, 'hipped'))
    # Small glass pyramids where the wings meet the back range.
    p.append(part(s.box(-119, -110, 2, 10), 18.0, 20.0, 2.0, 'pyramidal'))
    p.append(part(s.box(-67, -59, -2, 6), 14.0, 16.5, 2.5, 'pyramidal'))
    # The lower block behind the centre.
    p.append(part(s.box(-108, -70, 14, 29), 0, 11.0))
    # The Polish Army Museum: the ranges round the inner court, lower than the galleries, with a corner pavilion.
    p.append(part(s.box(-54, -9, -66.5, -49), 0, 14.0))
    p.append(part(s.box(-9, 8.6, -66.5, -49), 0, 15.5, 1.5, 'hipped'))
    p.append(part(s.box(-9, 8.6, -49, -4), 0, 14.0))
    p.append(part(s.box(-71, 8.6, -4, 14), 0, 14.0))
    # Its mark: the eight-pillar portico between the two wings of the forecourt.
    mark = ['##.......##',
            '##.......##',
            '##.......##',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    # Seen from Aleje Jerozolimskie, looking into the forecourt (south-south-east).
    return {'o': outline, 'p': p, 'v': 163.5, 'g': mark}
