"""Zachęta National Gallery of Art, plac Stanisława Małachowskiego 3, Warsaw (Stefan Szyller, built 1898 to 1900,
sculpture by Zygmunt Otto; the south wing opened 1903; a north-west wing by Feliks Dzierżanowski built 1991 to 1999).

A neo-Renaissance exhibition palace of two tall storeys on a low base. Its front faces east-north-east across the
square: a balustraded main block with corner pavilions and, in the middle, a portico of two columns between piers
under a deep entablature (inscribed ARTIBUS) and a sculpted pediment. Szyller planned four wings around a court;
only the front building and the south wing were built then, and the rest of the plot, behind, was filled by the
1990s wing (Polish and English Wikipedia). OpenStreetMap outlines the whole building well (way 28894938, "Zachęta",
3 levels, no heights); the outline is kept as it is.

Sources: the mapped outline; two frontal photographs on Wikimedia Commons ("Zachęta - budynek z oddalenia.jpg" and
"Zachęta - budynek.jpg"), which show the front with the Holy Trinity church to its south. No aerial view was seen.
Published: the dates and the wings. Estimated from the photographs, scaled by the 48 m front of the mapped outline:
the balustrade at 17 m, the corner pavilions at 18.5 m, the portico 20 m wide with its entablature at 18.7 m and the
pediment's apex at 23 m. Estimated without a view: the south wing and the 1990s wing at 15 m, and the exhibition
halls between them at 12 m with low glass roofs.

`along` runs south-south-east (bearing 158) along the front, from its north corner (along 0) to its south end
(along 48); `out` runs west-south-west into the building, so the front is at out = 0, the portico steps at out = -2.7
and the back, on the Saxon Garden side, at out = 43 to 47. The pin stands inside the building, behind the front.
"""

CORNICE = 17.0      # the balustrade over the main block
PAVILION = 18.5     # the corner pavilions with their vases
ENTAB = 18.7        # the portico's entablature, under the pediment
APEX = 23.0         # the pediment's apex
WING = 15.0         # the south wing and the 1990s wing
HALL = 12.0         # the exhibition halls behind the front


def draw(h):
    s = h.site(158, 52.2395844, 21.0116121)
    part = h.part
    outline = s.ring([
        (-1.1, 6.0), (-0.9, 13.9), (0.3, 14.2), (1.6, 41.0), (4.8, 43.0), (6.4, 43.1), (52.0, 46.7), (49.8, 11.1),
        (49.8, 8.9), (48.5, 8.8), (48.7, 7.1), (49.0, 5.5), (49.2, 5.5), (49.6, 2.2), (47.6, 0.9), (47.4, -0.2),
        (35.4, -0.8), (35.4, -1.7), (31.9, -1.8), (31.9, -1.4), (31.8, 0.2), (25.9, -0.2), (21.2, -0.5), (21.3, -2.6),
        (18.4, -2.7), (18.3, -1.5), (5.9, -2.2), (4.4, -0.4), (3.1, -0.5), (3.1, 0.1), (0.0, 0.0), (-0.4, 5.8)])
    p = []
    # The front building: the main block to the balustrade.
    p.append(part(s.ring([(0.0, 0.0), (47.5, -0.3), (49.6, 2.2), (49.8, 16.0), (0.4, 16.0), (-0.4, 5.8)]), 0, CORNICE))
    # Its corner pavilions, a step higher.
    p.append(part(s.box(0.0, 4.5, -0.8, 16.0), 0, PAVILION))
    p.append(part(s.box(43.5, 48.0, -0.8, 16.0), 0, PAVILION))
    # A low hipped roof behind the balustrade.
    p.append(part(s.box(4.5, 43.5, 1.5, 14.5), CORNICE - 1.0, CORNICE + 1.5, 2.5, 'hipped'))
    # The portico: piers and columns to the entablature, then the pediment, its ridge running into the building.
    p.append(part(s.box(15.5, 33.5, -2.7, 16.0), 0, ENTAB))
    p.append(part(s.box(15.5, 33.5, -2.7, 19.0), ENTAB, APEX, APEX - ENTAB, 'gabled'))
    # The steps up to the three doors.
    p.append(part(s.box(18.4, 31.9, -4.0, -2.7), 0, 1.2))
    # The low set-back piece at the north end of the front.
    p.append(part(s.ring([(-1.1, 6.0), (-0.4, 5.8), (0.4, 16.0), (0.3, 14.2), (-0.9, 13.9)]), 0, 9.0))
    # The south wing (1903), along the south side.
    p.append(part(s.ring([(36.0, 16.0), (49.8, 16.0), (52.0, 46.7), (36.0, 45.4)]), 0, WING))
    p.append(part(s.ring([(39.0, 19.0), (47.5, 19.0), (48.8, 43.5), (39.0, 42.7)]), WING, WING + 1.5, 1.5, 'gabled'))
    # The 1990s wing, along the north side to the Saxon Garden.
    p.append(part(s.ring([(0.4, 16.0), (14.0, 16.0), (14.0, 44.0), (6.4, 43.1), (4.8, 43.0), (1.6, 41.0)]), 0, WING))
    # The exhibition halls between, under glass roofs.
    p.append(part(s.ring([(14.0, 16.0), (36.0, 16.0), (36.0, 45.4), (14.0, 44.0)]), 0, HALL))
    p.append(part(s.box(16.5, 24.0, 19.0, 42.0), HALL, HALL + 1.8, 1.8, 'gabled'))
    p.append(part(s.box(26.0, 33.5, 19.0, 42.5), HALL, HALL + 1.8, 1.8, 'gabled'))
    g = [
        '...........',
        '.....#.....',
        '....###....',
        '...#####...',
        '#..#####..#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '###########',
    ]
    return {'o': [outline], 'p': p, 'v': 248, 'g': g}
