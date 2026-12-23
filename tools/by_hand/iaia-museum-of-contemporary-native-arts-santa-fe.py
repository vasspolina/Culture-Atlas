"""IAIA Museum of Contemporary Native Arts, 108 Cathedral Place, Santa Fe: the former Post Office and Federal Building
(Office of the Supervising Architect, James A. Wetmore, 1921-22; Pueblo Revival; museum of the Institute of American
Indian Arts since 1992).

It fills the block between Palace Avenue and San Francisco Street on the west side of Cathedral Place, opposite the
cathedral. On the street, a one-storey front: two long portals (vigas on round posts) screen two open courtyards, and
between them a one-storey entrance block. Behind the entrance block rises the two-storey centre with the building's
mark: two belfry-like towers, the south one taller, with a balcony and a stepped parapet between. Two-storey ranges
close the courtyards to the west and at both ends; lower wings fill the west of the block.
Sources: OpenStreetMap's multipolygon (relation 20690053, named, addressed, NRHP 74001207: the outline and the two
courtyards, which match Esri World Imagery to about a metre); that imagery at zoom 19 for the ranges and roofs; the
photographs on Wikimedia Commons ("Museum of Contemporary Native Arts, Santa Fe.jpg", "IAIA Museum.jpg",
"Santa Fe, New Mexico, USA - Museum of Contemporary Native Arts - panoramio.jpg") and the linen postcard "Post Office and
Government building, Santa Fe, New Mexico.jpg", seen from the north east, which place the towers on the centre block.
Published: the architect, the dates, the footprint, two storeys. Estimated: every height (portals 4.5 m, one-storey
front 5.8 m, two-storey ranges about 9.5 to 10 m, towers about 14.8 and 16.4 m to the top of their rounded caps, from window and door sizes in the photographs),
the depth of the centre block and the split of the west part into ranges.
`along` runs north-north-east up the Cathedral Place front (bearing 16.5) from its south east corner; `out` runs square
to it, toward the street, so the front is at out = 0 and the building lies at negative out.
"""


def draw(h):
    s = h.site(16.5, 35.6867743, -105.9369730)
    part = h.part
    p = []
    # The south end: a one-storey front on the street, two storeys behind.
    p.append(part(s.box(0.0, 7.1, -3.5, 0.0), 0, 5.8))
    p.append(part(s.box(-0.5, 7.1, -30.0, -3.5), 0, 9.5))
    # The south courtyard's portal on the street.
    p.append(part(s.box(7.1, 18.4, -2.6, 0.0), 0, 4.5))
    # The centre: the one-storey entrance block, the two-storey block behind it.
    p.append(part(s.box(18.4, 36.2, -4.0, 0.0), 0, 5.8))
    p.append(part(s.box(18.4, 36.2, -11.7, -4.0), 0, 10.0))
    # The two towers on its front, the south one taller, and the stepped parapet over the balcony between them.
    p.append(part(s.box(20.6, 25.0, -8.8, -4.0), 0, 15.5))
    p.append(part(s.box(20.8, 24.8, -8.6, -4.2), 15.5, 16.4, 0.9, 'round'))
    p.append(part(s.box(30.6, 34.6, -8.4, -4.0), 0, 14.0))
    p.append(part(s.box(30.8, 34.4, -8.2, -4.2), 14.0, 14.8, 0.8, 'round'))
    p.append(part(s.box(25.0, 30.6, -6.0, -4.6), 0, 11.6))
    p.append(part(s.box(26.6, 29.0, -6.0, -4.6), 11.6, 12.4))
    # The north courtyard's portal on the street.
    p.append(part(s.box(36.2, 47.4, -2.6, 0.0), 0, 4.5))
    # The north end on Palace Avenue: one storey on the street, two behind.
    p.append(part(s.box(47.4, 55.1, -3.5, 0.0), 0, 5.8))
    p.append(part(s.box(47.4, 55.6, -30.7, -3.5), 0, 9.5))
    # The two-storey range closing both courtyards to the west.
    p.append(part(s.box(7.1, 47.4, -17.5, -11.7), 0, 9.5))
    # Lower wings in the west of the block, following the mapped outline.
    p.append(part(s.box(5.0, 17.1, -21.4, -17.5), 0, 6.5))
    p.append(part(s.box(17.1, 19.0, -26.6, -17.5), 0, 6.5))
    p.append(part(s.box(19.0, 34.6, -30.9, -17.5), 0, 7.5))
    p.append(part(s.box(34.6, 39.7, -31.5, -17.5), 0, 7.5))
    p.append(part(s.box(39.7, 47.4, -26.8, -17.5), 0, 6.5))
    # The ground it covers: OpenStreetMap's outline, as along/out in this frame, less the two open courtyards.
    outline = [(55.1, -0.1), (27.3, 0.0), (0.0, 0.0), (0.0, -1.9), (-0.5, -1.9), (-0.5, -11.0), (-0.9, -11.0),
               (-0.9, -19.8), (-0.5, -19.8), (-0.5, -30.0), (5.0, -30.0), (5.0, -21.4), (17.1, -21.4), (17.1, -26.6),
               (19.0, -26.6), (19.0, -30.9), (34.6, -30.9), (34.6, -31.5), (39.7, -31.5), (39.7, -26.8), (49.3, -26.8),
               (49.2, -30.7), (55.6, -30.7), (55.6, -22.0), (56.1, -22.0), (56.1, -10.8), (55.5, -10.8), (55.6, -2.4),
               (55.1, -2.4)]
    courts = [[(7.1, -11.7), (18.4, -11.7), (18.4, -2.6), (7.1, -2.6)],
              [(47.4, -11.6), (36.2, -11.6), (36.2, -2.5), (47.4, -2.6)]]
    # Its mark: the two towers with the stepped parapet between, over the one-storey front and its portal.
    mark = ['.##........',
            '.##.....##.',
            '.##..#..##.',
            '.##.###.##.',
            '.#########.',
            '###########',
            '#.#.#.#.###',
            '#.#.#.#.#.#']
    # The camera looks west-north-west from the cathedral side at the Cathedral Place front.
    return {'o': [s.ring(outline)] + [s.ring(c) for c in courts], 'p': p, 'v': 286, 'g': mark}
