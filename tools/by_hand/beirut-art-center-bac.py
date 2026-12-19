"""Beirut Art Center, SAFE Building, Street 93, Zone 66 Adlieh, Jisr el Wati, Beirut.

BAC opened in 2009 in a factory on Street 97 that Raed Abillama converted. In 2019 it moved a few minutes' walk to the
SAFE building ("Dépôts pour entreposage"), a concrete storage warehouse on the corner of Street 88 and Street 93, where
it uses two floors. This file draws the SAFE warehouse, the building at the record's address; the pin sits on it, on
OpenStreetMap's "Beirut Art Center" gallery node.
Sources: the 2019 photograph announcing the new space (forumpermanente.org, "Beirut Art Center's new location"), taken
from Street 88 south of the corner, which shows the south and east fronts, and Esri aerial imagery, which shows a flat
roof inside OpenStreetMap's outline (way 545746284, 48 x 42 m, with a short cut corner at the south-west). Published:
nothing on its size. Estimated: the height, 18 m, from the photograph (the goods door on the south front, taken as
4.5 m, goes about four times into the wall); the roof stair house, from a dark block on the aerial view; the first-floor
platform at the west end of the south front, from the photograph.
`along` runs north up the east front on Street 88 from the south-east corner; `out` runs east, so the building lies at
out < 0.
"""


def draw(h):
    s = h.site(7.6, 33.881756, 35.531134)
    part = h.part
    # The ground the warehouse covers, as OpenStreetMap outlines it.
    ring = [[35.530674, 33.882188], [35.531194, 33.882128], [35.531134, 33.881756], [35.530683, 33.881825],
            [35.530631, 33.88188], [35.530674, 33.882188]]
    p = []
    # The warehouse: one flat-roofed concrete block.
    p.append(part(ring, 0, 18.0))
    # The stair house on the roof, towards the north-east.
    p.append(part(s.box(28, 34, -11, -6), 18.0, 21.0))
    # The platform with its canopy at first-floor height at the west end of the south front.
    p.append(part(s.box(-1, 2.2, -40, -32), 4.2, 4.7))
    # Its mark: the front with its band of windows and two goods doors.
    mark = ['###########',
            '#.........#',
            '#.........#',
            '#.........#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.........#',
            '#.##...##.#',
            '#.##...##.#',
            '###########']
    # As in the photograph: from Street 88 south of the corner, looking north-west at the south and east fronts.
    return {'o': [ring], 'p': p, 'v': 325, 'g': mark}
