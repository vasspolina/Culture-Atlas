"""Julia Stoschek Foundation (JSC Berlin), Leipziger Straße 60 at the corner of Jerusalemer Straße, Berlin-Mitte: the
former Czechoslovak cultural centre, a listed 1960s podium under the east end of one of the slabs of the Leipziger
Straße ensemble (1969 onwards); converted by Meyer-Grohbrügge for the collection, 2016, about 3,000 m2 on three levels.

Sources: OpenStreetMap (the 13-level slab, way 24248043, and the 3-level wing behind it on Jerusalemer Straße, way
315255118); Esri World Imagery; two Wikimedia Commons photographs, "Mitte Leipziger Straße Julia Stoschek.jpg" (from the
corner of Jerusalemer Straße, looking north-west) and "Berlin-Mitte, Julia Stoschek Foundation aan de Leipziger Strasse
IMG 3015 2024-06-09 13.40.jpg" (from across Leipziger Straße). Published: three storeys, 1960s, 3,000 m2. Estimated from
the photographs: the podium 10.5 m (a ground floor set back behind columns, then a tall upper band), a recessed open
storey above it, and nine storeys of the slab to about 40 m (thirteen levels in all, as OpenStreetMap counts them).
The podium's front stands about 2 m proud of the slab (photographs and the aerial view); the plan otherwise follows
OpenStreetMap. Only the slab's east section, the one over the collection, is drawn: the residential slab runs on about
80 m to the west behind a stair tower, and that is not the collection's building.

`along` runs east along Leipziger Straße from the slab's west joint (-28.4) to its east end (0); the podium reaches on
to Jerusalemer Straße at 3.7. `out` runs south, towards Leipziger Straße: the slab's south face is at 0, its north face
at -16.3, and the podium's wing runs north along Jerusalemer Straße to -38.
"""


def draw(h):
    s = h.site(84.3, 52.5112, 13.396483)
    part = h.part
    p = []
    # The podium under the slab: a ground floor set back behind columns, then the tall upper band.
    p.append(part(s.box(-27.6, 2.4, -15.5, 0.8), 0, 4.2))
    p.append(part(s.box(-28.4, 3.7, -16.3, 2.0), 4.2, 10.5))
    # The wing behind the slab along Jerusalemer Straße, at the same two heights.
    p.append(part(s.box(-23.3, 2.4, -38.0, -15.5), 0, 4.2))
    p.append(part(s.box(-23.3, 3.7, -38.0, -16.3), 4.2, 10.5))
    # The slab over the collection: an open, recessed storey on the podium roof, then nine storeys.
    p.append(part(s.box(-27.6, -1.0, -15.5, -0.8), 10.5, 13.5))
    p.append(part(s.box(-28.4, 0, -16.3, 0), 13.5, 40.0))
    # The lift housing on its roof.
    p.append(part(s.box(-17.0, -12.8, -11.0, -8.4), 40.0, 42.5))
    o = s.ring([(-28.4, 2.0), (3.7, 2.0), (3.7, -38.0), (-23.3, -38.0), (-23.3, -16.3), (-28.4, -16.3)])
    # Its mark: the slab standing on the wide podium with its band and set-back ground floor.
    mark = ['...######..',
            '...#.#.#.#.',
            '...######..',
            '...#.#.#.#.',
            '...######..',
            '...#.#.#.#.',
            '...######..',
            '....####...',
            '###########',
            '###########',
            '.#.#.#.#.#.']
    # Seen from the corner of Jerusalemer Straße, as in the photograph: the camera looks north-west.
    return {'o': [o], 'p': p, 'v': 315, 'g': mark}
