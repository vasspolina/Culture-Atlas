"""Frac des Pays de la Loire, La Fleuriaye, Carquefou. Jean-Claude Pondevie, opened September 2000.

A pure box clad in red-brown bakelised wood, cut through its whole height by a glazed slot (the "faille vitrée")
along its axis; on the north end a suspended raw-concrete canopy shelters the glazed entrance hall. Ground floor:
hall, exhibition hall (420 m², top-lit), conference room, documentation; first floor offices; basement stores
(600 m², not drawn).

Sources: OpenStreetMap way 129161665 (architect Jean-Claude Pondevie, height 8; cadastre outline, used as `o` and for
every position here); the Frac's teaching sheet "L'architecture du Frac" (photograph from the south-east, text on the
slot, the north canopy, the floors); the Frac's 25-year press release (2025; photograph of the north entrance front:
a narrow box on the left, the dark glazed slot with a concrete pier, the wide box on the right with the canopy over
the glazed hall, a pale lower volume at the far right).
Published: the 8 m height (OSM tag), the outline, the floor areas. Estimated from the photographs: 8.5 m for the wide
box, 8 m for the narrow one, the canopy at about 3.5 m, 3 m deep and 7 m wide, and 7 m for the west annex with the
rounded corner (only its north end is seen, at the far right of the entrance photograph).

Frame: bearing 29.5 at the pin; `along` runs NNE with the long sides (+ towards the north entrance front),
`out` runs ESE. The slot lies at out 6.2..8.0, splitting a 7 m-wide east box from an 18 m-wide west box.
"""


def draw(h):
    s = h.site(29.5)
    P = h.part
    o = [s.ring([(-16.0, -11.7), (-15.8, 6.2), (-11.7, 6.1), (-11.7, 7.9), (-15.8, 8.0), (-15.8, 14.9),
                 (16.9, 14.7), (16.9, 8.0), (12.9, 7.9), (12.9, 6.2), (14.7, 6.3), (14.5, 4.7), (16.3, 4.6),
                 (16.2, -2.5), (16.9, -2.5), (16.8, -11.9), (9.4, -11.9), (9.4, -13.0), (12.0, -13.1),
                 (13.6, -14.1), (13.8, -15.0), (13.1, -16.6), (11.3, -17.3), (0.1, -17.2), (0.1, -13.2),
                 (3.6, -13.1), (3.5, -11.9)])]
    p = [
        # wide west box: hall, exhibition hall, offices above
        P(s.ring([(-16.0, -11.8), (16.85, -11.8), (16.9, -2.5), (16.2, -2.5), (16.3, 4.6), (14.5, 4.7),
                  (14.7, 6.2), (-15.8, 6.2)]), 0, 8.5),
        # the glazed slot, recessed 4 m at both ends
        P(s.box(-11.7, 12.9, 6.2, 8.0), 0, 8.5),
        # narrow east box
        P(s.box(-15.8, 16.9, 8.0, 14.8), 0, 8.0),
        # west annex with the rounded corner
        P(s.ring([(0.1, -11.8), (9.4, -11.8), (9.4, -13.0), (12.0, -13.1), (13.0, -13.6), (13.6, -14.1),
                  (13.8, -15.0), (13.5, -15.9), (13.1, -16.6), (12.3, -17.2), (11.3, -17.3), (0.1, -17.2)]), 0, 7.0),
        # suspended concrete canopy over the glazed entrance hall (north)
        P(s.box(16.9, 19.9, -1.0, 6.2), 3.3, 3.7),
    ]
    g = ["###.#######",
         "###.#######",
         "###.#######",
         "###.#######",
         "###.#######",
         "###.....###",
         "###.....###"]
    return {'o': o, 'p': p, 'v': 209.5, 'g': g}
