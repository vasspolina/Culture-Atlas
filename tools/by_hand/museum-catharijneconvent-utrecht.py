"""Museum Catharijneconvent, Utrecht: the former convent of the Knights of St John on the Lange Nieuwstraat (late
Gothic wings round a cloister, built after 1529 on the site of a Carmelite convent; enlarged in the 17th and 18th
centuries; opened as a museum in 1979; restored and extended by Hubert-Jan Henket, 2000, who moved the entrance to the
court on the Lange Nieuwstraat and put a glazed walkway along the cloister).

The convent is built against the south side of the Sint-Catharinakathedraal, the convent's church of 1560, which is a
separate building and a working cathedral, so it is not drawn here; OpenStreetMap's museum outline (relation 6641852)
takes in the church as well, and the record's pin stands inside the church's nave. Drawn: the west wing on the
Lange Nieuwstraat court, the south wing, the wide east wing towards the Nieuwegracht and its south-east block, the
glazed walkway on the cloister's north side, and the building on the Nieuwegracht that the museum's outline also
holds (its former entrance side).

Sources: the OpenStreetMap / BAG outlines (way 262751003 for the convent wings, way 459890163 for the Nieuwegracht
building), an aerial photograph (Esri World Imagery) for the roofs (narrow hipped west and south wings, a wider east
wing under two parallel roofs, a flat-roofed Nieuwegracht building), and Wikimedia Commons photographs of the
Lange Nieuwstraat front and of the cloister (two storeys of brick under steep slate roofs; the east wing on the east
court three storeys). Plan positions follow the outlines. No heights are published; all are estimates from the
photographs: west and south wings eaves 9 m, ridges 15 m; east wing eaves 12 m, ridges 17.5 m; south-east block
eaves 10 m, ridge 16 m; walkway 6 m; Nieuwegracht building 13 m.

`along` runs east-north-east (bearing 64), with the church's axis and the cloister's north side; `out` runs
south-south-east, from the church into the convent. The origin is the record's pin, inside the church; the cloister
is along -8 to 18.7, out 9 to 36, and the Lange Nieuwstraat is just west of along -18.
"""


def draw(h):
    s = h.site(64, 52.0874931, 5.123977)     # the former pin, so the drawing stays put when the pin moves
    part = h.part
    convent = [(-7.8, 9.2), (18.7, 9.0), (23.5, 8.9), (23.5, 3.0), (34.9, 2.9), (35.0, 4.5), (32.2, 4.5),
               (31.4, 50.7), (11.3, 51.0), (11.3, 42.5), (-15.2, 42.9), (-14.5, 24.4), (-17.8, 24.3), (-17.4, 15.2),
               (-14.1, 15.3), (-13.9, 8.8)]
    gracht = [(79.5, 16.7), (79.1, 13.8), (58.5, 16.3), (58.1, 12.7), (53.2, 13.3), (51.6, -1.6), (85.9, -5.5),
              (88.3, 15.7)]
    p = []
    # West wing on the Lange Nieuwstraat court (Henket's entrance side), with the bay to the street.
    p.append(part(s.box(-14.5, -7.8, 9.0, 36.0), 0, 15, 6, 'hipped'))
    p.append(part(s.box(-17.6, -14.3, 15.3, 24.3), 0, 9))
    # South wing along the cloister.
    p.append(part(s.box(-15.2, 18.7, 35.8, 42.8), 0, 15, 6, 'hipped'))
    # East wing, three storeys, under two parallel roofs; the piece by the church's east end.
    p.append(part(s.box(18.7, 25.4, 4.5, 42.6), 0, 17.5, 5.5, 'hipped'))
    p.append(part(s.box(25.4, 32.0, 4.5, 42.6), 0, 17.5, 5.5, 'hipped'))
    p.append(part(s.box(23.5, 35.0, 2.9, 4.6), 0, 12))
    # South-east block, deeper, with its own roof.
    p.append(part(s.box(11.3, 31.6, 42.5, 50.9), 0, 16, 6, 'hipped'))
    # Glazed walkway along the cloister's north side, under the church's south wall.
    p.append(part(s.box(-7.8, 18.7, 9.1, 12.4), 0, 6))
    # The museum's building on the Nieuwegracht, flat-roofed, with a glazed roof light along its west side.
    p.append(part(s.ring(gracht), 0, 13))
    p.append(part(s.box(54.0, 60.0, 0.0, 12.0), 13, 14.5, 1.5, 'gabled'))
    mark = [
        '...........',
        '....###....',
        '..#######..',
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': [s.ring(convent), s.ring(gracht)], 'p': p, 'v': 100, 'g': mark}
