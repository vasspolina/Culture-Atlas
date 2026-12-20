"""Tainan Art Museum, Building 1, 37 Nanmen Road (the former Tainan Police Station, Umezawa Sutejiro, 1931; restored
and extended by Chao Yung Shih with Shigeru Ban Architects, opened 2019).

The record's pin stands about 80 m east of this building, across a lane among houses; Building 1 is the museum
block nearest it. Building 2 (Shigeru Ban's pentagonal canopy on Zhongyi Road, since 2026 the National Museum of
Modern Art Tainan) stands some 400 m to the west on another block, outside this drawing's area, and is not drawn.

Sources: OpenStreetMap's multipolygon for Building 1 (relation 7943589: the outer ring and its inner rings, the banyan
court and a curved slot along the glass link); Esri aerial imagery of the block; photographs on Wikimedia Commons
("Tainan Art Museum Building 1.jpg", "Former Tainan Police Department 2018-02.jpg", "Building 1 of Tainan Art
Museum.jpg", "Outside of F2, Building 1, Tainan Art Museum.jpg", "Courtyard, Building 1, Tainan Art Museum.jpg").
They show the Art Deco police station as two-storey brick wings along Nanmen Road and Youai Street meeting at a
chamfered corner with a two-storey portico and, above it, a three-storey drum; the far parts of the wings and a rear
range under hipped tiled roofs; a court with a large banyan; a glass link with white trusses; and two tall,
windowless stone-clad new blocks behind, to the north and to the east, with solar panels on their roofs.
Published: architect, date, three floors. Estimated from the photographs: the wings 10.5 m to the parapet, the drum
to 15 m, the tiled ranges to 11-12 m, the new blocks 18 m (north) and 22 m (east), the glass link 7 m.

Coordinates are metres east (e) and north (n) of 22.9912 N, 120.2052 E; Nanmen Road runs along the west side, Youai
Street along the south; the drum stands on their corner, at the southwest.
"""


def draw(h):
    s = h.site(0, 22.9912, 120.2052)       # along = north, out = east

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])
    part = h.part
    p = []
    # The police station's wing along Nanmen Road: flat-roofed near the corner, then under a hipped tiled roof.
    p.append(part(ring([(-20.1, -22.6), (-17.7, -1.1), (-5.6, -2.5), (-7.4, -20.0)]), 0, 10.5))
    p.append(part(ring([(-17.7, -1.1), (-16.0, -1.3), (-14.2, 14.0), (-16.1, 14.2), (-15.2, 22.0), (-4.0, 20.8), (-5.6, -2.5)]), 0, 12.0, 2.5, 'hipped'))
    # The wing along Youai Street, the same: flat near the corner, then tiled; the rear range behind it.
    p.append(part(ring([(-14.0, -27.6), (8.0, -22.2), (5.2, -10.6), (-7.4, -15.0)]), 0, 10.5))
    p.append(part(ring([(8.0, -22.2), (29.5, -16.6), (31.0, -6.0), (17.5, -5.9), (5.2, -10.6)]), 0, 11.5, 2.5, 'hipped'))
    p.append(part(ring([(17.5, -5.9), (31.0, -6.0), (28.5, 2.5), (16.5, -2.2)]), 0, 11.0, 2.5, 'hipped'))
    # The corner: the chamfered portico block, its shoulders, and the drum set back above it.
    p.append(part(ring([(-20.1, -22.6), (-14.0, -27.6), (-6.0, -25.6), (-7.4, -15.0), (-18.6, -13.8)]), 0, 11.5))
    p.append(part(s.circle(-20.0, -13.6, 4.8), 11.5, 14.4))
    p.append(part(s.circle(-20.0, -13.6, 5.2), 14.4, 15.0))
    p.append(part(s.circle(-20.0, -13.6, 2.4, 16), 15.0, 15.8))
    # The new blocks behind: stone-clad boxes, north and east, and the low glass link along the court.
    p.append(part(ring([(-14.9, 24.7), (-12.5, 48.4), (24.3, 45.0), (32.1, 42.1), (30.0, 29.8), (26.3, 24.0), (-2.4, 27.1)]), 0, 18.0))
    p.append(part(ring([(34.5, -15.3), (52.0, -11.7), (53.8, -9.8), (44.9, 24.0), (43.2, 23.6), (41.5, 28.9), (31.6, 26.9),
                        (26.3, 24.0), (28.5, 2.5), (31.0, -6.0)]), 0, 22.0))
    p.append(part(ring([(-4.0, 20.8), (-2.4, 27.1), (16.1, 25.6), (26.3, 24.0), (28.5, 2.5), (25.0, 7.4), (7.8, 21.5)]), 0, 7.0))
    # The ground it covers: OpenStreetMap's outer ring.
    outline = [(34.5, -15.3), (52.0, -11.7), (53.8, -9.8), (44.9, 24.0), (43.2, 23.6), (41.5, 28.9), (31.6, 26.9), (30.0, 29.8),
               (32.1, 42.1), (28.3, 42.5), (24.1, 42.8), (24.3, 45.0), (-12.5, 48.4), (-14.9, 24.7), (-16.1, 14.2), (-14.2, 14.0),
               (-16.0, -1.3), (-17.7, -1.1), (-20.1, -22.6), (-14.0, -27.6), (-3.5, -25.0), (29.5, -16.6)]
    # Its mark: the corner seen from the crossing, the drum and its loggia over the portico, the two wings either side.
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '..#.#.#.#..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '####...####',
            '###########']
    # The camera looks northeast from the corner of Nanmen Road and Youai Street, at the drum.
    return {'o': [ring(outline)], 'p': p, 'v': 40, 'g': mark}
