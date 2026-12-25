"""Melitopol Museum of Local History, vul. Mykhaila Hrushevskoho 18, Melitopol: the former town house of the merchant
I. Ye. Chernikov, built 1913 with a shop (Singer sewing machines) on the ground floor and two floors of flats above; the
museum has been here since 1967.

Sources: Ukrainian Wikipedia (three storeys, 1913, address); its photograph on Wikimedia Commons of the street front
(seen from the street, autumn): a tall ground floor of shop windows under a red band, two upper floors behind pilasters
with relief panels, a recessed centre with two stacked balconies, a cornice level across the whole front, no roof seen
above it. OpenStreetMap way 113939321 (Hrushevskoho 18, the building the museum's node stands in) gives the footprint,
kept as mapped: a street block about 31 m along the street and 13 to 20 m deep, with a wing along the north side going
back 35 m from the street.

No height is published. Estimated from the photograph: ground floor about 5.5 m, upper floors about 4.2 m each,
cornice about 14.5 m, top of parapet 15 m. The rear block and the north wing are not seen in any photograph: 14 m and
12 m are guesses; the recess of the balcony bays (1.5 m) and their extent are read from the photograph.

Frame: origin at the south-east corner of the street front; `along` runs north (bearing 7) up the street front,
`out` is east, toward Hrushevskoho street, so the front is at out = 0 and the building lies at negative out.
The front faces east; the camera looks west.
"""


def draw(h):
    s = h.site(7, 46.8450006, 35.3815213)
    P = h.part
    outline = s.ring([(21.3, -35.0), (21.2, -20.7), (11.9, -20.7), (11.9, -18.9), (3.7, -19.0), (3.7, -12.8),
                      (0.1, -12.8), (0.0, 0.0), (30.9, 0.2), (31.1, -34.9)])
    parts = [
        # street block, south and north of the balcony bays
        P(s.box(0, 14.3, -12.8, 0), 0, 15),
        P(s.box(22.8, 31.0, -12.8, 0.2), 0, 15),
        # balcony bays: shop floor at the front, upper floors set back behind two balconies
        P(s.box(14.3, 22.8, -12.8, 0.1), 0, 5.5),
        P(s.box(14.3, 22.8, -12.8, -1.5), 5.5, 15),
        P(s.box(14.3, 22.8, -1.5, 0.1), 5.5, 6.2),
        P(s.box(14.3, 22.8, -1.5, 0.1), 9.7, 10.4),
        P(s.box(14.3, 22.8, -1.5, 0.1), 14.0, 15),
        # cornice band along the whole front
        P(s.box(0, 31.0, 0, 0.5), 13.8, 14.5),
        # shop-floor band (the red base)
        P(s.box(0, 31.0, 0, 0.3), 0, 5.5),
        # rear of the street block
        P(s.ring([(3.7, -12.8), (3.7, -19.0), (11.9, -18.9), (11.9, -20.7), (21.2, -20.7), (21.2, -12.8)]), 0, 14),
        # wing along the north side, back from the street
        P(s.ring([(21.2, -12.8), (21.2, -20.7), (21.3, -35.0), (31.1, -34.9), (31.0, -12.8)]), 0, 12),
    ]
    mark = [
        '###########',
        '#.#.#.#.#.#',
        '#.........#',
        '#.#.###.#.#',
        '#...#.#...#',
        '#.#.###.#.#',
        '#.........#',
        '###########',
        '#.##.#.##.#',
        '#.##.#.##.#',
        '###########',
    ]
    return {'o': [outline], 'p': parts, 'v': 277, 'g': mark}
