"""Auckland Art Gallery Toi o Tamaki, corner of Kitchener and Wellesley Streets, Auckland (Grainger and D'Ebro,
1887, built as art gallery, library and council offices; East Gallery 1916; extension and restoration by FJMT with
Archimedia, opened September 2011).

The record stands for the whole gallery: the 1887 French Renaissance range along Kitchener Street with its six-storey
clock tower and ogee-roofed corner turret at the Wellesley Street corner, the former library reading room (the
Wellesley Wing) running up Wellesley Street East to a round end, and the 2011 extension to the north and east, whose
tree-like kauri-lined canopies stand over the entrance forecourt on Kitchener Street and over the north atrium.

Sources: OpenStreetMap way 154430110 (the outline, tagged with both architects) and its building parts, ways
1177535820 to 1177535834 and 699134666, which map the heritage roofs, the tower and the extension's blocks with heights;
the forecourt canopy is mapped as building=roof, way 563557511, 11.5 m. Photographs seen: architecturenow.co.nz's
set for the 2011 addition (the forecourt from Kitchener Street looking east, the heritage range at the right; the
north canopies over the steps to Albert Park) and its site plan. Published: storey counts (three storeys and attic,
six-storey clock tower: Heritage New Zealand list no. 92), and that the canopies cover about 2000 m2. Every height is
OpenStreetMap's (tower 34 m with a 3.5 m domed cap; pavilion roofs 19.5 to 21.5 m; extension blocks 15 to 20 m),
except these estimates: the Wellesley Wing's round end and the gabled range behind the tower, 16.5 m like the wing;
the forecourt canopy's leaves, 10 to 11.8 m, on slender timber columns, reaching from the heritage range's north end
to beyond the north wall; the upper canopy over the atrium, 18.8 to 20 m, overhanging the glass front by 4 m and stopping short of the north pavilion's roof. The
canopies are drawn as flat leaves with a smaller belly under each, for their folded undersides.

Frames: the mapped parts are kept as metres east (first) and north (second) of the pin, placed with h.site(0)
(`along` north, `out` east). The canopies use h.site(19): `along` runs north-north-east with Kitchener Street,
`out` runs east-south-east into the building; the street's centreline is at out = 6, the building line at out = 14
to 17, the atrium's glass front at out = 26. The pin (rounded to three decimals) lies in Kitchener Street, about
15 m west of the forecourt.
"""

# Metres (east, north) of the pin, from the OpenStreetMap ways named.
OSM = {
    'outline': [(31.1, -81.4), (25.2, -75.3), (26.4, -74.1), (18.8, -66.4), (15.1, -62.6), (14.2, -63.5), (8.1, -57.4), (10.3, -55.5), (7.8, -53.7), (9.4, -50.6), (9.9, -49.0), (7.7, -50.1), (4.2, -49.1), (3.1, -46.8), (4.3, -43.2), (1.5, -42.4), (4.2, -33.4), (7.6, -34.4), (10.5, -24.7), (8.5, -24.1), (10.6, -17.4), (12.5, -18.0), (15.3, -8.9), (12.5, -8.0), (15.0, 0.1), (17.8, -0.7), (25.0, -2.9), (26.8, -3.5), (28.5, 2.0), (30.0, 6.9), (31.4, 11.0), (34.1, 20.0), (53.5, 14.0), (52.7, 11.3), (64.4, 7.6), (61.0, -2.8), (64.8, -4.0), (47.5, -59.3), (45.0, -58.5), (39.8, -56.9), (33.7, -63.0), (35.7, -65.0), (37.9, -67.3), (41.6, -71.1), (40.5, -72.2), (41.1, -73.2), (41.5, -74.5), (41.5, -76.2), (41.1, -78.2), (39.9, -79.9), (37.8, -80.9), (34.8, -80.8), (32.8, -79.7)],
    # the low block that ties old and new together, behind the heritage range
    'base': [(47.5, -59.3), (45.0, -58.5), (39.8, -56.9), (33.7, -63.0), (24.3, -53.5), (21.6, -56.2), (10.3, -55.5), (7.8, -53.7), (9.4, -50.6), (9.9, -49.0), (11.0, -40.2), (20.9, -7.6), (26.8, -3.5), (28.5, 2.0), (30.0, 6.9), (61.0, -2.8), (64.8, -4.0)],
    'east_gallery': [(14.5, -42.8), (33.9, -48.9), (45.1, -12.9), (25.7, -6.8)],
    'east_range': [(34.7, -50.3), (43.6, -22.1), (49.3, -23.9), (40.5, -52.1)],
    'atrium': [(45.1, -12.9), (52.7, 11.3), (53.5, 14.0), (34.1, 20.0), (30.0, 6.9), (28.5, 2.0), (26.8, -3.5), (25.7, -6.8)],
    'north_east': [(42.6, -20.8), (45.1, -12.9), (52.7, 11.3), (64.3, 7.7), (61.0, -2.8), (54.2, -24.5)],
    'kitchener_range': [(14.5, -42.8), (5.8, -40.3), (7.6, -34.4), (10.5, -24.7), (12.5, -18.0), (15.3, -8.9), (17.8, -0.7), (25.0, -2.9), (26.8, -3.5), (25.7, -6.8)],
    'pavilion_n': [(15.0, 0.1), (17.8, -0.7), (25.0, -2.9), (22.5, -11.1), (15.3, -8.9), (12.5, -8.0)],
    'pavilion_m': [(10.6, -17.4), (8.5, -24.1), (10.5, -24.7), (17.8, -26.9), (19.9, -20.2), (12.5, -18.0)],
    'pavilion_s': [(4.2, -33.4), (7.6, -34.4), (16.0, -37.0), (13.3, -45.9), (4.3, -43.2), (1.5, -42.4)],
    'behind_tower': [(21.7, -46.7), (11.5, -43.6), (9.4, -50.6), (19.6, -53.7)],
    'pavilion_corner': [(8.1, -57.4), (10.3, -55.5), (15.5, -50.1), (21.6, -56.2), (15.1, -62.6), (14.2, -63.5)],
    'turret': [(7.8, -53.7), (8.1, -52.2), (9.0, -51.2), (10.4, -51.1), (11.5, -51.7), (12.1, -52.8), (12.0, -54.0), (11.2, -55.0), (9.8, -55.4), (8.5, -54.8)],
    'clock_tower': [(6.4, -42.2), (10.1, -43.3), (11.2, -45.7), (9.9, -49.0), (7.7, -50.1), (4.2, -49.1), (3.1, -46.8), (4.3, -43.2)],
    'wellesley_wing': [(26.4, -74.1), (28.6, -76.4), (37.9, -67.3), (35.7, -65.0), (33.7, -63.0), (24.3, -53.5), (22.1, -51.2), (12.9, -60.3), (15.1, -62.6), (18.8, -66.4)],
    'wing_end': [(35.7, -65.0), (26.4, -74.1), (25.2, -75.3), (31.1, -81.4), (32.8, -79.7), (40.5, -72.2), (41.6, -71.1), (37.9, -67.3)],
    'wing_apse': [(34.8, -80.8), (32.8, -79.7), (32.7, -79.4), (35.1, -74.2), (39.5, -71.9), (40.5, -72.2), (41.1, -73.2), (41.5, -74.5), (41.5, -76.2), (41.1, -78.2), (39.9, -79.9), (37.8, -80.9)],
}

