"""Pioneer Works, 159 Pioneer Street, Red Hook, Brooklyn: the Pioneer Iron Works building of 1866, burnt in 1881 and
rebuilt; an arts centre since 2012 (renovation Sam Trimble, 2011 to 2012; WXY, 2022; reopened February 2025).

A three-storey red-brick front block on Pioneer Street and, behind it, a narrower wing that runs back to King Street and
holds the triple-height main hall under timber trusses. Sources: OpenStreetMap (way 248169219, named Pioneer Works,
Q17066088, height 12.3 m), whose outline matches the dark roof in Esri's aerial view and is kept as it is; Peterson Rich
Office (three storeys of brick and heavy timber, from Pioneer Street to King Street); a street photograph of the Pioneer
Street front from its east corner (Brooklyn Paper, 2025: three storeys with a corbelled cornice, eleven bays, a roll-up
door at the far end, a taller brick tower set back at the left); Commons, "Pioneer St Conover Street td (2018-07-07) 01"
(from the garden on the north-west side: the front block's cornice above the lower wall of the wing); interior views of
the main hall (Time Out; Commons, "The main hall of Pioneer Works.jpg": a long hall with timber trusses under a low
pitched roof, a gable end with a round window). The aerial view shows the wing's roof in two planes, the tower's square
roof near the front block's east side and its shadow.

Published: three storeys; 12.3 m (OpenStreetMap, from the city's survey). Estimated: the front parapet at 13.8 m, the
wing's eaves at 10.2 m and ridge at 12 m, the tower at 17.5 m and its place (from the aerial view and the photograph).
The planned roof terrace and observatory are not drawn: they are not built.

`along` runs down Pioneer Street from the block's west (garden) corner to its east corner; `out` runs from the Pioneer
Street front back towards King Street. The front block covers along 0 to 23.5, out 0 to 15.25; the wing along 1.4 to
18.7, out 15.25 to 61.2.
"""


def draw(h):
    s = h.site(131.6, 40.6794616, -74.0119966)
    part = h.part
    p = []
    # The front block on Pioneer Street: three storeys of brick, a flat roof, the street front's parapet a little higher.
    p.append(part(s.box(0, 23.5, 0, 15.25), 0, 12.3))
    p.append(part(s.box(0, 23.5, 0, 0.7), 12.3, 13.8))
    # The brick tower set back near the east side.
    p.append(part(s.box(17.0, 22.5, 3.0, 8.5), 0, 17.5))
    # The wing back to King Street with the main hall: brick walls under a low gabled roof.
    p.append(part(s.ring([(0.04, 15.28), (18.63, 15.23), (18.75, 61.18), (1.49, 61.16), (1.37, 18.28)]), 0, 12.0, 1.8, 'gabled'))
    # The ground the building stands on, as OpenStreetMap outlines it.
    o = s.ring([(23.53, 15.24), (18.63, 15.23), (18.75, 61.18), (1.49, 61.16), (1.37, 18.28), (0.04, 15.28), (0, 0), (23.49, 0.03)])
    # Its mark: the Pioneer Street front, three rows of windows, the roll-up door at its end, the tower behind.
    mark = ['.##........',
            '.##........',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#..',
            '#.#.#.#.#..',
            '#########..']
    # Seen from the east end of Pioneer Street, as in the photograph: the camera looks south-west at the front.
    return {'o': [o], 'p': p, 'v': 235, 'g': mark}
