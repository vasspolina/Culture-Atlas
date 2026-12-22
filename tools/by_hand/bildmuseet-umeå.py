"""Bildmuseet, Umeå Arts Campus, Östra Strandgatan 30 B, Umeå (Henning Larsen Architects with White arkitekter,
opened 19 May 2012).

A plain tower clad in Siberian larch, standing by the Ume river at the campus's south-east corner, with windows set at
random in its four faces. Its roof is flat: the photographs show straight top edges on every side, so OpenStreetMap's
"gabled" roof is not drawn. The low timber ramp that climbs from the riverside path to the campus plaza beside the
tower is landscape and is not drawn either.

Sources: OpenStreetMap way 203876134 "Bildmuseet" and its building part 1554547755 (height 35, nine levels, gabled),
whose outline, about 22 by 21 m, lies between the Designhögskolan to the north and the Arkitekthögskolan to the east,
and matches the near-square face in the photographs; it is kept as it is. Photographs seen: Wikimedia Commons
"Bildmuseet 01" (from the riverside path), "Bildmuseet 02" (from the plaza steps), "Bildmuseet February 2013",
"Bildmuseet, Umeå" (entrance) and two interior views from 2016. Published: 36 m high, seven floors counting a lower
ground floor, the three largest galleries 5.5 m high (Swedish Wikipedia). Estimated: nothing beyond the outline taken
from OpenStreetMap; the face width measured on "Bildmuseet February 2013" against the 36 m height comes to about 23 m,
which agrees with it.

No frame is needed: the outline is OpenStreetMap's, in [lon, lat]. Its long sides run east-south-east (bearing about
117) and the short sides north-north-east; the river face looks south-south-west.
"""


def draw(h):
    # OpenStreetMap's outline (way 203876134), in [lon, lat].
    ring = [[20.276007, 63.820288], [20.276202, 63.820454], [20.276606, 63.820362], [20.276411, 63.820196],
            [20.276007, 63.820288]]
    p = [h.part(ring, 0, 36.0, 0, 'flat')]
    # Its mark: the tall larch box with windows scattered over its face.
    mark = ['#######',
            '###.###',
            '#######',
            '#.###.#',
            '#######',
            '..##.##',
            '#######',
            '##.##.#',
            '#######',
            '..##...']
    # From the riverside path to the south-west, looking north-east at the river face and the west face.
    return {'o': [ring], 'p': p, 'v': 45, 'g': mark}
