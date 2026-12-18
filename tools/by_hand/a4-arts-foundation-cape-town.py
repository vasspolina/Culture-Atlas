"""A4 Arts Foundation, 23 Buitenkant Street, District Six, Cape Town (a 19th-century warehouse, later a clothing
outlet; restored for A4, opened 2017).

The building is OpenStreetMap way 704132153 (three levels), between the blue two-storey No. 21 to the north and the
corner buildings on Albertus Street to the south, across Albertus Street from the District Six Museum. Sources: two
Wikimedia Commons photographs taken from across Buitenkant Street in July 2018 ("A4 Arts Foundation CT tight jeh.jpg",
"A4 Arts Foundation Buitenkamt St environs jeh.jpg"), Esri aerial imagery, and A4's own history page (photos of the
top floor under timber roof trusses and of a deck on the top floor at the back). House and Garden (2017) gives
three levels: library, gallery, artists' studios.

Published: three storeys. From the OpenStreetMap outline: frontage 13.1 m, depth 25.8 m. Estimated from the
photographs: a terracotta street front with a cornice at about 11.8 m and a stepped pediment to about 13.6 m; a small
grey box behind the parapet at the south end. Estimated from the aerial view: two pitched roofs side by side, ridges
running back from the street, over the front 19 m; behind them a lower two-storey part whose roof is the deck.
`along` runs up Buitenkant Street (northeast) from the south front corner; `out` runs back from the street into the
block (southeast).
"""
import math


def draw(h):
    s0 = [18.4239436, -33.9274393]     # front corner, south
    s1 = [18.4240382, -33.9273514]     # front corner, north
    k = math.cos(math.radians(s0[1])) * 111320
    bearing = math.degrees(math.atan2((s1[0] - s0[0]) * k, (s1[1] - s0[1]) * 111320))
    s = h.site(bearing, s0[1], s0[0])
    part = h.part
    W, D, F = 13.1, 25.8, 19.0          # frontage, depth, depth of the three-storey front block
    p = []
    # The three-storey block under the pitched roofs: two roofs side by side, ridges running back from the street.
    p.append(part(s.box(0, W, 0.5, F), 0, 11.0))
    p.append(part(s.box(0, W / 2, 0.5, F), 11.0, 13.2, 2.2, 'gabled'))
    p.append(part(s.box(W / 2, W, 0.5, F), 11.0, 13.2, 2.2, 'gabled'))
    # The street front: a parapet to the cornice, then the stepped pediment.
    p.append(part(s.box(0, W, 0, 0.6), 0, 11.8))
    p.append(part(s.box(1.4, W - 1.4, 0, 0.5), 11.8, 12.7))
    p.append(part(s.box(3.6, W - 3.6, 0, 0.5), 12.7, 13.6))
    # The grey box that shows above the parapet at the south end.
    p.append(part(s.box(0.4, 1.9, 1.0, 3.0), 11.0, 14.2))
    # The back: two storeys whose roof is the deck on the top floor, with a parapet round it.
    p.append(part(s.box(0, W, F, D), 0, 7.6))
    p.append(part(s.box(0, W, D - 0.4, D), 7.6, 8.7))
    p.append(part(s.box(0, 0.4, F, D), 7.6, 8.7))
    p.append(part(s.box(W - 0.4, W, F, D), 7.6, 8.7))
    o = s.box(0, W, 0, D)
    # The street front: the stepped pediment over three rows of windows, the arched doors below.
    mark = ['...#####...',
            '.#########.',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########',
            '##.####..##',
            '##.####..##']
    # Seen from across Buitenkant Street, as in the photographs: the camera looks southeast at the street front.
    return {'o': [o], 'p': p, 'v': round((bearing + 90) % 360), 'g': mark}
