"""Clark Art Institute, 225 South Street, Williamstown, Massachusetts: the Museum Building (Daniel D. Perry, 1952 to
1955, white Danby marble, renovated by Selldorf Architects 2014), the Clark Center (Tadao Ando, opened 4 July 2014,
red granite, concrete and glass) with the glass Museum Pavilion that joins it to the Museum Building's west end, and the
Manton Research Center (Pietro Belluschi with The Architects Collaborative, 1973, red granite, renovated by Selldorf
2016), joined to the Museum Building's south side by the Francis Oakley bridge. The Lunder Center at Stone Hill (Ando,
2008) stands on the hill about 300 m to the south-west and is not drawn.

The record's pin (42.70496, -73.21689) is in the meadow about 410 m south-west of the Museum Building, so the model
stands at the buildings' own place, about 42.7078, -73.2137 (Wikipedia gives 42.7078, -73.2137).

Sources: OpenStreetMap ways 294902364 "Clark Art Museum Building", 479388960 "Clark Center" (with the diagonal glass
link to the museum), 294902721 "Francis Oakley Bridge", 294901593 "Manton Research Center", and the reflecting pools
1207842481/2, laid over the Esri World Imagery aerial (taken while the pools were being built, about 2014): the museum
and Clark Center outlines fit it to 1 to 3 m, the Manton outline leaves out its north-west corner, so the Manton's parts
are traced from the aerial. Selldorf Architects' ground-floor plan of the Museum Building (portico of four columns in
antis on the east, two top-lit galleries down the middle, a wing on each side, the glass pavilion on the west) gives
the inner divisions. Photographs seen: Selldorf's east front across the lawn (pedimented front with the portico) and
its view from the west meadow (Clark Center, walls, pools, museum, Manton), Wikimedia Commons "Clark Art Institute
View From Stone Hill", and Mary Ann Sullivan's 2014 photographs of the Clark Center and pools (Bluffton University).
Published: Clark Center 42,600 sq ft, one storey above grade on the pool side; Manton four storeys, 107,460 sq ft; the
pools about 1 acre. Estimated: every height. The Museum Building's from the east-front photograph, scaled by its
27.8 m front (plan and OpenStreetMap agree): parapet 7 m above the lawn, the pediment, which closes the raised middle
range 8.5 m behind the front wall, from 9.4 m to 12.4 m; side wings 5.5 m. Clark Center 6.5 m (people against its
glass). Manton 15 m for its south-west block and 10.5 to 11 m elsewhere, from the aerial's shadows (scaled by the
museum's wing) and the photograph from the west, where the south block shows one storey more.

Frame: h.site(92.5, 42.70782, -73.21368), the middle of the Museum Building: `along` runs east, with the long axis of
all three buildings (about 2.5 degrees south of east), `out` runs south, in metres.
"""

LAT, LON, BEARING = 42.70782, -73.21368, 92.5

# (along0, along1, out0, out1, base, top, roof, shape)
MUSEUM = [
    (-23.0, 37.5, -11.8, 16.8, 0, 7.0, 0, ''),          # main block: marble walls to the parapet
    (-21.0, 29.0, -6.5, 10.0, 7.0, 12.4, 3.0, 'gabled'),  # raised middle range over the top-lit galleries, pediment east
    (29.0, 39.5, -3.0, 7.0, 0, 7.4, 0, ''),             # entrance hall and portico, four columns in antis
    (39.5, 41.5, -4.0, 10.0, 0, 1.2, 0, ''),            # portico steps
    (-12.0, 16.4, -19.1, -11.8, 0, 5.5, 0, ''),         # north wing
    (-12.0, 8.1, 16.8, 24.1, 0, 5.5, 0, ''),            # south wing
    (-34.0, -23.0, -11.8, 16.6, 0, 5.0, 0, ''),         # Ando's glass Museum Pavilion, the west entrance
    (-0.1, 6.5, 24.1, 39.1, 0, 5.0, 0, ''),             # Francis Oakley bridge to the Manton
]
MANTON = [
    (-44.0, -2.5, 37.0, 50.5, 0, 10.5, 0, ''),          # north-west block
    (-43.5, -30.5, 50.5, 61.0, 0, 7.0, 0, ''),          # low west corner
    (-31.3, -17.0, 53.3, 76.1, 0, 15.0, 0, ''),         # south-west block, four storeys (north arm)
    (-40.0, -4.0, 76.1, 90.5, 0, 15.0, 0, ''),          # south-west block, south range
    (-17.0, -3.0, 61.5, 75.6, 0, 13.5, 2.5, 'pyramidal'),  # top-lit reading room under the glass pyramid
    (-17.0, 11.8, 50.5, 61.5, 0, 11.0, 0, ''),          # north range
    (-3.0, 11.5, 61.5, 90.4, 0, 11.0, 0, ''),           # east range
    (11.5, 16.7, 50.0, 84.6, 0, 8.0, 0, ''),            # lower east edge
    (-3.4, 7.4, 39.1, 50.5, 0, 9.0, 0, ''),             # stair and entrance at the bridge
    (-25.7, -4.4, 94.9, 99.3, 0, 4.0, 0, ''),           # low south strip
]
CLARK_CENTER = [
    (-150.6, -68.6, -40.9, -25.5, 0, 6.5, 0, ''),       # Clark Center: glass to the pools, roof slab over
    (-145.0, -143.4, -25.5, 23.5, 0, 3.0, 0, ''),       # red granite wall at the pools' west end
    (-145.0, -120.0, 22.4, 24.0, 0, 3.0, 0, ''),        # its return along the upper pool
]
# The diagonal glass link from the Clark Center's east end to the Museum Pavilion (OpenStreetMap 479388960).
LINK = [(-72.0, -25.4), (-34.0, -2.9), (-34.0, -6.4), (-68.5, -26.4)]


def draw(h):
    s = h.site(BEARING, LAT, LON)
    part = h.part
    p = []
    for a0, a1, o0, o1, base, top, roof, shape in MUSEUM + MANTON + CLARK_CENTER:
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))
    p.append(part(s.ring(LINK), 0, 4.0))
    o = [
        # Museum Building with its pavilion (OpenStreetMap 294902364) and the bridge
        s.ring([(16.3, -19.1), (-12.1, -19.0), (-12.0, -11.8), (-34.0, -11.8), (-33.9, 16.6), (-12.0, 16.5),
                (-12.0, 24.1), (-0.1, 24.1), (-0.1, 39.1), (6.5, 39.1), (6.5, 24.1), (8.1, 24.1), (8.1, 16.9),
                (37.5, 16.8), (37.5, 10.0), (41.5, 10.0), (41.5, -4.0), (37.5, -4.0), (37.5, -11.7), (16.4, -11.6)]),
        # Manton Research Center, from the aerial
        s.ring([(-44.0, 37.0), (-3.4, 37.0), (-3.4, 39.1), (7.4, 39.1), (7.4, 50.0), (16.7, 50.0), (16.7, 84.6),
                (11.5, 84.6), (11.5, 90.5), (-40.0, 90.5), (-40.0, 76.1), (-31.3, 76.1), (-31.3, 61.0),
                (-43.5, 61.0), (-43.5, 50.5), (-44.0, 50.5)]),
        s.box(-25.7, -4.4, 94.9, 99.3),
        # Clark Center and the link
        s.box(-150.6, -68.6, -40.9, -25.5),
        s.ring(LINK),
    ]
    # Its mark: the Museum Building's east front, the pediment over the portico of four columns.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    # Looking west at the east front across the lawn, as the Museum Building is known.
    return {'o': o, 'p': p, 'v': 272.5, 'g': mark}
