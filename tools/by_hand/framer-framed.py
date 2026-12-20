"""Framer Framed, Amsterdam: the purification hall (zuiveringsgebouw) of the former Oostergasfabriek, Oranje-Vrijstaatkade 71.

The gasworks was built from 1885 to 1887 and enlarged from 1900 to 1907, mostly to designs by Isaac Gosschalk (Dutch
Wikipedia, "Oostergasfabriek"); after the works closed in 1923 the purification hall became a bus garage of the
Gemeentetram. Framer Framed is an organisation: it began in 2009, had a space at the Tolhuistuin from 2014 and moved in
2019 into this hall, about 1,000 m2 on the ground floor (its record). The record's pin is the OpenStreetMap node
"Framer Framed" (node 599313070) and lies on the hall's roof, so the Tolhuistuin is not drawn. The BAG building that
holds it (OpenStreetMap way 278391020, start date 2008, the year of the conversion) is the brick row along the
Oranje-Vrijstaatkade with a modern block at its west end; the tall school block behind it (way 725785402) is left out.

Sources: the OpenStreetMap outline (kept as mapped); the photograph Oranje-Vrijstaatkade_in_2019_(6).jpg on Wikimedia
Commons, looking east along the street front: a row of brick gables, each with pilasters ending in little turrets, a
grey metal-clad block of four or more storeys at the west end; Esri World Imagery at zoom 19: the hall (east end) is two
broad gabled bays, ridges running back from the street, grey roof with solar panels on the east slope; the two bays
west of it have flat roofs with solar panels behind their street gables; a low, shadowed roof behind them; flat roofs
at the west end. No dimensions are published. Plan sizes are the mapped ones (street front 100 m, hall 28 by 35 m).
Every height is estimated from the photograph and shadows: hall eaves 7.5 m, ridges 12.5 m; street gables 13 m;
flat roofs of the middle bays 8.5 m, low roof behind 4.5 m, west block 14 m.

`along` runs along the street front, east by 19 degrees north, from the west corner of the building (along = 0) to the
east end (along = 99.6); `out` is square to it, positive toward the canal (south-south-east), negative inland.
"""


def draw(h):
    s = h.site(70.8, 52.356532, 4.9310674)
    part, box = h.part, s.box
    # The mapped outline (OpenStreetMap way 278391020), in this frame.
    outline = s.ring([(35.1, -54.7), (35.3, -34.9), (99.3, -35.5), (99.6, -0.1), (41.3, -0.2), (0.0, 0.0),
                      (-10.0, 0.2), (-10.2, -18.7), (-8.1, -18.8), (-8.2, -28.8), (-9.9, -28.8), (-10.1, -54.2)])
    p = []
    # The modern block at the west end, flat, four storeys and more.
    west = s.ring([(0.0, 0.0), (41.3, -0.2), (41.3, -35.0), (35.3, -34.9), (35.1, -54.7), (-10.1, -54.2),
                   (-9.9, -28.8), (-8.2, -28.8), (-8.1, -18.8), (-10.2, -18.7), (-10.0, 0.2)])
    p.append(part(west, 0, 14.0))
    # The low roof behind the two middle bays.
    p.append(part(box(41.3, 71.0, -35.2, -18.0), 0, 4.5))
    # The two middle bays: flat roofs behind brick street gables.
    for a0, a1 in ((41.3, 56.5), (56.5, 71.0)):
        p.append(part(box(a0, a1, -18.0, 0), 0, 8.5))
        q = part(box(a0, a1, -1.5, 0), 0, 13.0, 5.0, 'gabled')
        q[6] = 1      # the ridge runs back from the street, the gable faces it
        p.append(q)
    # The purification hall, Framer Framed: two broad gabled bays running back from the street.
    for a0, a1 in ((71.0, 86.6), (86.6, 99.6)):
        p.append(part(box(a0, a1, -35.4, 0), 0, 12.5, 5.0, 'gabled'))
    # Pilaster turrets at the corners of the street gables.
    for a in (41.3, 56.5, 71.0, 86.6, 99.0):
        p.append(part(box(a - 0.7, a + 0.7, -0.6, 0.6), 0, 14.0))
    return {
        'o': [outline],
        'p': p,
        'v': 341,
        'g': [
            '...........',
            '..#....#...',
            '.###..###..',
            '#####.####.',
            '###########',
            '###########',
            '#.#.##.#.##',
            '#.#.##.#.##',
            '###########',
            '#.###.#.###',
            '###########',
        ],
    }
