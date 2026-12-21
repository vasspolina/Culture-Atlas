"""Portikus, Alte Brücke 2, on the Maininsel, Frankfurt am Main (Christoph Mäckler, opened 5 May 2006; financed by
the Stiftung Giersch).

A tall single house of red sandstone-coloured walls under a steep slate saddle roof, standing on the island beside the
Alte Brücke, the bridge's east side. The ridge runs east to west: the gables face the bridge and the river downstream;
the north slope of the roof is partly glazed (de.wikipedia, Baunetz Wissen), so Olafur Eliasson's 2006 light piece
showed through it. A grey stair and lift block between the house and the bridge is not drawn.

Sources: OpenStreetMap way 39383376 "Portikus" (Wikidata Q2105106), an outline of about 17 m east to west by 10 m north
to south, which is kept as it is. Photographs seen: Wikimedia Commons "Portikus, Frankfurt, South view 20191130 1"
(long south side and west gable) and "Portikus Maininsel Frankfurt am Main 2024-10-02 01" (from the river, with the
bridge). Published: the architect, the dates, the glazed north roof. Estimated from the photographs, scaled to the
mapped 17 m length: eaves about 14 m above the island, a roof pitch near 60 degrees, so the ridge about 23 m; the
chimney at the east end of the ridge.

Frame: h.site(90) at the pin: `along` runs east, `out` runs south, in metres.
"""

RING = [[8.6874345, 50.1079715], [8.6874338, 50.1080594], [8.687195, 50.1080586], [8.6871957, 50.1079707],
        [8.6874345, 50.1079715]]
EAVE, RIDGE = 14.0, 23.0


def draw(h):
    s = h.site(90)
    part = h.part
    p = [part(RING, 0, RIDGE, RIDGE - EAVE, 'gabled')]
    # Chimney at the east end, on the ridge line, as in both photographs.
    a = [s.of(c) for c in RING[:-1]]
    a1 = max(x for x, _ in a)
    om = sum(y for _, y in a) / 4
    p.append(part(s.box(a1 - 1.6, a1 - 0.6, om - 0.5, om + 0.5), EAVE, 24.2))
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#########.',
            '.#########.',
            '.#########.']
    # The south side and west gable, as seen across the Main's arm from Sachsenhausen: camera looks north-east.
    return {'o': [RING], 'p': p, 'v': 30, 'g': mark}
