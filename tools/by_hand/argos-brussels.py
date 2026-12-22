"""Argos, centre for audiovisual arts, Rue du Chantier - Werfstraat 13, Brussels (Les Quais district). The record is an
organisation (the non-profit ARGOS, founded 1989); since 1999 it has occupied its own building, a former storage
facility at no. 13 converted in stages into exhibition spaces, a projection room, archive, studios and offices
(argos, "Our history"). OpenStreetMap tags an arts_centre node "Argos" inside the building way 242855630
(addr:housenumber 13, UrbIS 8318465), and Wikidata (Q47144231) puts it at Werfstraat 13, a few metres away.

Sources: the OpenStreetMap outline of no. 13 (a narrow plot, 12.3 m on the street and 30 m deep), Esri World Imagery
over the block (a flat-topped roof the size of the plot, the big glazed hall of no. 1-5 beside it to the east), and
one street photograph, "The argos facade" (Michiel Devijver, on the e-flux directory page): an interwar industrial
front of yellow brick between concrete pilasters, three bays, a glazed entrance in the middle, two upper floors of tall
windows over blue panels, ending in a flat parapet. No published height or date of the warehouse was found.

Published: the address and the use. Taken from the map: the footprint. Estimated from the photograph: three storeys,
the parapet at about 13.5 m (a ground floor of about 5 m, two upper floors of about 4 m); the depth of the higher front
is assumed, and the rear of the building is drawn at the same height as the aerial shows one roof over the plot.

`along` runs north-north-east (bearing 25), from the street into the plot; `out` runs east-south-east along the
Rue du Chantier. The origin is the west corner of the street front.
"""


def draw(h):
    s = h.site(25, 50.8565989, 4.3495130)
    # the mapped outline of no. 13 (OpenStreetMap way 242855630), corners in (along, out)
    plot = s.ring([(0.0, 0.0), (30.24, -0.08), (30.54, 12.45), (-0.22, 12.35)])
    parts = [
        h.part(s.ring([(1.2, 0.0), (30.24, -0.08), (30.54, 12.45), (1.0, 12.35)]), 0, 13.0),  # the warehouse, flat roof
        h.part(s.ring([(0.0, 0.0), (1.2, 0.0), (1.0, 12.35), (-0.22, 12.35)]), 0, 13.6),       # street front, parapet
        h.part(s.box(-0.4, 0.1, 0.0, 0.6), 0, 13.6),                                            # corner pilaster, west
        h.part(s.box(-0.6, -0.1, 11.75, 12.35), 0, 13.6),                                       # corner pilaster, east
        h.part(s.box(-0.5, 0.1, 3.9, 4.5), 0, 13.6),                                            # pilaster left of the middle bay
        h.part(s.box(-0.5, 0.1, 8.1, 8.7), 0, 13.6),                                            # pilaster right of the middle bay
    ]
    return {
        'o': [plot],
        'p': parts,
        'v': 25,
        'g': [
            '###########',
            '#.#.....#.#',
            '#.#.###.#.#',
            '#.#.###.#.#',
            '#.#.....#.#',
            '#.#.###.#.#',
            '#.#.###.#.#',
            '#.#.....#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
