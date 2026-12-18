"""Museum of Contemporary Art (Muzej suvremene umjetnosti), Avenija Dubrovnik 17, Novi Zagreb (Igor Franic, competition
2003; built 2003 to 2009, opened 11 December 2009).

Sources: the Wikipedia article (14,600 m2 in all; architect and dates); OpenStreetMap, which outlines the building
(way 30453995, height 28) and maps its stacked bars as building parts at 5 to 16, 8.5 to 19, 16.5 to 27.5 and 11 to
27.5 m; Esri aerial imagery (the three roofs one behind another, the light well in the south bar, the notch where the
bars meet); and the photographs in Wikimedia Commons' "Building of the Museum of Contemporary Art in Zagreb" (from
the east and northeast: the north bar lifted on round concrete columns over the entrance terrace, the lower south and
middle bars, the building standing on a raised terrace behind a concrete wall). The outline (91 by 85 m) and the four
bars with their heights are OpenStreetMap's, kept as mapped; the terrace (2 m), the enclosed ground floor and how far
it is set back, the columns and the plant box on the roof are estimated from the photographs.

`along` runs north up the east facade from the building's southwest corner; `out` runs east, so the east facade on
Ulica Ede Murtica is at out = 91 and the south facade, towards Avenija Dubrovnik, at along = 0.
"""


def draw(h):
    s = h.site(358, 45.778381, 15.981294)
    part = h.part
    p = []
    outline = s.ring([(0.0, 0.0), (85.2, 0.0), (85.3, 91.0), (0.0, 91.0)])
    # The raised terrace the museum stands on, behind its concrete retaining wall.
    p.append(part(outline, 0, 2.0))
    # The enclosed ground floor (lobby, shop, halls), set back from the east end, which is open under the bars.
    p.append(part(s.box(3, 80, 2, 62), 0, 5.0))
    # Under the west half of the north bar the halls run up to its underside.
    p.append(part(s.box(62, 79, 2, 52), 5.0, 16.5))
    # The south bar, lifted on columns, with its notch on the north side and the light well cut through it.
    p.append([[s.ring([(0.0, 91.0), (32.0, 91.0), (32.2, 37.0), (15.4, 37.0), (15.5, 29.0), (32.6, 29.0), (32.9, 0.0),
                       (0.0, 0.0)]),
               s.ring([(7.0, 49.0), (7.0, 56.7), (18.6, 56.9), (18.7, 49.2)])], 8.5, 19.0, 0, '', None, 0])
    # The middle bar, the lowest, between the two.
    p.append(part(s.box(20.6, 61.9, 0, 91.0), 5.0, 16.0))
    # The north bar, the tallest, on top of the middle one and lifted over the entrance terrace at its east end;
    # the notch is a light well on its roof.
    p.append(part(s.ring([(52.0, 0.0), (79.4, 0.0), (79.5, 17.4), (69.9, 17.4), (69.9, 25.7), (79.5, 25.8),
                          (79.6, 91.0), (52.3, 91.0)]), 16.5, 27.5))
    # Its north face hangs lower, to 11 m, over the columns along the north side.
    p.append(part(s.box(79.4, 85.2, 0, 91.0), 11.0, 27.5))
    # A plant box on the north bar's roof.
    p.append(part(s.box(63, 75, 52, 61), 27.5, 30.5))
    # The round columns in the open parts of the ground: under the east end of each bar and along the north side.
    cols = [(5, 70, 8.5), (5, 84, 8.5), (18, 70, 8.5), (18, 84, 8.5), (28, 70, 8.5), (28, 84, 8.5),
            (40, 70, 5.0), (40, 84, 5.0), (52, 70, 5.0), (52, 84, 5.0)]
    for a in (60, 69, 78):
        for o in (66, 76, 86):
            cols.append((a, o, 16.5))
    for o in (8, 20, 32, 44, 56):
        cols.append((82.5, o, 11.0))
    for a, o, top in cols:
        p.append(part(s.circle(a, o, 0.8, 12), 2.0, top))
    # Its mark: the east facade, the south and middle bars low on the left, the north bar high on the right on columns.
    mark = ['.....######',
            '.....######',
            '####.######',
            '###########',
            '#######.#.#',
            '#######.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the northeast, as in the photographs from Ulica Ede Murtica: the camera looks southwest at the east end.
    return {'o': [outline], 'p': p, 'v': 240, 'g': mark}
