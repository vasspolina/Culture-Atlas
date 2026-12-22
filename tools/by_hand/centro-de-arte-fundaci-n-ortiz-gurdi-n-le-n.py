"""Centro de Arte Fundación Ortiz-Gurdián, León, Nicaragua: the colonial houses at the south-east corner of Calle
Rubén Darío and Avenida 4 Poniente, across the street from the Iglesia de San Francisco.

The foundation (Patricia Gurdián de Ortiz and Ramiro Ortiz Mayorga, 1996) bought and restored the houses from 1999: the
nineteenth-century Casa de Norberto Ramírez (opened 2000), the Casa Delgadillo split off from it, the Casa Derbyshire on
its east side (late nineteenth century, opened 2002) and the Casa Deshon (2012), joined inside (Dante magazine, 2015).
Sources: the OpenStreetMap museum node and Wikidata Q68102117, both inside this block, in its west courtyard; the
Wikimedia Commons photographs "Leon Museo Ortiz Gurdián.jpg" and "Museoleonnicaragua.JPG" (a long one-storey street front
under a single tiled roof on carved rafter ends, tall grilled windows, a columned portal with a pediment) and "Leon Casa
Derbyshire.jpg" (a tiled gallery on wooden posts round a paved courtyard); an aerial image (Esri World Imagery): one
block-long range of hipped tile roofs on the street, three courtyards behind it (garden west, a dark-roofed court in the
middle, garden east) and short wings between them.

No dimensions are published. The plan is measured from the aerial image against the OpenStreetMap neighbours (the block is
not mapped there): about 90 m along Calle Rubén Darío and 40 to 45 m deep. Heights are estimates from the photographs: walls
6 m to the eaves, tiled hipped roofs 2.5 m high; the covered middle court is a flat 5 m. Which house is which inside the
block is not established, so the block is drawn as one complex; a house the foundation may hold across Avenida 4 Poniente
is left out.

`along` runs east (bearing 90) from the museum node, the west (avenue) front at along -16, the east end at along 74; `out`
runs south, the Calle Rubén Darío front at out -24 to -27, the back at out 16 to 21.
"""


def draw(h):
    s = h.site(90, 12.4347787, -86.8816326)
    part = h.part
    E, R = 6.0, 2.5   # eaves, roof height

    def ring(pts):   # points as (east, north) metres from the node
        return s.ring([(x, -y) for x, y in pts])

    def bar(x0, x1, y0, y1, top=E + R, roof=R, shape='hipped'):
        return part(ring([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]), 0, top, roof, shape)

    o = ring([(-16, 24), (74, 27), (74, -16), (60, -17), (42, -19), (24, -19), (-16, -21)])
    p = [
        # The street range along Calle Rubén Darío, its front rising a little eastward with the street.
        part(ring([(-16, 13), (74, 15.5), (74, 27), (-16, 24)]), 0, E + R, R, 'hipped'),
        # The avenue range on the west front.
        bar(-16, -4, -21, 14),
        # Back range of the west courtyard.
        bar(-5, 11, -21, -5),
        # Wing between the west and the middle court.
        bar(10, 25, -19, 14),
        # The middle court, roofed over (dark roofs in the aerial image), and its back range.
        bar(25, 38, 3, 14, top=5.0, roof=0, shape='flat'),
        bar(25, 41, -13, -4, top=5.0, roof=0, shape='flat'),
        bar(24, 42, -19, -12),
        part(ring([(25, -4), (38, -4), (38, 3), (25, 3)]), 0, E + R, R, 'hipped'),
        # Wing between the middle and the east courtyard.
        bar(38, 47, -17, 14),
        # Back range of the east courtyard and the east range.
        bar(47, 63, -17, -3),
        bar(63, 74, -16, 15.5),
    ]
    g = [
        '...........',
        '...........',
        '.....#.....',
        '....###....',
        '.#########.',
        '###########',
        '#.........#',
        '#.#.#.#.#.#',
        '#.#.###.#.#',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': [o], 'p': p, 'v': 150, 'g': g}
