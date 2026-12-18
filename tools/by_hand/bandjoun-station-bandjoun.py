"""Bandjoun Station, Bandjoun, West Region, Cameroon: the art centre built by the artist Barthélémy Toguo on a street
corner on the Bandjoun road, worked on from about 2005 and open to the public from 2013 (inaugurated 2016). Two buildings
stand side by side, their walls clad in Toguo's ceramic mosaics: a museum tower of four levels of about 120 m² each, and
a lower residence with twelve rooms and a studio floor (The Art Newspaper's French edition, 23 Sept 2019, which gives the
house as 23 m high; French Wikipedia gives 25 m and a roof frame in a "double pyramid" after local custom).

Sources: OpenStreetMap way 395604947 ("Bandjoun Station", tourism=museum), a 24 by 13.5 m block on the southwest corner
of a junction, with a lane along its east side; Google satellite imagery, which shows a dark square pyramid roof at the
east end and a red hipped roof at the west end, the forecourt and a walled lawn to the north; one photograph of the north
front from the junction (Contemporary And and The Art Newspaper, courtesy Toguo): on the left the tower, a ground floor
inside a one-storey mosaic front band and three floors above it (the top one with four arched windows), under a
broad-eaved pyramid roof whose flared skirt rises into a steep point; on the right, set back, the residence, two floors
above the band under a hipped roof with one front dormer; on the band's terrace between them Toguo's wooden cage. The
plan is OpenStreetMap's; the 23 m top is published; the tower's 11 by 11 m plan follows from the 120 m² levels; the
other heights (band 5 m, tower eave 16 m, residence eave 12.5 m and ridge 16.5 m) are estimated from the photograph,
counting floors against the tower's height.

`along` runs east along the north front from the building's northwest corner; `out` runs south, into the block.
"""


def draw(h):
    nw = [10.426806, 5.4229318]
    s = h.site(101.0, nw[1], nw[0])
    part = h.part
    ring = [nw, [10.4270195, 5.4228903], [10.4269962, 5.4227716], [10.4267827, 5.4228131], nw]
    p = []
    # The museum tower at the east end, on the corner: four levels, its walls to the eave.
    p.append(part(s.box(13.0, 24.0, 1.5, 12.5), 0, 16.0))
    # Its roof: a flared skirt with broad eaves, then the steep pyramid to the point (the "double pyramid").
    p.append(part(s.box(12.3, 24.7, 0.8, 13.2), 16.0, 17.2, 1.2, 'pyramidal'))
    p.append(part(s.box(13.2, 23.8, 1.7, 12.3), 17.0, 23.0, 6.0, 'pyramidal'))
    # The residence at the west end, set back from the front: two floors over the open ground floor, hipped roof.
    p.append(part(s.box(0.3, 12.6, 3.0, 13.5), 0, 16.5, 4.0, 'hipped'))
    # Its front dormer, on the north slope.
    p.append(part(s.box(5.0, 7.8, 3.0, 5.2), 12.5, 15.0, 1.4, 'gabled'))
    # The one-storey mosaic front band along the whole north side, with the terrace on top between the two.
    p.append(part(s.box(0.0, 24.0, 0.0, 3.2), 0, 5.0))
    # Its mark: the north front, the tower with its pointed roof on the left, the residence on the right, the band below.
    mark = ['..#........',
            '.###.......',
            '#####......',
            '.###..###..',
            '.#.#.#####.',
            '.###.#####.',
            '.#.#.#.#.#.',
            '.###.#####.',
            '###########',
            '#.###.###.#',
            '###########']
    # Seen from the junction to the north: the camera looks south-southwest at the front.
    return {'o': [ring], 'p': p, 'v': 195, 'g': mark}
