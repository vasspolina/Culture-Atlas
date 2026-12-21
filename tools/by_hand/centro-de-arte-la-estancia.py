"""Centro de Arte La Estancia, Avenida Santa Ana, La Floresta, Caracas: the house of the Hacienda La Floresta.

A one-storey coffee-estate house of the late 18th century (the estate dated to 1768 or 1783, sources differ), restored
for PDVSA under Ramón Paolini from 1988 as an arts centre: tiled ranges with white pillared corridors round patios,
and one taller brick-gabled hall. Sources: Esri World Imagery at zoom 19 (the roofs and patios, read off in metres);
the house as OpenStreetMap outlines it (way 341470587, "building=house", inside the arts-centre area way 987392585), which
the imagery matches; Wikimedia Commons photographs in Category:Centro de Arte La Estancia ("Vista PDVSA.JPG": the
brick gable over its corridor, with the Ávila behind it, so that front faces south; "Fachada Centro de Arte La
Estancia.JPG", "PDVSA La Estancia.JPG": the corridors and patios); the Guía de Zonas de Caracas entry. No dimensions
are published: every plan figure is read off the imagery and every height is estimated from the photographs (pillared
corridors about 3.5 m to the eaves, the tiled ranges about 4.5 m to the ridge, the brick hall about 8 m). The white
marquees on the north-east patio are tents and are left out.

`along` runs east (bearing 85, square to the brick hall's ridge); `out` runs south. The frame's origin is 10.49470 N,
66.84670 W. The house runs from along -41 to 30 and from out -42 (the north wing) to 32.
"""


def draw(h):
    s = h.site(85, 10.49470, -66.84670)
    part = h.part
    p = []
    # The brick-gabled hall: its ridge runs north-south and its gable end faces the south patio and lawn.
    p.append(part(s.box(1, 13, -11, 14), 0, 8.0, 3.6, 'gabled'))
    # The pillared corridor across its south front, run on west along the south range.
    p.append(part(s.box(-2, 16, 14, 19), 0, 3.6, 1.0, 'hipped'))
    # The long tiled north wing.
    p.append(part(s.box(1.5, 9.5, -41, -12), 0, 5.4, 2.2, 'gabled'))
    # The west house round its patio: north, west and south ranges and the narrow range between the two patios.
    p.append(part(s.box(-33, -14, -12, -2), 0, 4.6, 1.8, 'hipped'))
    p.append(part(s.box(-40, -31, -2, 24), 0, 4.6, 1.8, 'hipped'))
    p.append(part(s.box(-31, -2, 14, 22), 0, 4.6, 1.8, 'hipped'))
    p.append(part(s.box(-14, -9, -5, 14), 0, 4.2, 1.4, 'hipped'))
    # A low flat-roofed room inside the west patio.
    p.append(part(s.box(-18, -12, 2, 11), 0, 3.2))
    # The ground the house covers, as OpenStreetMap outlines it.
    ring = [(-14.2, 19.4), (-13.8, 31.6), (-41.4, 32.4), (-41.3, 3.8), (-33.7, 4.1), (-33.0, -15.7), (2.7, -14.4),
            (3.7, -42.3), (30.2, -41.3), (30.2, -37.6), (30.0, 19.8)]
    # Its mark: the brick gable with its louvre over the pillared corridor.
    mark = ['.....#.....',
            '....###....',
            '...##.##...',
            '..##...##..',
            '.#########.',
            '###########',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '###########']
    # Seen from the south patio, as in the photographs: the camera looks north, square to the hall's gable.
    return {'o': [s.ring(ring)], 'p': p, 'v': 355, 'g': mark}
