"""Hangar - Centro de Investigação Artística, Lisbon: Rua Damasceno Monteiro 12, Graça (architect and date of the
building unknown; Hangar opened here in 2015, run by the cultural association XEREM).

The record is an artist-run organisation; by the organisation rule it is drawn as the building it occupies. FIELD
(issue 6, 2017) calls it a three-storey building with a blackboard at its entrance; OpenStreetMap puts the Hangar node
(9689357121, amenity arts_centre, Rua Damasceno Monteiro 12) inside way 1080587109, a narrow block on the north side
of the street between nos. 10 and 14, and the record's pin sits on that block too.

Sources: OpenStreetMap way 1080587109 (kept as the outline; tagged 4 levels, no address) and node 9689357121; FIELD
(three storeys); Time Out Lisboa's photograph of the exhibition hall (a ground-floor hall with a large folding garage
door); Google and Esri aerial imagery (zoom 21 and 19): a flat roof laid out as a terrace with terracotta tiles and
planters, crossed front to back by three narrow white strips, read as skylights. No photograph of the street front
was found. Published: the outline and the three storeys (FIELD). Estimated: the height, 10.5 m (a tall garage floor
of about 4 m and two upper floors of about 3.2 m, against OSM's four levels), the skylights 0.8 m high and 1.5 m wide.

Frame: the site sits at the south-west corner of the outline; `along` runs east-south-east down the street front
(bearing 103), `out` runs south, so the building lies at negative `out`.
"""

LAT, LON = 38.7185055, -9.1323841   # south-west corner, on the street front


def draw(h):
    s = h.site(103, LAT, LON)
    P = h.part
    o = [[[-9.1321716, 38.718518], [-9.1321752, 38.7185037], [-9.1321875, 38.7184702], [-9.1323841, 38.7185055],
          [-9.1323557, 38.7185831], [-9.1323233, 38.7185701], [-9.1323277, 38.7185558], [-9.1322146, 38.7185188],
          [-9.1322093, 38.7185277], [-9.1321716, 38.718518]]]
    parts = [P(o[0], 0, 10.5)]
    # three skylights crossing the roof terrace from front to back
    for a in (4.1, 8.7, 13.4):
        parts.append(P(s.box(a - 0.75, a + 0.75, -0.8, -5.4), 10.5, 11.3, 0.6, 'gabled'))
    g = ["...........",
         "###########",
         "#.#.#.#.#.#",
         "###########",
         "#.#.#.#.#.#",
         "###########",
         "#......####",
         "#......#.##",
         "#......#.##",
         "###########",
         "..........."]
    # the camera looks north-north-east at the street front, which faces south-south-west
    return {'o': o, 'p': parts, 'v': 13, 'g': g}
