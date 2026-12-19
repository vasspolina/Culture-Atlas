"""Ashmolean Museum, Beaumont Street, Oxford (C. R. Cockerell, 1841 to 1845, with the Taylor Institution as its east
wing; Beaumont Street frontage of the west range 1939 to 1940; galleries behind rebuilt by Rick Mather, 2006 to 2009).

No mapped file: the outline is OpenStreetMap's multipolygon "Ashmolean Museum" (relation 1337584, outer way 91150946)
and the Taylor Institution (way 134120759), read from the OSM API. Cockerell's building is one composition round a
forecourt open to Beaumont Street: the museum's central range with its Ionic portico of four columns and pediment, the
museum's west wing on the left and the Taylor Institution's wing on the right, which turns the corner into St Giles'.
Both are drawn so that the forecourt reads as it does from the street. Behind, Mather's galleries fill the block to the
north, out of sight from the street (six levels with the basement), with the rooftop restaurant on them. From
photographs on Wikimedia Commons: the view along Beaumont Street (August 2025), the forecourt (2014), the pediment
("facade sud"), the Taylorian from St Giles' (geograph 2873586), the rooftop terrace looking south over the slate roof
of the central range (2014) and an aerial view from the south-east (geograph 4481580). No heights are published; all
are estimates from the photographs: cornices about 14.5 m, the portico's columns about 10 m on a 1.5 m podium, the
pediment to 18 m, the slate roof of the central range to 18 m, Mather's block 16 m with the restaurant to 19.5 m.
`along` runs east-north-east along Beaumont Street, from the west wing to St Giles'; `out` runs south-south-east, towards
the street: the central range's front is at out = 14.8, the portico's columns at out = 18.1, the street line at
out = 35.5; the forecourt lies between along = -12.3 and 32.8.
"""


def draw(h):
    s = h.site(77, 51.7555, -1.26026)
    part = h.part
    p = []
    # The central range, with its slate hipped roof (skylights) seen from the roof terrace.
    p.append(part(s.box(-32.6, 32.8, -1.0, 14.8), 0, 18.0, 3.5, 'hipped'))
    # The west wing: the range on Beaumont Street (refronted 1939-40) and the part behind it, round the library rotunda.
    p.append(part(s.ring([(-58.8, 33.6), (-48.1, 34.6), (-30.4, 36.1), (-12.3, 35.8), (-12.3, 20.0), (-58.4, 20.0)]), 0, 15.0))
    p.append(part(s.ring([(-57.2, 20.0), (-32.6, 20.0), (-32.6, -5.6), (-41.3, -5.6), (-42.1, -3.7), (-43.6, -1.4),
                          (-45.1, 0.2), (-46.7, 1.5), (-50.4, 3.4), (-54.4, 4.1), (-57.5, 3.9)]), 0, 14.5))
    # Its end on the forecourt, Cockerell's giant columns over a rusticated ground floor, a little higher.
    p.append(part(s.box(-24.0, -12.3, 14.8, 35.8), 0, 17.0, 1.5, 'hipped'))
    # The Taylor Institution, the east wing: the range on the forecourt and St Giles', under a low roof behind a railing.
    p.append(part(s.box(32.8, 47.6, 0.5, 35.5), 0, 17.0, 1.5, 'hipped'))
    p.append(part(s.box(38.0, 47.6, -29.7, 0.5), 0, 14.5))
    # Its St Giles' front: four giant columns carrying statues, standing forward of the wall.
    for o in (8.0, 13.0, 18.0, 23.0):
        p.append(part(s.circle(48.6, o, 0.6, 12), 1.5, 15.5))
    p.append(part(s.box(47.6, 49.4, 6.5, 24.5), 0, 1.5))
    # The portico: podium and steps, four Ionic columns, the entablature, and the pediment, its ridge running back.
    p.append(part(s.box(1.5, 16.9, 14.8, 21.0), 0, 1.5))
    for a in (3.0, 7.3, 11.1, 15.4):
        p.append(part(s.circle(a, 17.4, 0.6, 12), 1.5, 11.5))
    p.append(part(s.box(2.3, 16.1, 14.8, 18.1), 11.5, 14.0))
    p.append(part(s.box(2.3, 16.1, -1.0, 18.1), 14.0, 18.0, 4.0, 'gabled'))
    # The low screen wall and balustrade that closes the forecourt to the street.
    p.append(part(s.box(-12.3, 32.8, 34.7, 35.5), 0, 2.2))
    # Mather's galleries behind, and the rooftop restaurant on them.
    p.append(part(s.ring([(-32.6, -1.0), (27.4, -1.0), (26.8, -14.5), (26.8, -17.3), (38.2, -17.8), (38.0, -29.6),
                          (47.1, -29.7), (47.4, -34.1), (0.8, -32.0), (0.9, -34.4), (-17.1, -34.7), (-17.1, -33.5),
                          (-23.5, -33.6), (-23.5, -32.6), (-33.1, -32.6), (-32.7, -16.0)]), 0, 16.0))
    p.append(part(s.box(-12.0, 14.0, -13.0, -4.0), 16.0, 19.5))
    # The ground it covers: the museum, and the Taylorian.
    ashmolean = [(32.8, 14.2), (16.2, 14.3), (16.1, 18.1), (2.4, 18.1), (2.3, 14.8), (-12.4, 14.8), (-12.3, 35.8),
                 (-30.4, 36.1), (-48.1, 34.6), (-58.8, 33.6), (-58.1, 23.2), (-57.2, 23.3), (-56.9, 15.1), (-57.5, 3.9),
                 (-54.4, 4.1), (-50.4, 3.4), (-46.7, 1.5), (-44.3, -0.6), (-42.1, -3.7), (-41.3, -5.6), (-32.6, -5.6),
                 (-32.7, -16.0), (-33.1, -32.6), (-23.5, -32.6), (-23.5, -33.6), (-17.1, -33.5), (-17.1, -34.7),
                 (0.9, -34.4), (0.8, -32.0), (47.4, -34.1), (47.1, -29.7), (38.0, -29.6), (38.2, -17.8), (26.8, -17.3),
                 (26.8, -14.5), (27.4, -1.2), (25.4, -1.2), (25.6, 4.9), (32.8, 4.8)]
    taylor = [(47.3, 4.7), (47.8, 35.5), (32.9, 35.4), (32.8, 0.5), (38.5, 0.4), (38.0, -29.6), (47.1, -29.7),
              (47.6, 0.9), (44.3, 1.0), (44.4, 4.7)]
    # Its mark: the temple front with its four columns between the two wings.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '#.#######.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    # Seen from Beaumont Street, looking north-north-west into the forecourt at the portico.
    return {'o': [s.ring(ashmolean), s.ring(taylor)], 'p': p, 'v': 347, 'g': mark}