# name: (base, top, roof height, roof shape)
HEIGHTS = {
    'base': (0, 15.0, 0, ''),
    'east_gallery': (0, 20.0, 0, ''),
    'east_range': (0, 17.0, 0, ''),
    'atrium': (0, 18.8, 0, ''),          # mapped 20 m with its canopy; the canopy is drawn on top
    'north_east': (0, 17.0, 0, ''),
    'kitchener_range': (0, 17.5, 7.5, 'gabled'),
    'pavilion_n': (0, 19.5, 7.5, 'hipped'),
    'pavilion_m': (0, 20.5, 7.5, 'hipped'),
    'pavilion_s': (0, 21.5, 7.5, 'hipped'),
    'behind_tower': (0, 16.5, 4.0, 'gabled'),   # height estimated
    'pavilion_corner': (0, 21.5, 7.5, 'hipped'),
    'turret': (0, 17.0, 2.8, 'dome'),
    'clock_tower': (0, 34.0, 3.5, 'dome'),
    'wellesley_wing': (0, 16.5, 4.0, 'gabled'),
    'wing_end': (0, 18.5, 7.5, 'hipped'),
    'wing_apse': (0, 16.5, 3.2, 'dome'),        # height estimated
}

# Canopy leaves in h.site(19): (along0, along1, out0, out1, top).
LOWER = [(6, 15.5, 14, 27, 11.5), (15.5, 25, 13.5, 27, 11.8), (25, 34, 14, 27.5, 11.4), (34, 43.5, 14.5, 26, 11.7)]
UPPER = [(5.5, 12, 22, 47, 19.8), (12, 19, 22, 47, 20.0), (19, 26, 22, 47, 19.7), (26, 32.5, 23, 47, 20.0)]


def draw(h):
    en = h.site(0)
    s = h.site(19)
    part = h.part

    def ring(name):
        return en.ring([(n, e) for e, n in OSM[name]])

    p = [part(ring(k), *v) for k, v in HEIGHTS.items()]
    for leaves, depth in ((LOWER, 0.7), (UPPER, 0.6)):
        for a0, a1, o0, o1, top in leaves:
            p.append(part(s.box(a0, a1, o0, o1), top - depth, top))
            # the belly of the folded leaf
            p.append(part(s.box(a0 + 2.5, a1 - 2.5, o0 + 3, o1 - 3), top - depth - 0.8, top - depth))
    # slender timber columns under the forecourt canopy, one per leaf
    for a in (10.5, 20, 29.5, 39):
        p.append(part(s.box(a - 0.35, a + 0.35, 20.15, 20.85), 0, 10.0))
    # Its mark: the canopy's leaves on their columns at the left, the heritage range and clock tower at the right.
    mark = ['.........#.',
            '....####.#.',
            '.....##.###',
            '#######.###',
            '.#.#.#..###',
            '..#..#..###',
            '..#..#..###',
            '..#..#..###',
            '###########']
    # From Kitchener Street, looking east-south-east into the forecourt, the heritage range on the right.
    return {'o': [ring('outline')], 'p': p, 'v': 105, 'g': mark}
