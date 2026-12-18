"""Kuona Artists Collective, Likoni Close, off Likoni Lane, Kilimani (Hurlingham side), Nairobi (Kuona Trust, founded
1995 at the National Museum of Kenya, on this site from about 2008; the artist-run Collective took over the same grounds
in December 2016 after the Trust closed).

No architect is recorded: the centre is a cluster of single-storey artists' studios, described in visitor and press
pieces as shipping containers and long metal sheds round a common yard. OpenStreetMap names the building at the pin
"Kuona Artists Collective" (way 376355489, addr:street Likoni Close), about 3 m from the record's pin, inside the walled
plot that runs south from Likoni Close past a front yard with a turning circle. The pin is on the building.

Sources: that OpenStreetMap outline, and the Esri World Imagery and Bing aerial views of the plot (no usable ground
photograph was found: Commons has none, and the press photographs could not be opened). From above the complex is about
34 by 15 m, turned about 8 degrees from east-west: a west range whose north half holds a rectangle of raised roof between
dark shadow lines (read here as a higher roof over the middle studios) and whose south half is one long corrugated roof
with its ridge running east-west; and an east block of about 12 by 11 m whose shadow falls on the west range, so it
stands a little higher. The OpenStreetMap outline has the same L-shaped plan but is turned about 4 degrees more and sits
1 to 3 m off the aerial view; the outline here is traced from the aerial view. Published: nothing about the buildings
beyond their being single-storey containers and sheds. Estimated: every dimension, read from the aerial views at about
0.3 m a pixel, and every height (container studios about 3 m, the long shed's ridge 4.5 m, the east block's ridge 5 m).

`along` runs about east (bearing 82) along the range, from its west end (along = -15.5) to the east block's east wall
(along = 18.4); `out` runs about south, from the north wall that faces the front yard (out = -10) to the long shed's
south wall (out = 4.5).
"""

OUTLINE = [(-13.5, -9.9), (5.8, -10.0), (5.8, -9.6), (18.4, -9.6), (18.0, 1.6), (5.4, 1.6), (5.4, 4.6),
           (-15.5, 4.4), (-15.5, -4.0), (-13.5, -4.0)]


def draw(h):
    s = h.site(82)
    part = h.part
    p = []
    # West range, north half: a row of container studios facing the front yard, with a higher roof over the middle.
    p.append(part(s.box(-13.5, 5.8, -9.9, -4.0), 0, 3.0))
    p.append(part(s.box(-8.5, 0.9, -9.3, -6.1), 0, 3.6))
    # West range, south half: the long corrugated shed, ridge east-west.
    p.append(part(s.box(-15.5, 5.4, -4.0, 4.5), 0, 4.5, 1.5, 'gabled'))
    # The east block, a little higher (its shadow falls on the west range).
    p.append(part(s.box(5.8, 18.2, -9.6, 1.6), 0, 5.0, 1.6, 'gabled'))
    # Its mark: a low studio shed under a pitched roof, with its row of studio doors.
    mark = ['...........',
            '...........',
            '.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Looking about south from the front yard off Likoni Close, at the studios' north fronts.
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 172, 'g': mark}
