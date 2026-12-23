"""Heard Museum, 2301 North Central Avenue, Phoenix, Arizona (H. H. Green of Chicago, Spanish Colonial Revival,
opened 1929; enlarged several times since, to about 130,000 sq ft, more than eight times the 1929 museum; a later
project by Langdon Wilson moved the main entrance round to face Central Avenue).

The museum is one low complex, about 180 m north to south, between East Monte Vista Road and the parking off Encanto
Boulevard, some 75 m east of Central Avenue. Its south half holds the 1929 building, which faced Monte Vista Road.
Low white ranges under red tile hipped roofs stand round its central courtyard, now called the South Courtyard.
Later galleries flank it under flat roofs with tile rims, and a long gabled gallery with a skylight strip runs north
to south. The north half is the later work. It holds the Steele Auditorium (a square hall with a raised diamond roof)
and its tall white entrance block, with five arched windows over three arched doors. That block faces west across a
lawn towards Central Avenue. Tiled wings step round an open garden courtyard. The west corner piece is set
diagonally and has a pyramidal tile roof.

Sources: OpenStreetMap relation 1983722 "Heard Museum" (two outer rings, no heights). It matches the Esri World
Imagery aerial to about 1 to 2 m, and its outer rings are the outline here. One exception: it maps the north garden
courtyard as roofed. The aerial shows it open, with planters. Parts were laid out from the aerial with a 5 m grid.
Photographs seen: Wikimedia Commons "Phoenix-Heard Museum-1929-2" (the courtyard arcade and tile roofs of the 1929
building) and "Phoenix-Heard Museum-1929-5" (the Steele Auditorium entrance block across the lawn). Published: the
architect, the 1929 date, the floor area, and the original entrance's side (Arizona Highways, heard.org). Estimated:
every height. The tile ranges were estimated from the photographs at about 7 to 8.5 m to the ridge. The flat
galleries are 10 to 11 m and the entrance block 12 m. The auditorium's diamond roof is drawn at 13 m. The aerial's
morning shadows agree that the north block and the auditorium stand above the tile ranges.

Frame: h.site(0) at the pin (33.471598, -112.072199), which lies on the roof of the 1929 building's central
mechanical box. `along` runs north, `out` runs east, in metres.
"""

# (south, north, west, east) in metres north and east of the pin; top, roof height, roof shape.
BOXES = [
    # 1929 building and the south half
    ((-37.0, -29.5, -8.4, 22.5), 8.5, 2.2, 'hipped'),     # south front range on Monte Vista Road
    ((-34.4, -20.2, -35.8, -16.0), 7.5, 2.0, 'hipped'),   # south-west range
    ((-29.6, -5.0, -13.0, -7.7), 7.5, 2.0, 'hipped'),     # South Courtyard, west range
    ((-29.6, -5.0, -0.7, 7.0), 7.5, 2.0, 'hipped'),       # South Courtyard, east range
    ((-10.8, -5.0, -7.7, -0.7), 7.5, 2.0, 'hipped'),      # South Courtyard, north range
    ((-29.6, -21.7, -7.7, -0.7), 7.5, 2.0, 'hipped'),     # South Courtyard, south range
    ((-34.0, 22.0, 7.0, 20.0), 10.0, 2.5, 'gabled'),      # long gabled gallery with the skylight strip
    ((0.0, 27.5, -40.0, -6.0), 10.0, 2.0, 'mansard'),     # west gallery, tile rim round a flat roof
    ((-20.1, 0.0, -40.0, -13.0), 5.0, 0, ''),             # low south-west block, flat
    ((-5.0, 22.0, -6.0, 7.0), 6.0, 0, ''),                # low link round the central box
    ((0.0, 18.0, -6.0, 7.0), 9.0, 0, ''),                 # central mechanical box (the pin)
    ((22.0, 52.0, -5.2, 22.0), 11.0, 2.0, 'mansard'),     # north gallery, tile rim round a flat roof
    ((-29.0, 17.0, 27.0, 39.8), 7.0, 2.0, 'hipped'),      # east range
    ((-35.0, 29.5, 22.5, 27.0), 6.0, 0, ''),              # flat strip between east range and gallery
    ((17.0, 29.5, 27.0, 37.5), 7.0, 2.0, 'hipped'),       # east range, north end
    ((39.0, 52.0, 22.0, 36.5), 6.0, 0, ''),               # north-east service block, flat
    ((29.5, 39.0, 22.0, 26.0), 6.0, 0, ''),
    ((27.5, 38.0, -24.0, -6.0), 7.0, 1.5, 'hipped'),      # link north of the west gallery
    # north half: garden courtyard wings, auditorium, entrance
    ((34.0, 85.0, -24.0, -17.0), 6.5, 1.5, 'hipped'),     # west side of the garden courtyard
    ((51.3, 85.0, -37.6, -24.0), 7.0, 2.0, 'hipped'),     # west wing
    ((74.8, 84.8, -46.3, -37.6), 7.0, 2.0, 'hipped'),     # west wing, north arm
    ((52.8, 80.0, -5.5, 10.2), 7.0, 2.0, 'hipped'),       # east side of the garden courtyard
    ((66.0, 78.0, -3.0, 9.0), 8.0, 0, ''),                # flat box over it
    ((74.0, 82.7, -19.0, 10.2), 6.5, 1.5, 'hipped'),      # north side of the garden courtyard
    ((82.7, 116.4, -18.3, 15.6), 9.0, 1.5, 'mansard'),    # Steele Auditorium, tile-rimmed square
    ((89.0, 104.0, -24.0, -15.0), 12.0, 0, ''),           # entrance block, five arched windows, faces west
    ((84.8, 89.0, -26.3, -18.3), 5.0, 0, ''),             # arcade south of the entrance
    ((104.0, 108.6, -26.3, -18.3), 5.0, 0, ''),           # arcade north of the entrance
    ((108.6, 124.0, -46.3, -18.3), 7.0, 2.0, 'hipped'),   # north-west wing
    ((124.0, 136.4, -35.7, -20.1), 7.0, 2.0, 'hipped'),   # north-west wing, north end
    ((114.7, 116.4, -16.1, -11.5), 5.0, 0, ''),
]

