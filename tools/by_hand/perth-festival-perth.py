"""Perth Festival: Tuart House, 3 Crawley Avenue, Crawley, on the University of Western Australia's campus, the
festival's offices and box office (the festival's own booking pages and access guide; UWA's Park Avenue masterplan
page names the Perth Festival team among the site's users).

Tuart House was built in 1934 by A. T. Brine & Sons as the residence of UWA's vice-chancellors, designed by Summerhayes,
Baxter Cox, Inter-War Georgian Revival in common brick under a terracotta tile roof, with a mosaic naming the house over
the north entrance porch; lightweight additions of 1963-64 (the Heritage Council's inHerit record, place 03546).

Sources: OpenStreetMap's outline of Tuart House (way 672209374), which fits the Esri aerial view (about 0.25 m a
pixel): a hipped tile roof over the main house at the east and a white flat roof over the addition at the west, two
chimneys on the tile roof. Photographs on StudentVIP's UWA map page: the garden (south) front, red brick, two storeys
of sash windows under the hipped roof, the lower glazed addition at its left; and the north entrance porch, a flat-
topped brick porch with the mosaic, in front of a two-storey wall. Published: date, architects, materials. Estimated:
every height (eaves 6.8 m and ridge 9.8 m from the two-storey front in the photograph, the addition 5 m, chimneys 1 m
over the ridge, the porch 3.4 m), and the porch's place along the north wall, which the photograph does not fix.
Plan sizes are OpenStreetMap's (main house about 22 by 12.5 m, addition about 13 by 21 m).

The record's pin (-31.9736, 115.8236) lies about 90 m north-east of the house, among the flats on Crawley Avenue; the
house is at about -31.97422, 115.82310.

`along` runs east-north-east (bearing 64.5) along the garden front, from the addition's south-west corner (along = 0) to
the house's east end (along = 34.8); `out` runs south-south-east, square to it, from the north wall (out = -12.5, and
-21 for the addition) to the garden front (out = 0).
"""

LAT, LON = -31.9743458, 115.8230110     # the south-west corner of the addition (OpenStreetMap node)

# OpenStreetMap's outline of Tuart House, [lon, lat].
OUTLINE = [[115.8230110, -31.9743458], [115.8233434, -31.9742103], [115.8232868, -31.9741105],
           [115.8230763, -31.9741903], [115.8230413, -31.9741249], [115.8229159, -31.9741703],
           [115.8229588, -31.9742570], [115.8230110, -31.9743458]]


def draw(h):
    s = h.site(64.5, LAT, LON)
    part = h.part
    p = []

    # The 1963-64 addition at the west end, white flat roof (the outline's western leg).
    p.append(part(s.ring([(0, 0), (13, 0), (13, -12.9), (13.1, -20.8), (0.2, -21.4), (-0.2, -11)]), 0, 5.0))
    # The 1934 house: two storeys of red brick under a hipped terracotta tile roof.
    p.append(part(s.box(13, 34.8, -12.4, 0), 0, 9.8, 3.0, 'hipped'))
    # Its two chimneys, where the aerial view shows them.
    p.append(part(s.box(29.4, 30.6, -5.7, -4.5), 6.8, 10.8))
    p.append(part(s.box(15.7, 16.9, -12.0, -10.8), 6.8, 10.6))
    # The north entrance porch with the mosaic, flat-topped brick.
    p.append(part(s.box(25.5, 29.5, -15.0, -12.4), 0, 3.4))

    # Its mark: the two-storey garden front under the hipped roof and a chimney, the low addition at its left.
    mark = ['........#..',
            '....######.',
            '...########',
            '...#.#.#.##',
            '...########',
            '###########',
            '#.##.#.#.##',
            '###########']
    # Looking north-north-west, from the garden, at the south front.
    return {'o': [OUTLINE], 'p': p, 'v': 334, 'g': mark}
