"""Royal Swedish Opera (Kungliga Operan), Gustav Adolfs torg, Stockholm (Axel Anderberg, 1891 to 1898; east annex with
the glass rotunda, Peter Celsing and Nils Tesch, 1955 to 1961).

OpenStreetMap maps the opera in seventeen parts with believable heights. They are the starting point, kept where the
photographs agree. Photographs used (Wikimedia Commons): the west front on Gustav Adolfs torg (2023), the south front
across Norrstrom (2021, two views; 2005 from the Norrbro side), the south quay at dusk (2015), the east end and the
rotunda from Kungstradgarden (2009, 2026), the Operakallaren veranda (2012) and the south-east corner from Strombron.

What the photographs changed: the stage tower is a flat-topped block behind a balustrade, about 38 m, with a small dark
hipped cap on it (OSM gave it a 7 m pyramid). A low dark dome stands on the roof just behind the west front. The
south-east wing (Operakallaren) reaches about 20.5 m at the eaves under a hipped roof with a pediment to the south
(OSM: 14 m), and the two-storey glass veranda runs along its south front. The west wings are set back and lower than
the centre block with its three arches; the balcony over the entrance porch is at about 10 m. Every height is
estimated, scaled from the photographs against the 28 m pavilions (OSM's figure, which the views bear out); none is
published. The north-east wing (unseen in the photographs) keeps OSM's 14 m.

`along` runs east-north-east (bearing 64) along the building's axis, from the west front on Gustav Adolfs torg
(along = -27.5) to the rotunda facing Kungstradgarden (along = 91); `out` runs south-south-east, toward the water: the
south front is at out = 36, the north side at out = -31. The pin lies in the west block, on the building.
"""


def draw(h):
    s = h.site(64, 59.32964, 18.06996)
    part = h.part
    p = []

    def add(pts, base, top, roof=0, shape=''):
        p.append(part(s.ring(pts), base, top, roof, shape))

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The west front: the centre block with its attic and balustrade, running back over the foyer and auditorium.
    box(-21.2, 17.6, -14.8, 16.5, 0, 28.5, 3.0, 'hipped')
    # Entrance porch with the balcony on top, under the three arches.
    box(-27.5, -21.2, -8.1, 11.6, 0, 10.0)
    # The low dome on the roof behind the west front.
    p.append(part(s.circle(-1, 1, 5.5), 27.0, 30.5, 3.5, 'dome'))
    # The lower wings either side, set back from the west front.
    box(-14.4, 17.7, -26.3, -14.8, 0, 23.0, 2.0, 'hipped')
    box(-14.6, 17.6, 16.5, 29.0, 0, 23.0, 2.0, 'hipped')
    # The stage tower, flat behind its balustrade, and the small cap on it.
    box(17.6, 50.3, -13.5, 16.8, 0, 38.0)
    box(25.7, 41.1, -6.0, 7.7, 37.5, 41.5, 2.5, 'hipped')
    # The two tall pavilions flanking the stage, north and south (the south one is on the water front).
    box(17.9, 50.1, -30.8, -13.5, 0, 28.0)
    box(17.5, 50.5, 16.8, 35.7, 0, 28.0)
    # East block behind the rotunda, with the pedimented east front, and the wings either side of it.
    add([(50.2, -12.7), (50.4, 17.0), (62.5, 17.2), (62.7, 9.9), (63.0, -4.6), (62.7, -12.3)], 0, 27.5)
    add([(62.7, 9.9), (67.9, 10.1), (68.4, -4.4), (63.0, -4.6)], 0, 22.0)
    box(50.1, 62.6, -23.2, -12.5, 0, 23.0)
    box(50.4, 62.4, 17.1, 27.4, 0, 23.0)
    # The two chimney towers at the east end.
    box(62.9, 66.3, -8.2, -4.5, 0, 32.0)
    box(62.7, 65.8, 10.0, 13.1, 0, 32.0)
    # North-east wing (as OSM maps it).
    add([(79.7, -9.2), (79.7, -29.7), (50.0, -30.4), (50.0, -23.3), (62.5, -23.0), (62.8, -8.2), (66.4, -8.1),
         (66.3, -4.4), (68.4, -4.4), (69.8, -6.7), (73.3, -7.7), (77.1, -6.7), (79.2, -5.2)], 0, 14.0, 3.5, 'hipped')
    # South-east wing (Operakallaren), behind its glass veranda.
    add([(62.6, 13.1), (65.8, 13.1), (65.9, 10.0), (67.9, 10.1), (69.1, 11.5), (72.8, 13.4), (77.0, 12.4),
         (79.1, 10.3), (79.1, 29.0), (50.5, 29.0), (50.5, 27.6), (62.3, 27.1)], 0, 24.0, 3.5, 'hipped')
    # The veranda: a glazed ground storey to the pavement and a glazed gallery above it.
    add([(50.5, 29.0), (79.1, 29.0), (78.9, 31.8), (78.3, 33.9), (77.6, 34.7), (75.5, 35.6), (50.6, 35.4)], 0, 5.0)
    box(50.6, 78.6, 29.0, 32.5, 5.0, 10.0)
    # Celsing's annex: the glass drum, and the lower lattice-glazed hall in front of it.
    add([(68.4, -4.4), (67.9, 10.1), (69.1, 11.5), (72.8, 13.4), (77.0, 12.4), (80.5, 9.0), (81.7, 5.9), (82.1, 2.2),
         (81.9, -1.2), (80.6, -4.2), (77.1, -6.7), (73.3, -7.7), (69.8, -6.7)], 0, 14.5)
    add([(79.2, 12.7), (91.0, 12.8), (91.1, -8.8), (79.7, -9.2), (79.2, -5.2), (80.6, -4.2), (81.9, -1.2),
         (82.1, 2.2), (81.7, 5.9), (80.5, 9.0), (79.1, 10.3)], 0, 8.5)

    outline = [s.ring([(78.9, 31.8), (78.3, 33.9), (76.6, 35.3), (75.5, 35.6), (17.4, 35.8), (17.4, 29.3),
                       (-14.7, 28.6), (-14.6, 16.3), (-21.8, 16.3), (-21.8, 11.2), (-27.5, 11.6), (-27.4, -8.1),
                       (-21.1, -8.1), (-21.1, -14.9), (-14.6, -14.8), (-14.2, -26.4), (17.9, -26.2), (18.0, -31.0),
                       (79.7, -29.7), (79.7, -9.2), (91.1, -8.8), (91.0, 12.8), (79.2, 12.7)])]
    # Its mark: the west front, the centre with its three arches over the porch, the stage tower behind.
    mark = ['....###....',
            '..#######..',
            '..#.#.#.#..',
            '###########',
            '###.#.#.###',
            '###.#.#.###',
            '###########',
            '###.#.#.###',
            '###.#.#.###']
    # Seen from the south-west, across the corner of Gustav Adolfs torg: the west front and the water front.
    return {'o': outline, 'p': p, 'v': 40, 'g': mark}
