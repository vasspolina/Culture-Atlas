"""MAK, Museum fuer angewandte Kunst (formerly the k.k. Oesterreichisches Museum fuer Kunst und Industrie), Stubenring 5,
Vienna: the main building by Heinrich von Ferstel, built 1869 to 1871 in brick and stone in the Neo-Renaissance
manner, the first museum on the Ringstrasse, with Ferdinand Laufberger's sgraffito frieze under the cornice.

Only Ferstel's building on the Stubenring is drawn. Ludwig Baumann's extension of 1906 to 1908 behind it on the
Weiskirchnerstrasse and Ferstel's school building next door (the Kunstgewerbeschule, now the University of Applied
Arts) are left out.

Sources: the OpenStreetMap outline (way 10354503, Stubenring 5, mapped at one height of 28 m), which matches the
plan and is used corner for corner; the Wikipedia articles (English and German) for the dates; a photograph of the
Stubenring front (Wikimedia Commons, "Wien 01 Museum fuer angewandte Kunst a.jpg") and the engraving of the front in
Bermann's guide of 1880. They show a long front in three parts. In the middle is a block of three storeys, standing
forward of the wings, with the entrance portico and a pediment; above its cornice and the frieze, a raised brick
attic with a balustrade runs over the roof of the columned hall. Two-storey wings on either side end in a balustrade,
and at each end is a pavilion with a hipped roof. The covered columned court (the Saeulenhalle) lies inside the
middle block.

Published: the plan dimensions, from the mapped outline. The front is 98.5 m long and the wings are 31.7 m deep. The
middle block is 27.5 m wide and stands 5.7 m forward of the wings on the Ring and 7.6 m beyond them at the back.
OpenStreetMap's 28 m is taken for the top of the attic. Estimated from the photographs, by counting storeys: the
middle block's cornice at 24 m, the wings' balustrade at 16.5 m, the end pavilions' eaves at 17.5 m and their roof
ridges at 22 m. The attic's extent over the hall is estimated, and so are the low roofs behind the balustrades.

`along` runs north-north-east (bearing 34.3) along the Stubenring front, from the corner on the Weiskirchnerstrasse
(along = 0) to the north corner (98.5). `out` runs square to it, into the building, away from the Ring (out = 0 is
the wings' front; the back is at 31.7). The pin (48.208, 16.381) stands about 60 m north-west of the building, on
the far side of the Stubenring.
"""

MID_A0, MID_A1 = 35.5, 63.0     # the middle block, along the front
WING = 16.5                     # the wings' balustrade
CORNICE = 24.0                  # the middle block's cornice
ATTIC = 28.0                    # the raised attic over the columned hall (OpenStreetMap's height)


def draw(h):
    s = h.site(34.3, 48.2072824, 16.3810454)
    part = h.part
    outline = s.ring([
        (98.5, -0.3), (85.4, -0.3), (63.0, -0.2), (63.0, -5.9), (52.1, -5.6), (52.1, -6.4), (46.7, -6.4),
        (46.7, -5.6), (35.5, -5.8), (35.5, -0.1), (0.0, 0.0), (-0.1, 31.7), (13.0, 31.8), (13.0, 30.9),
        (35.4, 31.0), (35.5, 39.4), (62.9, 39.2), (62.9, 30.5), (85.3, 30.4), (85.3, 31.7), (98.6, 31.7)])
    p = []
    # The end pavilions, with hipped roofs.
    p.append(part(s.ring([(0.0, 0.0), (13.0, 0.0), (13.0, 31.8), (-0.1, 31.7)]), 0, 22.0, 4.5, 'hipped'))
    p.append(part(s.ring([(85.4, -0.3), (98.5, -0.3), (98.6, 31.7), (85.3, 31.7)]), 0, 22.0, 4.5, 'hipped'))
    # The wings, two storeys to the balustrade, and the low roofs behind it.
    for a0, a1 in ((13.0, MID_A0), (MID_A1, 85.4)):
        p.append(part(s.box(a0, a1, 0.0, 30.9), 0, WING))
        p.append(part(s.box(a0, a1, 1.5, 29.4), WING, WING + 2.5, 2.5, 'hipped'))
    # The middle block, three storeys to the cornice, forward of the wings on the Ring and beyond them at the back.
    p.append(part(s.ring([(MID_A0, -5.8), (63.0, -5.9), (62.9, 39.2), (MID_A0, 39.4)]), 0, CORNICE))
    # Its low roof, and the raised attic over the columned hall.
    p.append(part(s.box(MID_A0 + 1.0, MID_A1 - 1.0, -4.8, 38.2), CORNICE, CORNICE + 2.0, 2.0, 'hipped'))
    p.append(part(s.box(MID_A0 + 2.5, MID_A1 - 2.5, 2.0, 31.0), CORNICE, ATTIC))
    # The glass roof of the hall, set within the attic.
    p.append(part(s.box(MID_A0 + 4.5, MID_A1 - 4.5, 4.0, 29.0), ATTIC - 0.5, ATTIC + 1.0, 1.5, 'gabled'))
    # The entrance portico with its pediment.
    p.append(part(s.box(46.7, 52.1, -6.4, -5.6), 0, 9.5, 1.5, 'gabled'))
    return {
        'o': [outline],
        'p': p,
        'v': 124,
        'g': [
            "....###....",
            "..#######..",
            "..#.#.#.#..",
            "#.#######.#",
            "###########",
            "#.#.#.#.#.#",
            "###########",
            "#.#.###.#.#",
            "#.#.#.#.#.#",
            "###########",
        ],
    }
