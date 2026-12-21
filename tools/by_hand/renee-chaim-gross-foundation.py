"""Renee & Chaim Gross Foundation, 526 LaGuardia Place, New York.

The record is an organisation, but it occupies one building of its own: the sculptor Chaim Gross and Renee Gross
bought the house in 1963 and lived and worked there, and the foundation now opens it as a house museum (studio on
the ground floor, exhibition and living floors above). OpenStreetMap carries a museum node with the foundation's name
(wikidata Q24259668) exactly at the pin, inside building way 248234577 (526 La Guardia Place, NYC BIN 1008645).

The foundation's own page calls it a four-storey brick building of 1873 (Joseph M. Dunn), with a ground-floor
storefront; Wikipedia gives an 1830s townhouse made over as a loft in the 1880s. The 1962-63 conversion was by
Arthur Malsin and Don Reiman with Gross. Sources: rcgrossfoundation.org (historic townhouse page), Wikipedia,
OpenStreetMap, Bing aerial imagery (z20), which shows a flat roof with a small bulkhead and the mapped outline
sitting on the house between its two neighbours.

Published: four storeys. From the city's mapping (OSM `height`, NYC LiDAR): 17.2 m to the roof. Estimated: the
cornice band (0.8 m deep, 0.4 m proud of the front) and the roof bulkhead (about 3 by 3 m, 2.5 m high), placed from
the aerial view. The footprint (8 m of front, 20 m deep) is the mapped one, which matches the aerial view.

`along` runs north-north-east along the LaGuardia Place front from its south corner; `out` runs square to it,
positive towards the street (east-south-east), so the house lies at negative `out`.
"""

RING = [[-73.9988173, 40.7284237], [-73.9989139, 40.728471], [-73.9989655, 40.7284963], [-73.9990031, 40.7285147],
        [-73.9990169, 40.7285215], [-73.9989658, 40.7285817], [-73.9987663, 40.728484], [-73.9988173, 40.7284237]]


def draw(h):
    s = h.site(32.7, 40.7284237, -73.9988173)
    front = 8.0    # length of the LaGuardia Place front
    p = [
        h.part(RING, 0, 16.4),                              # the four-storey brick house
        h.part(s.box(0, front, -20.05, 0), 16.4, 17.2),      # top band and parapet over the whole roof
        h.part(s.box(0, front, -0.6, 0.4), 15.9, 17.4),     # front cornice, proud of the facade
        h.part(s.box(2.5, 5.5, -12.5, -9.5), 17.2, 19.7),   # stair bulkhead on the roof
    ]
    g = [
        '..#######..',
        '.#########.',
        '.#.#.#.#.#.',
        '.#########.',
        '.#.#.#.#.#.',
        '.#########.',
        '.#.#.#.#.#.',
        '.#########.',
        '.#.......#.',
        '.#.......#.',
        '.#########.',
    ]
    return {'o': [RING], 'p': p, 'v': 302.7, 'g': g}
