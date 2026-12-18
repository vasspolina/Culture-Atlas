"""National Museum of Ghana, Barnes Road, Adabraka, Accra (Denys Lasdun and Lindsay Drake; built by the Gold Coast
Public Works Department; opened 5 March 1957; restored 2015 to 2022).

Sources: the building's Wikipedia article (concrete; saw-toothed windows; a low, saucer-shaped aluminium dome over the
hall beyond the porte cochere); three photographs from the entrance drive on Wikimedia Commons ("National Museum of
Ghana.jpg", "Main entrance of National Museum of Ghana.jpg", "Museum2.jpg", all 2012), which show one storey under a
deep dark fascia, a flat canopy over the drive at the door, a carved relief wall beside it, and the saucer dome on a
glazed drum rising behind; and Esri World Imagery, on which OpenStreetMap's outline (way 187124244, "National
Museum") lies well. From above the hall is a flat-roofed six-sided block, pointed to the north and west, with the dome
in its southern half and the canopy running south from its south front across the drive; a long gabled block stands
to the northwest, joined by a small link.
No heights are published. Estimated: the hall roof 4.6 m (the doors about 3 m high, the fascia above them), the drum's
glass to 6.6 m and its eave 7.5 m, the dome's crown 10 m, the canopy 3.4 to 4.4 m, the gabled block 3.6 m at the
eaves and 6.2 m at the ridge. The dome's diameter, about 27 m, and its place are measured on the aerial view; the
outlines are OpenStreetMap's.
`along` runs east along the south front; `out` runs south, towards the drive and the entrance; the origin is the pin.
"""


def draw(h):
    s = h.site(90)
    part = h.part

    def ring(pts):
        """A ring from points given in metres east and north of the pin."""
        return s.ring([(e, -n) for e, n in pts])

    p = []
    # The hall: one storey of white walls under a deep dark fascia that overhangs them by about a metre.
    hall = [(-10.9, 11.8), (-16.3, -10.2), (-6.4, -32.5), (2.2, -32.5), (11.8, -32.0), (18.9, -10.5), (1.6, 25.1)]
    ce, cn = sum(e for e, n in hall) / len(hall), sum(n for e, n in hall) / len(hall)
    p.append(part(ring(hall), 0, 3.9))
    p.append(part(ring([(ce + (e - ce) * 1.05, cn + (n - cn) * 1.05) for e, n in hall]), 3.9, 4.6))
    # The drum over the middle of the hall, in its southern half: a set-back band of glass, then a solid ring under
    # the eave of the saucer dome, which overhangs it.
    de, dn = 2.4, -8.0
    p.append(part(s.circle(de, -dn, 12.0), 4.6, 6.6))
    p.append(part(s.circle(de, -dn, 12.8), 6.6, 7.5))
    p.append(part(s.circle(de, -dn, 13.6), 7.5, 10.0, 2.5, 'dome'))
    # The porte cochere: a flat canopy running south from the door across the drive, on a pier and the relief wall.
    p.append(part(ring([(2.2, -32.5), (2.8, -40.8), (6.1, -43.2), (8.4, -42.6), (11.8, -32.0)]), 3.4, 4.4))
    p.append(part(ring([(2.6, -40.0), (8.2, -42.5), (8.6, -41.5), (3.0, -39.0)]), 0, 3.4))
    p.append(part(ring([(9.6, -35.6), (10.4, -35.6), (10.4, -34.8), (9.6, -34.8)]), 0, 3.4))
    # The link to the north and the long gabled block to the northwest.
    p.append(part(ring([(-15.4, 18.0), (-7.3, 18.9), (-6.4, 12.1), (-10.9, 11.8), (-16.0, 13.9)]), 0, 4.0))
    p.append(part(ring([(-15.3, 23.4), (-16.2, 27.2), (-55.1, 21.9), (-53.6, 10.2), (-16.0, 13.9), (-15.4, 18.0)]),
                  0, 6.2, 2.6, 'gabled'))
    # The ground covered, as OpenStreetMap outlines it.
    outline = [(-15.4, 18.0), (-7.3, 18.9), (-6.4, 12.1), (-10.9, 11.8), (-16.3, -10.2), (-6.4, -32.5), (2.2, -32.5),
               (2.2, -33.1), (2.8, -40.8), (6.1, -43.2), (8.4, -42.6), (11.8, -32.0), (18.9, -10.5), (1.6, 25.1),
               (-15.3, 23.4), (-16.2, 27.2), (-55.1, 21.9), (-53.6, 10.2), (-16.0, 13.9)]
    o = ring(outline)
    # Its mark: the saucer dome on its drum above the long dark fascia and the saw-toothed windows.
    mark = ['...#####...',
            '.#########.',
            '..#######..',
            '###########',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########']
    # Seen from the entrance drive to the south, as in the photographs: the camera looks north, a little east.
    return {'o': [o], 'p': p, 'v': 15, 'g': mark}
