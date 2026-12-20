"""Cukrarna Gallery, Poljanski nasip 40, Ljubljana: the former sugar refinery (built from 1828, raised by two storeys in
the 1840s, extended from 1854), converted to a gallery to plans by Scapelab (competition 2009, works 2018-21).

The renovation kept the shell, the window layout and the form of the pitched tiled roof, and put a new concrete and
steel structure inside. This file draws the gallery building only. The former residential wing, Palaca Cukrarna
(Ambrozev trg 3), stands about 10 m to the west and is not drawn.

Sources: OpenStreetMap's outline (way 186326190, public building at Poljanski nasip 40, with building parts 1592453985,
1592453986, 1592453946 and 1592453987). Its corners are nearly square, and the plan positions below are taken from it.
Photographs on Wikimedia Commons: "Cukrarna, Ljubljana" (the river front after 2021, seen from the north-east bank:
seven rows of windows, a long red tiled roof with a gable at the east end and a hip at the west end, and a step in
the roof where the block gets narrower); "Cukrarna 2023" (the south side: the middle wing with its high gable facing
south, the hipped west end, and a steel frame structure at the east end); "Cukrarna-Ljubljana" and
"20130528 Ljubljana 327" (before the works). The Slovenian Wikipedia article gave the building history.
Published: the plan dimensions (from the mapped outline). Estimated from the photographs, at about 3 m a storey with a
taller ground floor: eaves at 21.5 m above the riverside, a roof pitch of about 40 degrees (ridge of the wide western
body about 31 m, of the narrower eastern body about 28 m), the steel frame at the east end about 19 m, the bridges to
it and the small south canopy at assumed heights. The court on the south side lies about one storey above the
riverside path; the model stands everything on one ground.

`along` runs with the river front from west to east (bearing 82.6); `out` runs from the river front (out = -15) south
towards the courtyard. The east end of the building is at along = 59.3.
"""


def draw(h):
    s = h.site(82.6)
    part = h.part
    eave = 21.5
    p = []
    # The wide western body (22.5 m deep), hipped at its west end; its roof runs on under the middle wing.
    p.append(part(s.box(-25.7, 27.1, -15.0, 7.5), 0, eave + 9.4, 9.4, 'hipped'))
    # The shallow projection on the south side at the west end, under the eaves.
    p.append(part(s.ring([(-26.7, 6.3), (-25.7, 6.3), (-25.7, 7.5), (-10.3, 7.5), (-10.3, 11.3), (-26.7, 11.3)]), 0, eave))
    # The middle wing on the south side, its high gable facing the courtyard: ridge running square to the river.
    wing = part(s.box(4.5, 27.1, 1.4, 18.8), 0, eave + 9.5, 9.5, 'gabled')
    wing[6] = 1
    p.append(wing)
    # The narrower eastern body (16.4 m deep), its gable at the east end over the river path.
    p.append(part(s.box(25.7, 59.3, -15.0, 1.4), 0, eave + 6.9, 6.9, 'gabled'))
    # The steel frame structure at the east end, and the covered bridges that join it to the building.
    p.append(part(s.ring([(53.1, 9.1), (59.2, 9.1), (56.1, 29.8), (53.1, 29.7)]), 0, 19.0))
    p.append(part(s.box(53.5, 59.1, 5.5, 9.1), 18.4, 19.0))
    p.append(part(s.box(53.7, 55.5, 0.4, 5.5), 18.4, 19.0))
    # The small canopy on the south side, east of the middle wing.
    p.append(part(s.box(25.7, 32.4, 5.7, 9.1), 3.4, 3.8))
    # The ground the building covers, as OpenStreetMap outlines it (the gallery building, way 186326190).
    o = s.ring([(-25.6, -15.0), (59.3, -15.1), (59.3, 1.4), (55.5, 1.4), (55.5, 5.5), (59.1, 5.5), (59.1, 9.1),
                (56.1, 29.8), (53.1, 29.7), (53.1, 9.1), (53.5, 9.1), (53.5, 5.5), (53.7, 5.5), (53.7, 1.4),
                (25.7, 1.4), (25.7, 5.7), (32.4, 5.7), (32.4, 9.1), (27.1, 9.1), (27.1, 18.8), (4.5, 18.8),
                (4.5, 7.5), (-10.3, 7.5), (-10.3, 11.3), (-26.7, 11.3), (-26.7, 6.3), (-25.7, 6.3)])
    # The mark: the long river front under its red roof, the gable at the east end, rows of small windows.
    mark = ['.#.........',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from across the Ljubljanica, from the north-east: the river front and the east gable.
    return {'o': [o], 'p': p, 'v': 200, 'g': mark}
