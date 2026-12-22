"""EMST, National Museum of Contemporary Art, in the former Fix brewery, Syngrou Avenue at Amvrosiou Frantzi, Athens
(Takis Zenetos with Margaritis Apostolidis, 1957-1961; north part demolished 1994-95 for the metro; converted to the
museum by 3SK Stylianidis Architects, opened 2000 on the ground floor, completed 2014).

Sources: OpenStreetMap way 241550163 (tagged Εθνικό Μουσείο Σύγχρονης Τέχνης), a plain rectangle of 35 by 95 m between
Syngrou Avenue (north-west side), Kallirrois Avenue (south-east side) and Amvrosiou Frantzi (the south-west end); the
museum's page on the building (18,142 m² on a 3,123 m² plot, elongated linear facades with an emphasis on the
horizontal; the Syngrou and Frantzi facades kept, the north-east end left as the cut of the demolition) and its photograph
from the Syngrou and Frantzi corner: one long white block of ground floor and five floors, the long side crossed by
continuous window ribbons (a low ribbon, a thin strip, a tall ribbon, a thin strip, a thin strip under the parapet), the
Frantzi end blank, and a small plant box on the roof near that end. A press report gives eight levels in all (with two
below ground). Published: the plan and the floor count. Estimated: the height (26 m, from six storeys of an industrial
frame), the ribbon heights (read off the photograph) and the roof box.

`along` runs up Syngrou Avenue from the Frantzi corner (along = 0) to the north-east cut (95); `out` runs from the
Syngrou frontage (0) to Kallirrois (35).
"""


def draw(h):
    s = h.site(45.2, 37.9628551, 23.7247755)
    part = h.part
    L, W, top = 95.0, 35.0, 26.0
    inset = 0.5
    p = []
    # The ground floor: glazed, set a little back under the white body.
    p.append(part(s.box(0.8, L - 0.8, 0.8, W - 0.8), 0, 5.5))
    # The white body, banded: solid courses alternate with window ribbons set in on the two long sides.
    bands = [(5.5, 7.5, 0), (7.5, 9.8, 1), (9.8, 12.0, 0), (12.0, 12.7, 1), (12.7, 14.4, 0), (14.4, 18.2, 1),
             (18.2, 19.6, 0), (19.6, 20.3, 1), (20.3, 23.8, 0), (23.8, 24.5, 1), (24.5, top, 0)]
    for lo, hi, ribbon in bands:
        o0, o1 = (inset, W - inset) if ribbon else (0.0, W)
        p.append(part(s.box(0.0, L, o0, o1), lo, hi))
    # The plant box on the roof, set back near the Frantzi end.
    p.append(part(s.box(8, 20, 12, 24), top, top + 4.0))
    o = s.box(0.0, L, 0.0, W)
    # Its mark: the long white block with its ribbons, seen from the Syngrou corner.
    mark = ['...........',
            '........##.',
            '###########',
            '#.........#',
            '###########',
            '#.........#',
            '#.........#',
            '###########',
            '#.........#',
            '###########',
            '#.#.#.#.#.#']
    # The camera looks east-north-east from the Syngrou and Frantzi corner, at the long Syngrou facade and the blank end.
    return {'o': [o], 'p': p, 'v': 80, 'g': mark}
