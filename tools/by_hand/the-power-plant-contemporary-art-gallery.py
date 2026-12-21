"""The Power Plant Contemporary Art Gallery, 231 Queens Quay West, Harbourfront Centre, Toronto: the 1926 powerhouse
that heated and cooled the Toronto Terminal Warehouse (now Queen's Quay Terminal), converted for the gallery by Peter
Smith of Lett/Smith Architects and opened 1 May 1987, with its brick smokestack lettered THE POWER PLANT.

The record is the gallery organisation (The Art Gallery at Harbourfront). It occupies one building with the
Harbourfront Centre Theatre, the former Ice House of 1926 rebuilt in 1987 with a glazed envelope; OpenStreetMap maps
the two as one outline (way 35893777, named The Power Plant, Wikidata Q7757923), and the pin stands inside it, on the
gallery's south block. The whole outline is drawn here, theatre included, since it is one building; no other drawing
in tools/by_hand covers it.
Sources: English Wikipedia and the gallery's history page (dates, architect, the Ice House); photographs on Wikimedia
Commons (from the lawn north-east of the building, 2019 and 2023: the theatre's glass lobby under a sloping glazed
roof wrapping a tall brick box, the low brick gallery and the stack behind; from the west, 2022: the gallery's
two-storey brick front, a grey louvred block behind it and a plant housing on its roof; the stack close up, with its
flared cap); Esri World Imagery from above (the theatre's glass band on the north and east, the box's roof, the
skylit middle block, the gallery's roof and the stack's shadow between them).
Published: none of the heights. Estimated from the photographs: the glass lobby's eaves 8 m with its sloping roof to
12 m, the theatre's brick box 20 m, the louvred middle block 13 m, the gallery 9.5 m with a plant housing to 12.5 m,
the stack about 40 m (about four times the gallery's wall in the 2019 photograph, matching its shadow), some 3.8 m
across at the foot. The footprint is the mapped outline, which matches the aerial view.
`along` runs with Queens Quay from the outline's north-west corner east-north-east; `out` runs square to it,
south-south-east towards the lake: the theatre at out 0 to 22, the middle block to 40, the gallery to 73.5.
"""


def draw(h):
    NW = [-79.3823551, 43.6386686]          # north-west corner of the mapped outline, on Queens Quay
    s = h.site(74.0, NW[1], NW[0])
    part = h.part
    mapped = [[-79.3823551, 43.6386686], [-79.3819144, 43.6387606], [-79.3818358, 43.6385781],
              [-79.3818873, 43.6385649], [-79.3818688, 43.6385165], [-79.3818115, 43.6383670],
              [-79.3818019, 43.6383702], [-79.3816982, 43.6381182], [-79.3821594, 43.6380678],
              [-79.3822689, 43.6383326], [-79.3821627, 43.6383510], [-79.3821855, 43.6384103],
              [-79.3822182, 43.6384954], [-79.3822677, 43.6384832], [-79.3823551, 43.6386686]]
    outline = [[[round(x, 7), round(y, 7)] for x, y in mapped]]
    # the gallery: the south part of the mapped outline, from the west notch at out 38 to the lake end
    gallery = s.ring([(-3.6, 37.9), (5.2, 38.3), (5.2, 31.4), (33.0, 31.4), (32.8, 44.3), (33.7, 44.2),
                      (34.0, 73.5), (-3.3, 68.6)])
    p = [
        # Harbourfront Centre Theatre (the Ice House): glass lobby with its sloping glazed roof
        part(s.ring([(0, 0), (37.0, -0.1), (37.4, 21.2), (33.0, 21.5), (5.3, 21.6), (1.1, 21.8)]), 0, 8.0),
        part(s.box(1.5, 35.8, 1.2, 20.6), 8.0, 9.4),
        part(s.box(3.2, 34.3, 2.4, 20.6), 9.4, 10.7),
        part(s.box(4.9, 32.8, 3.6, 20.6), 10.7, 12.0),
        # its tall brick box rising out of the glass
        part(s.box(6.5, 31.5, 4.8, 26.0), 0, 20.0),
        # the middle block: brick below, grey louvred cladding above
        part(s.box(5.2, 33.0, 21.6, 38.0), 0, 13.0),
        # the gallery, the 1926 powerhouse, and the plant housing on its roof
        part(gallery, 0, 9.5),
        part(s.box(8.0, 26.0, 40.0, 50.0), 9.5, 12.5),
        # the smokestack: shaft, neck and flared cap
        part(s.circle(28.5, 44.0, 1.9, 24), 0, 13.0),
        part(s.circle(28.5, 44.0, 1.75, 24), 13.0, 37.0),
        part(s.circle(28.5, 44.0, 1.55, 24), 37.0, 38.2),
        part(s.circle(28.5, 44.0, 1.85, 24), 38.2, 40.0),
    ]
    # Its mark: the lettered stack beside the theatre's brick box over its glass lobby.
    mark = ['.#.........',
            '.#.........',
            '.#.........',
            '.#.........',
            '.#..######.',
            '.#..######.',
            '.#..######.',
            '.#.########',
            '###########',
            '##.#.#.#.##',
            '###########']
    # Seen from the lawn north-east of the building, looking south-west: the theatre's glass and box in front,
    # the gallery and its stack behind on the left.
    return {'o': outline, 'p': p, 'v': 235, 'g': mark}
