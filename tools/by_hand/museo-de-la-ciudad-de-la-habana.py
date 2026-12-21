"""Museo de la Ciudad de La Habana, in the Palacio de los Capitanes Generales, Tacon 1, on the west side of the Plaza de
Armas, Old Havana: designed by Antonio Fernandez de Trevejos, built under Pedro de Medina from 1776, inaugurated in
1791 (works finished about 1834); the governors' palace, then the presidential palace and city hall, and the city
museum since 1968.

A square block of Jaimanitas stone filling its city block, around a large central courtyard with two storeys of arched
galleries (the Columbus statue in the middle). On the plaza front, along Calle Tacon, a portico of stone columns and
round arches over the pavement carries a long iron balcony; above it the tall main floor of balconied windows, a
cornice, and a parapet of stone posts and iron railings around a flat (azotea) roof. A small raised block stands on
the roof by the courtyard, and a raised frontispiece over the middle of the plaza front.

Sources: the OpenStreetMap multipolygon (relation 161499, "Museo de la Ciudad", addr:housename Palacio de los Capitanes
Generales, Wikidata Q3844986), outer way 23870828 and courtyard way 36735015, kept as they are: about 56 m along Tacon
and 60 m deep, the courtyard about 20 by 25 m; Spanish and English Wikipedia (architect, dates, ten stone columns in
the portico per Pezuela, nine openings upstairs, square plan, 60 to 90 cm walls); the floor plan on Commons
("Palacio de los Capitanes Generales. Havana, Cuba Floor Plan.jpg": the portico along Tacon, the galleries round the
court); Commons photographs: "Palacio Capitanes Generales Habana 2008.jpg" (the portico and balcony from the plaza
side), "Cuba 2013-02-01 (8612867160).jpg" (an oblique aerial view of the flat roofs, the parapet posts and railings,
the courtyard and a raised roof block), "Palast des Generalkapitäns Havanna 01.jpg" and "Laslovarga02" (the
courtyard), and old views c. 1900 ("Palacio de los Capitanes Generales, Havana, Cuba.jpg", "Habana - Plaza de Armas
II.jpg") showing the front whole with a central pediment; Esri aerial imagery (offset some metres from the OSM
outline, as usual here) confirms the flat roofs and the court.
No published heights: estimated from the photographs, the portico columns about 6.5 m with the arches and the
balcony at 8.8 m, the cornice at 16 m, the parapet to 17.2 m, the frontispiece to about 19.5 m (its present form is
not clear in the modern photographs I saw), the roof block 3.5 m above the roof. The portico depth (5 m) is taken
from the step in the OSM outline and the plan.

`along` runs north-north-west (bearing 339.5) along the plaza front on Tacon, from its south corner (along 0) to its
north corner (along 56); `out` runs east-north-east towards the plaza, so the front is at out = 0 and the back, on
Mercaderes, at out = -60. The camera looks west-south-west (v = 249.5) at the plaza front.
"""

OUTER = [[-82.3505847, 23.1401386], [-82.3503925, 23.13963], [-82.3499106, 23.1398034], [-82.3499133, 23.1398148],
         [-82.3498441, 23.1398397], [-82.3500362, 23.1403129], [-82.3500479, 23.1403152], [-82.3501097, 23.1402927],
         [-82.350121, 23.1403078], [-82.3505847, 23.1401386]]
COURT = [[-82.3504345, 23.1400271], [-82.3502075, 23.1401052], [-82.3501399, 23.1399391], [-82.3503669, 23.139861],
         [-82.3504345, 23.1400271]]

CORNICE = 16.0
PARAPET = 17.2
BALCONY = 8.8
PORTICO = 5.0      # depth of the portico on Tacon
COLS = 10          # stone columns along the front


def draw(h):
    s = h.site(339.5, OUTER[4][1], OUTER[4][0])      # the south corner of the Tacon front
    part = h.part
    p = []
    # The four ranges round the courtyard (court at along 21.0..40.7, out -49.3..-24.5), squared to the outline;
    # the back corners of the outline lie at along -2.2 / 57.7, out -60.8 / -59.4.
    A0, A1 = 21.0, 40.7
    O0, O1 = -49.3, -24.5
    back = -60.1
    ranges = [
        s.ring([(-1.4, -7.8), (A0, -7.8), (A0, back), (-2.2, -60.8)]),            # south range, on Obispo
        s.ring([(A1, -7.8), (56.8, -7.8), (57.7, -59.4), (A1, back)]),            # north range, on O'Reilly
        s.box(A0, A1, O1, -7.8),                                                  # front range, behind the portico
        s.box(A0, A1, back, O0),                                                  # back range, on Mercaderes
    ]
    for r in ranges:
        p.append(part(r, 0, CORNICE))
    # The front rooms between the portico and the main block, over its full length.
    p.append(part(s.box(0, 56.2, -7.8, -PORTICO), 0, CORNICE))
    # The upper floor over the portico, carried on the arches, out to the face of the balcony.
    p.append(part(s.box(0, 56.2, -PORTICO, 0), BALCONY, CORNICE))
    # The portico: ten columns and the arches between them, under the balcony.
    bay = 56.2 / (COLS - 1)
    for i in range(COLS):
        a = min(max(i * bay - 0.5, 0), 56.2 - 1.0)
        p.append(part(s.box(a, a + 1.0, -1.0, 0), 0, BALCONY - 1.2))
    p.append(part(s.box(0, 56.2, -1.0, 0), BALCONY - 2.2, BALCONY))
    p.append(part(s.box(0, 56.2, -PORTICO, -1.0), BALCONY - 0.6, BALCONY))
    # The iron balcony along the front.
    p.append(part(s.box(0, 56.2, 0, 0.9), BALCONY, BALCONY + 1.0))
    # The parapet round the outer edge and round the courtyard: stone posts with railings, drawn as a low wall.
    edge = [
        s.ring([(-2.2, -60.8), (-1.4, -7.8), (-0.6, -7.8), (-1.4, -60.0)]),
        s.ring([(57.7, -59.4), (56.9, -7.8), (56.1, -7.8), (56.9, -58.6)]),
        s.ring([(-1.4, -60.0), (56.9, -58.6), (57.7, -59.4), (-2.2, -60.8)]),
        s.box(0, 56.2, -0.8, 0),
    ]
    for r in edge:
        p.append(part(r, CORNICE, PARAPET))
    for r in (s.box(A0 - 0.6, A1 + 0.6, O1, O1 + 0.6), s.box(A0 - 0.6, A1 + 0.6, O0 - 0.6, O0),
              s.box(A0 - 0.6, A0, O0, O1), s.box(A1, A1 + 0.6, O0, O1)):
        p.append(part(r, CORNICE, PARAPET - 0.2))
    # The raised block on the roof between the courtyard and the south end of the front.
    p.append(part(s.box(A0 - 1, A0 + 9, O1 + 1, O1 + 9), CORNICE, CORNICE + 3.5))
    # The frontispiece over the middle of the plaza front.
    p.append(part(s.box(23.6, 32.6, -10.0, 0), PARAPET, 19.5, 2.3, 'gabled'))
    p.append(part(s.box(23.6, 32.6, -3.0, 0), CORNICE, PARAPET))
    return {
        'o': [OUTER],
        'p': p,
        'v': 249.5,
        'g': [
            '.....#.....',
            '....###....',
            '#.#.#.#.#.#',
            '###########',
            '##.##.##.##',
            '##.##.##.##',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
        ],
    }
