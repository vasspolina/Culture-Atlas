"""Lusaka Contemporary Art Centre (LuCAC), Makole Street, New Chamba Valley, Lusaka. Built over about three years
for the artist Victor Mutelekesha on a plot he bought in the early 2000s, and opened on 6 January 2023 with a gallery,
a library, a social room and an artist residency. The architect is not named in the sources found.

It is a white rendered house of two storeys, long and narrow, standing in a garden of big trees with a lawn and a
sunken drive in front of the north side. The east end is a block whose low gable faces the garden and stands a little
forward of the rest. The long middle range has a first-floor balcony. The west end is the glazed corner. The library
is on the ground floor behind floor-to-ceiling glass, with a balcony above it and a glazed upper room under a
mono-pitch roof with deep overhangs. Beyond the west end a flat pergola of reeds on a steel frame stands on two white
columns over a brick-paved terrace, with a round hole cut in its roof.

Located from the OpenStreetMap building way 1064192955, named Lusaka Contemporary Art Centre (2 levels, height 11) by a
local mapper in March 2023. The record's pin is that way's centroid. The building appears on the Google and Esri
satellite views as a pale roof about 25 by 9 m, with a darker roof over the east block. It lies about 5 m east of the
Microsoft footprint on those views (an imagery shift), and the footprint is kept, because the street map is OSM. One
photograph (Latitudes, October 2022) carries phone GPS about 240 m to the south-west, but nothing on the satellite view
there matches. The pin is taken to be right. The pergola and the west end are under trees on the satellite view and
cannot be checked from above.

Sources: photographs on Kunstkritikk (garden side from the north-west, January 2023), Latitudes (garden side at night;
view from the upper balcony over the pergola roof and its oculus) and C& / ArtDependence (the west end with the
pergola). Published: two storeys, the outline (Microsoft/OSM, about 25.1 by 7.0 m, the east block 8.3 m wide and 12.1 m
deep). Estimated from the photographs (doors about 2.2 m, storeys about 3.4 m): every height. Eaves about 6.9 m, the
middle ridge 7.8 m, the east gable 7.6 m, the upper room's roof from 7.6 m at the west end up to 9.0 m. The balcony slab
is at 3.6 m, the pergola roof at 3.9 m, and the pergola is about 8 by 6.5 m. The OSM height of 11 m is not borne out by
the photographs.

Frame: `along` runs east-south-east along the south wall (bearing 109) from its south-west corner; `out` runs
south-south-west (bearing 199), so the garden side to the north is at negative `out`.
"""

SW = (-15.3531844, 28.3667755)
BEARING = 109
# The mapped outline (way 1064192955), corners as [lon, lat].
MAPPED = [[28.3667755, -15.3531844], [28.3669962, -15.3532594], [28.3670337, -15.3531567], [28.3669609, -15.353132],
          [28.3669449, -15.3531757], [28.366797, -15.3531255], [28.3667755, -15.3531844]]


def draw(h):
    s = h.site(BEARING, *SW)
    part = h.part
    p = []
    pts = [s.of(c) for c in MAPPED[:-1]]
    L = round(pts[1][0], 1)          # south wall, about 25.1 m
    E = round(pts[4][0], 1)          # where the east block begins, about 16.8 m
    N = round(pts[5][1], 1)          # north wall of the range, about -7.0
    NE = round(pts[2][1], 1)         # north face of the east block, about -12.1
    W = 6.0                          # the glazed west end

    # The middle range: two storeys under a low gable running along it, with a first-floor balcony on the garden side.
    p.append(part(s.box(W, E, N, 0), 0, 7.8, 0.9, 'gabled'))
    p.append(part(s.box(9.0, 12.0, N - 1.3, N), 3.3, 3.6))
    p.append(part(s.box(9.0, 12.0, N - 1.3, N - 1.15), 3.6, 4.6))
    # The east block, standing forward into the garden, its low gable facing north.
    p.append(part(s.box(E, L, NE, 0), 0, 7.6, 0.9, 'gabled'))
    # The west end: library below, glazed upper room under a mono-pitch roof falling west, with deep overhangs.
    p.append(part(s.box(0, W, N, 0), 0, 7.4))
    p.append([[s.box(-0.8, W, N - 0.8, 0.5)], 7.4, 9.0, 1.4, 'skillion', (BEARING + 180) % 360, 0])
    # The library's glass front pushed a little toward the garden, and the balcony slab over it, railing on its edge.
    p.append(part(s.box(0.0, 5.0, N - 1.6, N), 0, 3.3))
    p.append(part(s.box(-2.2, 5.0, N - 1.8, -1.0), 3.3, 3.6))
    p.append(part(s.box(-2.2, -2.05, N - 1.8, -1.0), 3.6, 4.6))
    p.append(part(s.box(-2.2, 5.0, N - 1.8, N - 1.65), 3.6, 4.6))
    # The reed pergola beyond the west end, on two white columns, the round hole in its roof not drawn.
    for a, o in ((-2.8, -5.0), (-9.0, -1.0)):
        p.append(part(s.box(a - 0.25, a + 0.25, o - 0.25, o + 0.25), 0, 3.7))
    p.append(part(s.ring([(-10.0, -6.5), (-0.5, -6.5), (-0.5, -0.0), (-10.0, -0.0)]), 3.7, 3.95))

    outline = [(0, 0), (L, 0), (L, NE), (E, NE), (E, N), (5.0, N), (5.0, N - 1.6), (0, N - 1.6)]

    # Its mark: the garden side, the east gable at left, the long range with its balcony, the tall glazed corner and
    # the flat pergola on its column at right.
    mark = ['.......#...',
            '.#.....##..',
            '###.#####..',
            '#########..',
            '#.#.#.#.#..',
            '#########..',
            '#.#.#..####',
            '#########.#',
            '#.#.#.#.#.#',
            '#########.#']
    # Looking south-east across the lawn at the garden side and the glazed west end.
    return {'o': [s.ring(outline)], 'p': p, 'v': 150, 'g': mark}
