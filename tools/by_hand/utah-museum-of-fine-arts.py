"""Utah Museum of Fine Arts, Marcia and John Price Museum Building, 410 Campus Center Drive, University of Utah
(Machado and Silvetti Associates with Prescott Muir Architects; opened 2 June 2001).

Sources: OpenStreetMap's outline of the building (way 33633128, "Marcia & John Price Museum Building", two levels,
flat roof), which fits the aerial view and is kept as it is; Esri World Imagery at zoom 19 for the roof blocks; the
architects' project page (five rectangular volumes stepping up round a central grand gallery 55 ft tall under a
semi-translucent clerestory, with a large projected window; two floors), with its two building sections and ground plan;
photographs: the view down the campus mall to the entry (Machado Silvetti, "NorthView-walkway" and "01"), the entry
front (Wikimedia Commons, "Utah_Museum_of_Fine_Arts.jpeg"), the southeast side from the lawn ("02" and Commons
"Museum_of_Fine_Arts.jpg").

Published: the gallery's 55 ft (16.8 m) inner height, the two floors. Estimated from the sections scaled to that height
and to the outline, and from the photographs: the gallery's brick to 18 m and the clerestory to 20.5 m; the southeast
wing 15.8 m; the northeast gallery wing 14.4 m; the front block on the mall 12.9 m; the auditorium wing 9.5 m; the
entry bay 9.6 m; the projected window 6.4 to 11.9 m. The site falls to the south, where a concrete plinth shows under
the brick; the model stands everything on the entry level. The plan widths of the blocks come from the roof joints in
the aerial view.

`along` runs northeast, along the entry front from the auditorium towards Campus Center Drive; `out` runs southeast,
from the mall (the entry front at out = -25.4) through the building to the lawn (the southeast face at out = 35).
"""


def draw(h):
    s = h.site(56, 40.76021, -111.84328)
    part = h.part
    p = []
    # The grand gallery, in the middle: brick to 18 m, then the glass clerestory band, set in a little, to 20.5 m.
    p.append(part(s.box(-11, 9, -11, 15), 0, 18.0))
    p.append(part(s.box(-10.7, 8.7, -10.7, 14.7), 18.0, 20.5))
    # The projected window on the gallery's southwest wall, at the upper floor.
    p.append(part(s.box(-13.2, -11, 6, 14), 6.4, 11.9))
    # The northeast gallery wing, on Campus Center Drive, with the shop's glass at its foot on the entry front.
    p.append(part(s.box(9, 28.1, -23.2, 15), 0, 14.4))
    # The southeast wing, the tallest of the brick blocks, its long face to the lawn.
    p.append(part(s.box(-3, 28.1, 15, 35), 0, 15.8))
    # The front block on the mall, two floors, running back along the gallery's northwest side.
    p.append(part(s.ring([(-27.5, -25.4), (1.5, -25.4), (1.5, -23.2), (9, -23.2), (9, -11), (-11, -11),
                          (-11, -7), (-27.5, -7)]), 0, 12.9))
    # The entry: a lower glazed bay standing forward of the front.
    p.append(part(s.box(1.5, 10.2, -25.4, -22.6), 0, 9.6))
    # The auditorium wing, lower, reaching out towards the mall; the side entrance is on its northeast face.
    p.append(part(s.box(-32.5, -15, -52.2, -25.4), 0, 9.5))
    # The terrace along the gallery's southwest side, over the basement.
    p.append(part(s.ring([(-16.3, -7), (-11, -7), (-11, 15), (-3, 15), (-3, 18.1), (-8.6, 18.1), (-8.6, 15.3),
                          (-16.3, 15.3)]), 0, 1.0))
    # The ground the building covers, as OpenStreetMap outlines it.
    o = [[-111.8433394, 40.7600143], [-111.8434858, 40.7601809], [-111.8435985, 40.7601241], [-111.8437182, 40.7602604],
         [-111.8437688, 40.7602349], [-111.8439451, 40.7604354], [-111.8437729, 40.7605222], [-111.8437165, 40.7604581],
         [-111.8435986, 40.760324], [-111.8434342, 40.7604069], [-111.8433477, 40.7604505], [-111.8433335, 40.7604343],
         [-111.843156, 40.7605238], [-111.8427736, 40.7600886], [-111.8430772, 40.7599355], [-111.8431873, 40.7600609],
         [-111.8432444, 40.760032], [-111.8432628, 40.7600529], [-111.8433394, 40.7600143]]
    # Its mark: the view down the mall, the clerestory band over the gallery above the long two-storey front.
    mark = ['..#######..',
            '..#.#.#.#..',
            '..#######..',
            '###########',
            '###########',
            '##..####..#',
            '###########',
            '##..#..####',
            '##..#..####']
    # Seen from the campus mall, as in the photographs: the camera looks southeast at the entry front.
    return {'o': [o], 'p': p, 'v': 146, 'g': mark}
