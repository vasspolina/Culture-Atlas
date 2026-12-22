"""Fiji Museum, Thurston Gardens, Suva (building opened 1955, built by Narain Construction Co.; added to in the 1970s).

Sources: OpenStreetMap's footprint (way 1309951782, tagged Fiji Museum, wikidata Q2652153), which the pin sits on; Esri
World Imagery of the site (offset about 4 m north-east of the map, otherwise matching the footprint); photographs on
Wikimedia Commons: "FIJI MUSEUM, SUVA, FIJI ISLANDS.jpg" (the garden front: a hipped iron roof over a lattice veranda
and stone steps), "Fiji Museum in Suva.jpg" (a tall flat-roofed rendered block with a canopy and mural) and two interior
views of the canoe hall, "Fiji MuseumMatthiasSuessen-7923.jpg" and "-7935.jpg" (a gabled nave on portal frames, high
clerestory windows, openings to lower side aisles). The museum's own site gives 1955 for the opening and two later
sections, 1972 and 1978.

From the aerial view: a flat-roofed square block at the south-west end (about 18 by 18 m, as mapped), the long canoe
hall running north-east with its gabled nave and a lower aisle on the south-east, a range of hipped roofs along the
north-west (the garden front), a gabled wing about 15 by 31 m to the south-east, and a low annex at the north-east end
that the map leaves out (about 6 m beyond its edge). No heights are published: every height here is estimated from the
photographs (single-storey ranges about 5 to 6 m; the nave about 9.5 m at its ridge; the square block about 7 m).

`along` runs north-east (bearing 48) down the canoe hall, `out` runs south-east, from the pin; the mapped walls all lie
on these two directions.
"""


def draw(h):
    s = h.site(48)
    part = h.part
    p = []
    # The square flat-roofed block at the south-west end (the tall rendered block with the mural canopy).
    p.append(part(s.box(-19.6, -2.1, -8.6, 9.5), 0, 7.0))
    # The canoe hall: a gabled nave with clerestory walls above a lower aisle on the south-east.
    p.append(part(s.box(-2.1, 44.3, -7.0, 3.5), 0, 9.5, 3.0, 'gabled'))
    p.append(part(s.box(-2.1, 44.3, 3.5, 8.6), 0, 5.0))
    p.append(part(s.box(19.8, 27.5, 8.6, 12.2), 0, 4.0))
    # The garden front on the north-west: two hipped ranges with verandas, and the low link at the south-west end.
    p.append(part(s.box(6.1, 24.0, -17.7, -7.0), 0, 6.0, 2.2, 'hipped'))
    p.append(part(s.box(24.0, 44.2, -17.7, -7.0), 0, 6.0, 2.2, 'hipped'))
    p.append(part(s.box(-2.1, 6.1, -12.6, -7.0), 0, 4.5))
    # The south-east wing, gabled along its length.
    p.append(part(s.box(-6.3, 8.7, 9.5, 41.0), 0, 6.5, 2.5, 'gabled'))
    # The low annex at the north-east end, seen on the aerial view beyond the mapped edge.
    p.append(part(s.box(44.2, 50.0, -16.0, 0.0), 0, 4.5))
    outline = [(6.1, -12.6), (-2.1, -12.5), (-2.1, -8.6), (-19.6, -8.6), (-19.3, 9.5), (-6.3, 9.5), (-6.3, 41.0),
               (8.7, 41.0), (8.5, 14.6), (-1.1, 14.6), (-1.1, 8.7), (19.9, 8.6), (19.8, 12.2), (27.5, 12.2),
               (27.5, 8.5), (44.3, 8.4), (44.3, 0.0), (50.0, 0.0), (50.0, -16.0), (44.2, -16.0), (44.2, -17.7),
               (6.1, -17.7)]
    # Its mark: the garden front, a hipped roof over a lattice veranda.
    mark = ['...#####...',
            '.#########.',
            '###########',
            '.#.......#.',
            '.#.#####.#.',
            '.#.#.#.#.#.',
            '.#.#####.#.',
            '.#.......#.',
            '###########']
    # Seen from the gardens on the north-west: the camera looks south-east at the hipped garden front.
    return {'o': [s.ring(outline)], 'p': p, 'v': 138, 'g': mark}