# The diagonal west corner piece (from OpenStreetMap's corners) and its pyramidal tile roof.
CORNER_BASE = [(-44.0, 59.8), (-51.6, 59.9), (-56.6, 62.0), (-64.7, 70.6), (-56.4, 79.3), (-51.4, 74.9), (-44.0, 74.8)]
CORNER_ROOF = [(-64.7, 70.6), (-57.0, 62.4), (-49.0, 70.6), (-56.6, 79.0)]
# The auditorium's raised diamond roof: a square turned 45 degrees, centre and half-diagonal in metres.
DIAMOND = (-3.0, 97.5, 13.0)


def draw(h):
    s = h.site(0)
    part = h.part
    p = []
    for (n0, n1, e0, e1), top, roof, shape in BOXES:
        p.append(part(s.box(n0, n1, e0, e1), 0, top, roof, shape))
    p.append(part(s.ring([(n, e) for e, n in CORNER_BASE]), 0, 5.5))
    p.append(part(s.ring([(n, e) for e, n in CORNER_ROOF]), 0, 8.0, 2.5, 'pyramidal'))
    e, n, r = DIAMOND
    p.append(part(s.ring([(n + r, e), (n, e + r), (n - r, e), (n, e - r)]), 0, 13.0))
    # The outline: OpenStreetMap's two outer rings (relation 1983722), north half and south half.
    north = [(15.7, 116.3), (15.4, 82.7), (10.3, 82.7), (10.2, 67.7), (8.1, 67.8), (8.0, 55.4), (-1.4, 55.5),
             (-1.4, 52.8), (-5.6, 52.9), (-5.5, 70.5), (-19.0, 70.7), (-19.2, 38.1), (-6.6, 38.0), (-6.7, 34.1),
             (-8.9, 34.2), (-8.9, 27.8), (-16.2, 27.9), (-16.2, 34.2), (-23.9, 34.3), (-23.7, 51.2), (-37.6, 51.3),
             (-37.6, 59.7), (-51.6, 59.9), (-56.6, 62.0), (-64.7, 70.6), (-56.4, 79.3), (-51.4, 74.9), (-44.0, 74.8),
             (-44.0, 77.2), (-46.4, 77.3), (-46.3, 84.8), (-26.4, 84.7), (-26.2, 108.5), (-46.3, 108.6),
             (-46.3, 116.7), (-43.3, 116.7), (-43.2, 123.9), (-35.8, 123.9), (-35.7, 136.4), (-20.1, 136.3),
             (-20.2, 126.7), (-18.2, 126.7), (-18.4, 110.5), (-16.1, 110.5), (-16.1, 114.8), (-11.5, 114.7),
             (-11.5, 116.5)]
    south = [(-39.7, 27.7), (-5.4, 27.4), (-5.2, 52.3), (35.5, 51.8), (37.8, 47.6), (37.9, 38.9), (26.0, 39.0),
             (25.9, 29.5), (37.5, 29.4), (37.4, 17.0), (40.0, 17.0), (39.6, -29.1), (26.4, -29.0), (26.5, -17.6),
             (22.7, -17.5), (22.6, -32.3), (7.3, -32.1), (7.3, -29.6), (-0.3, -29.5), (-0.4, -34.0), (22.6, -34.2),
             (22.5, -37.3), (-8.4, -37.0), (-8.3, -29.7), (-16.0, -29.6), (-16.1, -34.4), (-35.8, -34.2),
             (-35.6, -20.1), (-24.1, -20.2), (-24.0, -10.4), (-40.0, -10.3)]
    o = [s.ring([(n, e) for e, n in north]), s.ring([(n, e) for e, n in south])]
    # Its mark: the Steele Auditorium entrance block, arched windows over three arched doors, low arcades beside it.
    mark = ['...#####...',
            '...#.#.#...',
            '...#####...',
            '...#####...',
            '##.#.#.#.##',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '###########']
    # Seen from the west, looking east across the lawn at the entrance, the 1929 building to the right.
    return {'o': o, 'p': p, 'v': 80, 'g': mark}
