"""Museum of PKI Treachery (Museum Pengkhianatan PKI (Komunis)), Monumen Pancasila Sakti, Lubang Buaya, East Jakarta
(Army History Centre; opened 1 October 1992).

Only the museum hall is drawn, not the monument park: the long two-storey hall on the west side of the forecourt with
the fountain, south of the older Museum Paseban (the squarer building on the north side of the same court). It is
identified by the Wikipedia photograph "Museum of PKI Treason.jpg" (the front, seen from the forecourt: the name over
an entrance porch set left of the middle, the fountain on the right), by the museum's published coordinates
(6 deg 17' 27.8" S, 106 deg 54' 26.3" E, which fall on that porch) and by Esri satellite imagery, where the roof and the
porch match OpenStreetMap's untagged ways 505532285 (the hall) and 505532288 (the porch). The record's pin lies about
220 m east, off the building.

Published: nothing but the plan, which is OpenStreetMap's: the hall 63.9 m by 24.7 m, its long axis 1.6 deg east of
north, the porch 10 m wide and 7 m deep on the east front. Estimated from the photograph, scaled by the 64 m front:
walls to about 10 m (two storeys), a low skirt roof to 12.6 m, the upper hipped roof set in 3.5 m and rising to about
19.5 m; the porch's eaves at 5 m and its own two-tier hipped roof to about 10.4 m. `along` runs north along the hall
from its southwest corner; `out` runs east, toward the forecourt; the front is at out = 24.7.
"""


def draw(h):
    sw = [106.9070396, -6.2912451]
    s = h.site(1.6, sw[1], sw[0])
    part = h.part
    hall = [[106.9070552, -6.2906712], [106.9072786, -6.2906772], [106.907263, -6.2912511], sw, [106.9070552, -6.2906712]]
    p = []
    # The hall: two storeys of walls, under eaves that overhang about a metre.
    p.append(part(s.box(1.0, 62.9, 1.0, 23.7), 0, 10.2))
    # The roof's lower tier: a shallow skirt over the whole plan.
    p.append(part(s.box(0.0, 63.9, 0.0, 24.7), 10.2, 12.6, 2.4, 'hipped'))
    # The upper tier: a tall hipped roof set in from the skirt's edge.
    p.append(part(s.box(3.5, 60.4, 3.5, 21.2), 12.4, 19.5, 7.1, 'hipped'))
    # The entrance porch on the forecourt, left of the middle as seen from the front: posts, then its own two tiers.
    p.append(part(s.box(17.5, 26.2, 24.7, 33.0), 0, 5.0))
    p.append(part(s.box(16.8, 26.9, 24.7, 33.7), 5.0, 6.8, 1.8, 'hipped'))
    p.append(part(s.box(18.3, 25.4, 25.6, 32.6), 6.6, 10.4, 3.8, 'hipped'))
    porch = s.box(16.8, 26.9, 24.7, 33.7)
    # Its mark: the front, the two-tier roof over the long hall and the porch with its own roof.
    mark = ['...#####...',
            '.#########.',
            '###########',
            '.#.###...#.',
            '.#######.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########']
    # Seen from the forecourt, as in the photograph: the camera looks west at the east front.
    return {'o': [hall, porch], 'p': p, 'v': 272, 'g': mark}
