"""Museo Nacional Thyssen-Bornemisza, Paseo del Prado 8, Madrid: the Palacio de Villahermosa (Antonio López Aguado,
1805-1806; gutted and rebuilt inside by Rafael Moneo, 1989-1992) and the extension on the former Goyeneche houses
behind it (BOPBAA: Baquero, Pla, Brufau, opened 2004).

There is no mapped building: OpenStreetMap maps the museum only as a site multipolygon (relation 1869336) that takes in
the palace, the garden and the extension. Positions are taken from that site's corners where they meet the buildings,
and the rest from Esri World Imagery at zoom 19 (whose image sits about 4 m north of the OSM corners; corrected here).
Photographs: Wikimedia Commons "Museo Thyssen-Bornemisza (Madrid) 07.jpg" (the palace from the corner of the Carrera
de San Jerónimo and the Paseo del Prado: three storeys of brick and granite under a low hipped roof), "... 02.jpg"
(the extension from the garden terrace: a white wall with a glazed top storey and a taller white block with a glass
box on top), "... 05.jpg" (the central hall). Published: three storeys (Spanish Wikipedia). Estimated: every height
(palace cornice 17 m, ridge 20 m; Moneo's lanterns and the hall roof to 19.5 m; extension 18 m with a glazed storey
to 22.5 m, its garden block 22.5 m and the glass box 27 m) and the plan, measured on the aerial view: the palace a
trapezoid 79 m along the Paseo, 42 m deep, its garden front skewed; wings 8 to 10 m deep round a covered interior of
a long central hall and a row of five lanterns on its east side.

`along` runs north up the Paseo del Prado along the palace's east front, from its corner on the Carrera de San
Jerónimo (OSM site corner); `out` runs east, so the building lies at negative out: the Paseo front at out = 0, the
party wall at out = -42, the extension's Marqués de Cubas side at out = -86.
"""


def draw(h):
    s = h.site(11.7, 40.4156180, -3.6948284)
    part = h.part
    p = []
    # The palace's four edges: the Paseo front (out 0), the Carrera de San Jerónimo front, skewed (along 0 at the
    # Paseo to 6.9 at the party wall), the garden front, skewed the other way (78.5 to 70.5), the party wall at -42.
    def south(o):
        return -o * 6.9 / 42
    def north(o):
        return 78.5 + o * 8.0 / 43.5
    def quad(o0, o1, a0, a1):
        """A piece of the palace between two outs, from along a0 to a1 measured off the south and north fronts."""
        return s.ring([(south(o1) + a0, o1), (north(o1) - a1, o1), (north(o0) - a1, o0), (south(o0) + a0, o0)])
    # The ranges under hipped tile roofs: the Paseo front, the San Jerónimo front, the garden front (the main front).
    p.append(part(quad(-8, 0, 0, 0), 0, 20.0, 3.0, 'hipped'))
    p.append(part(s.ring([(0, 0), (south(-42), -42), (south(-42) + 9, -42), (9, 0)]), 0, 20.0, 3.0, 'hipped'))
    p.append(part(s.ring([(north(0) - 10, 0), (north(0), 0), (north(-42), -42), (north(-42) - 10, -42)]), 0, 20.0, 3.0, 'hipped'))
    # The west range on the party wall, lower and flat, under a glazed roof.
    p.append(part(quad(-42, -32, 9, 10), 0, 16.0))
    # The covered interior: Moneo's central hall (the old patio) under a glass ridge, and east of it five lanterns.
    p.append(part(quad(-32, -8, 9, 10), 0, 17.0))
    p.append(part(quad(-31, -20, 12, 14), 17.0, 19.5, 2.5, 'gabled'))
    a0, step = south(-13) + 13, 9.8
    for i in range(5):
        a = a0 + i * step
        p.append(part(s.box(a, a + 7.0, -18, -9), 17.0, 19.5, 2.5, 'hipped'))
    # The extension (2004): the long block on Calle del Marqués de Cubas, a white wall to 18 m and a glazed storey
    # set behind its garden side; the taller white block that comes forward into the garden, with the glass box.
    p.append(part(s.box(77.5, 121.5, -86, -57), 0, 18.0))
    p.append(part(s.box(77.5, 121.5, -64, -57.5), 18.0, 22.5))
    p.append(part(s.box(101, 111, -57, -29), 0, 22.5))
    p.append(part(s.box(93, 101, -57, -41), 0, 12.0))
    p.append(part(s.box(103, 110, -40, -33), 22.5, 27.0))
    # The ground both cover: the palace and the extension, which meet only at a corner behind the garden terrace.
    palace = s.ring([(0, 0), (north(0), 0), (north(-42), -42), (south(-42), -42)])
    ext = s.ring([(77.5, -86), (121.5, -86), (121.5, -57), (111, -57), (111, -29), (93, -29), (93, -57), (77.5, -57)])
    # Its mark on the map: the palace front on the Paseo, three rows of windows under the hipped roof.
    mark = ['...........',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Paseo del Prado, looking west at the palace's long front.
    return {'o': [palace, ext], 'p': p, 'v': 281.7, 'g': mark}
