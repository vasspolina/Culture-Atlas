"""Dunedin Public Art Gallery, 30 The Octagon, Dunedin, New Zealand: the former D.I.C. department store on the lower
(south-west) side of the Octagon, refitted for the gallery, which moved in from Logan Park in 1996 (Wikipedia). The
record is the gallery itself, a council unit with no other building, so its building is this one. The old street
front is kept as a screen: a shop storey under the red curved canopy, then a giant order of white columns (single and
paired) through two storeys to a deep cornice, with a glazed pediment over the middle-left bays. The new glass front
stands behind the columns, and from the pediment a glazed gabled roof runs back over the atrium.

Sources: OpenStreetMap way 381871952 ("Dunedin Public Art Gallery", tourism=gallery, wikidata Q5314986, 3 levels, no
height), kept as the outline; it matches Esri World Imagery (zoom 19), which shows a flat roof with the long glazed
atrium ridge running from the Octagon front about 35 m back, set towards the south side, and a lower plant annex at the
back. Wikimedia Commons photographs: "DPAG.jpg" (the front from the Octagon: two bays left of the pediment, four to its
right), "Dunedin Public Art Gallery - exterior.jpg" (close view: canopy, paired columns, the glazed pediment and the
glass bay behind), "Reading Cinemas Dunedin and neighbours, 15 Jun 2026.jpg" (looking south-west along the lower
Octagon: the gallery between the taller corner block at Princes Street and the cinema). The 25.26 m height OpenStreetMap
gives the five-storey corner block, visibly taller than the gallery, bounds the estimate.

Published: the plan (mapped outline; front 22.6 m on the Octagon, 44.7 m deep on the north side). No height is
published. Estimates, scaled by people and the canopy in the photographs: shop storey 4.5 m, columns to 15 m, cornice
16.5 m, the building behind 15.5 m, the pediment and the atrium ridge 20.5 m, the back annex 12 m.

`along` runs south-west (bearing 246.7) from the front's north corner on the Octagon (-45.8743257, 170.5029387) along
the party wall with the cinema; `out` runs square to it, to the north-west, so the building lies at negative out: the
front runs from out 0 (north, by the cinema) to -22.6 (south, by the corner block).
"""

OUTLINE = [
    [170.5030179, -45.8744538], [170.5030547, -45.8745123], [170.5030315, -45.8745302], [170.5029271, -45.8746048],
    [170.5028228, -45.8746783], [170.5026262, -45.874623], [170.5026006, -45.8745785], [170.5024876, -45.8746128],
    [170.5024084, -45.8744847], [170.5029387, -45.8743257], [170.5030179, -45.8744538]]

GLASS = 1.5            # the new glass front, set back behind the old column screen
PED = (-18.6, -12.2)   # the pediment and the atrium ridge behind it, in out


def draw(h):
    s = h.site(246.7, -45.8743257, 170.5029387)
    part = h.part
    p = []
    # The gallery behind the screen: flat-roofed, the plan of the mapped outline from the glass front back.
    body = s.ring([(GLASS, 0), (GLASS, -22.6), (2.4, -23.8), (13.1, -28.2), (23.8, -32.5), (35.3, -20.8),
                   (35.2, -15.5), (35.2, 0)])
    p.append(part(body, 0, 15.5))
    # The lower annex with plant at the back, towards Moray Place's rear lane.
    p.append(part(s.box(35.2, 44.8, -15.5, 0), 0, 12.0))
    # The atrium: a glazed gabled roof from the pediment some 35 m back.
    p.append(part(s.box(0, 35.0, PED[0], PED[1]), 15.5, 20.5, 4.5, 'gabled'))
    # The old front as a screen: the shop storey under the canopy, the columns, the cornice and its pediment.
    p.append(part(s.box(0, GLASS, -22.6, 0), 0, 4.5))
    for o in (-0.7, -4.4, -8.1, -11.6, -12.6, -18.2, -19.2, -22.0):
        p.append(part(s.circle(0.6, o, 0.45, 12), 4.5, 15.0))
    p.append(part(s.box(0, GLASS, -22.6, 0), 15.0, 16.5))
    p.append(part(s.box(0, GLASS, PED[0], PED[1]), 16.5, 20.5, 4.0, 'gabled'))
    return {
        'o': [OUTLINE],
        'p': p,
        'v': 247,   # looking south-west from the Octagon at the column front and its glazed pediment
        'g': [
            '...........',
            '....#......',
            '...###.....',
            '..#####....',
            '###########',
            '#.#.#...#.#',
            '#.#.#...#.#',
            '#.#.#...#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
