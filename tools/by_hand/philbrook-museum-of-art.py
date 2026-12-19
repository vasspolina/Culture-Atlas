"""Philbrook Museum of Art, 2727 South Rockford Road, Tulsa: Villa Philbrook (Edward Buehler Delk for Waite Phillips,
1926-27) and the 1990 Kravis wing to its north and northeast (70,000 sq ft, with the domed entry rotunda).

Sources: OpenStreetMap's outline of the whole museum (way 71580312, one flat block, used here as `o` and for the walls of
most parts); Esri World Imagery at zoom 19 for where the roofs divide (tiled hipped roofs on the villa and on the 1990
wings, flat white roofs over the 1990 galleries, the round roof of the rotunda); the Wikimedia Commons photographs
"Philbrook Museum of Art, and gardens.jpg" (the villa's garden front from the east: a five-arch loggia under a hipped
tile roof with tall chimneys, lower wings each side) and "Philbrook Museum of Art Public Entrance.jpg" (the rotunda
from the west forecourt: a flat-topped entrance front, a drum with a shallow faceted metal roof and a ring lantern, a
two-storey tiled pavilion each side). Published: three storeys, 72 rooms, the 1990 floor area. Every height is
estimated from the two photographs (doors about 3 m): the villa's centre block eaves 14 m and roof 18 m, its wings
11 m and 9 m to the eaves; the rotunda's lantern 18 m; the 1990 tiled wings 9.5 m to the eaves. The garden side
stands on ground that falls to the east; the model stands everything on one level. The gardens are not drawn;
Philbrook Downtown is another site.

`along` runs north, `out` runs east, both in metres from the pin; the parts are written as (east, north) points.
"""


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    def box(e0, e1, n0, n1):
        return s.box(n0, n1, e0, e1)

    p = []
    # Villa Philbrook. The centre block with the garden loggia, under one big hipped roof, and its chimneys.
    p.append(part(box(-10.0, 15.3, -40.5, -11.0), 0, 18.0, 4.0, 'hipped'))
    for e, n in ((-5.5, -19.4), (6.0, -21.8), (-5.5, -35.7), (5.4, -34.5)):
        p.append(part(box(e - 0.7, e + 0.7, n - 0.9, n + 0.9), 13.5, 19.5))
    # The terrace steps in front of the loggia.
    p.append(part(box(15.3, 18.8, -29.0, -23.0), 0, 4.0))
    # The north (service) wing, and the sunroom wing to the south with its cross range and end porch.
    p.append(part(box(-5.8, 12.1, -11.0, 3.0), 0, 14.5, 3.5, 'hipped'))
    p.append(part(box(-7.2, 3.2, -58.0, -40.5), 0, 12.5, 3.5, 'hipped'))
    p.append(part(box(-11.5, 6.6, -67.3, -58.0), 0, 12.0, 3.0, 'hipped'))
    p.append(part(box(-6.8, 1.5, -72.1, -67.3), 0, 8.0, 2.5, 'hipped'))

    # The 1990 wing. The tiled pavilion south of the rotunda, joining the villa.
    p.append(part(box(-10.2, 5.0, 3.0, 12.5), 0, 12.5, 3.0, 'hipped'))
    # The rotunda: low flat arms round it, the flat entrance front to the forecourt, the drum, the roof, the lantern.
    ra, ro = 18.0, 1.0      # its middle: north, east
    p.append(part(box(-11.0, 10.0, 12.5, 30.0), 0, 9.0))
    p.append(part(box(-11.3, -4.0, 12.5, 23.5), 0, 11.5))
    p.append(part(s.circle(ra, ro, 8.5), 0, 12.0))
    p.append(part(s.circle(ra, ro, 8.0), 12.0, 13.5))
    p.append(part(s.circle(ra, ro, 7.2, 16), 13.5, 17.0, 3.5, 'cone'))
    p.append(part(s.circle(ra, ro, 2.5, 16), 16.5, 18.0))
    # The tiled pavilion north of the rotunda and the west range behind it.
    p.append(part(box(-9.5, 3.6, 30.0, 41.0), 0, 13.0, 3.5, 'hipped'))
    p.append(part(ring([(-4.8, 41.0), (3.6, 41.0), (3.6, 51.0), (7.1, 60.5), (-5.2, 60.7)]), 0, 13.0, 3.5, 'hipped'))
    # The north range, turned with the road behind it.
    p.append(part(ring([(7.1, 60.5), (10.7, 73.1), (41.8, 63.9), (38.2, 51.4)]), 0, 13.0, 3.5, 'hipped'))
    # The flat-roofed galleries in the middle, with a raised top-lit hall.
    p.append(part(ring([(3.6, 30.0), (10.0, 30.0), (10.0, 13.0), (21.2, 13.0), (26.3, 14.5), (30.7, 27.9),
                        (35.8, 44.2), (36.9, 43.8), (38.2, 51.4), (7.1, 60.5), (3.6, 51.0)]), 0, 10.0))
    p.append(part(ring([(14.0, 58.4), (33.5, 52.7), (30.9, 44.1), (11.4, 49.8)]), 10.0, 13.0))
    # The northeast wing toward the gardens, tiled, with its round end.
    p.append(part(ring([(26.3, 14.5), (50.0, 7.5), (54.0, 21.0), (30.7, 27.9)]), 0, 13.0, 3.5, 'hipped'))
    p.append(part(ring([(54.0, 21.0), (55.4, 20.2), (57.0, 19.0), (57.9, 17.6), (58.6, 15.9), (58.8, 13.8), (58.6, 12.2),
                        (57.8, 10.4), (56.7, 9.1), (55.5, 8.1), (53.8, 7.3), (51.8, 7.2), (50.0, 7.5)]), 0, 6.0))
    # The low curved covered walk between the villa and the northeast wing.
    p.append(part(ring([(4.1, 2.9), (10.7, 2.8), (10.6, 2.1), (9.9, 1.9), (9.2, 1.4), (9.1, 0.6), (9.2, -0.4), (9.6, -0.9),
                        (10.5, -1.2), (13.5, -0.5), (15.6, 1.0), (16.8, 3.4), (17.4, 6.1), (18.3, 7.2), (20.0, 9.2),
                        (20.8, 10.6), (21.2, 13.0), (4.1, 13.0)]), 0, 4.5))

    # The ground the museum covers, as OpenStreetMap outlines it, in metres east and north of the pin.
    outline = [(7.1, 60.4), (10.7, 73.1), (18.7, 71.1), (18.4, 69.9), (31.0, 66.1), (31.3, 67.1), (41.8, 63.9), (38.0, 51.2),
               (38.8, 50.9), (36.9, 43.8), (35.8, 44.2), (30.7, 27.9), (54.0, 21.0), (55.4, 20.2), (57.0, 19.0), (57.9, 17.6),
               (58.6, 15.9), (58.8, 13.8), (58.6, 12.2), (57.8, 10.4), (56.7, 9.1), (55.5, 8.1), (53.8, 7.3), (51.8, 7.2),
               (50.0, 7.5), (48.8, 3.7), (45.3, 4.8), (46.3, 8.6), (26.3, 14.5), (25.3, 10.7), (21.9, 11.6), (22.1, 12.8),
               (21.2, 13.0), (20.8, 10.6), (20.0, 9.2), (18.3, 7.2), (17.4, 6.1), (16.8, 3.4), (15.6, 1.0), (13.5, -0.5),
               (10.5, -1.2), (9.6, -0.9), (9.2, -0.4), (9.1, 0.6), (9.2, 1.4), (9.9, 1.9), (10.6, 2.1), (10.7, 2.8),
               (4.1, 2.9), (4.1, -4.7), (7.9, -5.0), (7.8, -9.7), (12.1, -9.8), (12.1, -10.9), (15.7, -10.9), (15.3, -22.8),
               (16.6, -22.9), (18.8, -22.9), (18.8, -29.0), (16.4, -28.9), (15.3, -28.9), (14.9, -40.3), (11.4, -40.2),
               (11.3, -41.1), (3.3, -41.1), (3.0, -50.9), (2.7, -50.9), (2.4, -58.2), (6.6, -58.2), (6.4, -67.5),
               (1.5, -67.3), (1.4, -72.2), (-6.8, -72.0), (-6.7, -67.0), (-11.5, -66.9), (-11.4, -57.8), (-7.3, -57.7),
               (-7.1, -50.7), (-7.4, -50.7), (-7.1, -40.8), (-10.3, -40.6), (-10.0, -32.7), (-9.0, -32.7), (-8.5, -17.4),
               (-11.7, -17.3), (-11.6, -9.3), (-5.9, -9.5), (-5.7, -3.9), (-4.8, -3.9), (-4.7, 3.3), (-10.2, 3.4),
               (-10.1, 12.5), (-5.5, 12.3), (-5.5, 13.8), (-7.2, 15.3), (-8.4, 16.9), (-11.3, 17.1), (-11.0, 27.1),
               (-8.4, 27.0), (-6.9, 28.8), (-5.0, 30.1), (-5.0, 31.6), (-9.6, 31.7), (-9.3, 40.9), (-4.4, 41.0),
               (-4.3, 50.3), (-5.5, 50.2), (-5.2, 60.7)]
    o = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in outline]
    # Its mark: the villa's garden front, chimneys over the hipped roof, a row of windows, the five-arch loggia.
    mark = ['..#.....#..',
            '..#######..',
            '.#########.',
            '###########',
            '#.##.#.##.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the gardens, as in the photographs: the camera looks west at the garden front.
    return {'o': [o + [o[0]]], 'p': p, 'v': 270, 'g': mark}
