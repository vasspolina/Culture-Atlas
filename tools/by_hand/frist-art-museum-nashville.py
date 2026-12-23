"""Frist Art Museum, 919 Broadway, Nashville: the former main post office (Marr & Holman, 1933-34; museum since 2001).

A white marble block in Art Deco / stripped classical dress, from three Wikimedia Commons photographs: "Frist Art
Museum.jpg" (the Broadway front from the east, Union Station's tower beyond), "Frist Center Nashville TN USA.JPG" (the
Broadway front straight on, from across the street) and "U.S. Post Office - Nashville 02.jpg" (the west end: a granite
ground storey under tall two-storey windows and a frieze). The footprint is OpenStreetMap's (way 130905893): about 76 m
along Broadway and 66 m deep, with the two corner pavilions on Broadway standing 1.5 m proud of the front and the back
stepping out in short pieces. No published heights were found: the cornice at about 19 m is estimated from the storeys
in the photographs (a granite ground storey of about 4.5 m, two storeys of tall windows, a frieze band); the penthouse
that rises behind the front east of the middle (about 4.5 m higher) and the lower one west of it (about 3.3 m) are
scaled from the straight-on photograph, their depth estimated. The ground falls toward the railway behind; the model
stands on one level. `along` runs up Broadway toward the east-northeast (bearing 63); `out` runs away from Broadway,
south-southeast; the Broadway front is at out = -33.
"""


def draw(h):
    s = h.site(63)
    part = h.part
    # The footprint as OpenStreetMap maps it, in (along, out).
    ring = [(-38.4, -32.7), (-38.3, -22.0), (-37.9, 22.7), (-37.3, 22.7), (-37.2, 29.2), (-29.7, 29.1), (-29.7, 31.0),
            (-22.3, 30.9), (-22.2, 32.7), (-5.2, 32.6), (-5.3, 30.4), (2.1, 30.4), (2.1, 29.1), (27.2, 28.9), (27.1, 22.0),
            (38.3, 21.9), (37.9, -33.5), (32.0, -33.4), (32.0, -35.2), (20.9, -35.1), (20.9, -33.2), (-21.1, -32.9),
            (-21.1, -34.3), (-32.2, -34.3), (-32.2, -32.8)]
    o = s.ring(ring)
    p = []
    # The main block to the cornice.
    p.append(part(o, 0, 19.0))
    # The two corner pavilions on Broadway, their parapets a little above the cornice.
    p.append(part(s.box(-32.2, -21.1, -34.3, -26.0), 0, 19.8))
    p.append(part(s.box(20.9, 32.0, -35.2, -26.0), 0, 19.8))
    # The penthouses set back behind the front: the higher one east of the middle, the lower, longer one west of it.
    p.append(part(s.box(4.0, 24.0, -30.0, -12.0), 19.0, 23.5))
    p.append(part(s.box(-20.0, 4.0, -30.0, -14.0), 19.0, 22.3))
    # Its mark: the Broadway front, the penthouse over the long row of tall windows between the corner pavilions.
    mark = ['..####.....',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    # Seen from Broadway: the camera looks south-southeast at the front.
    return {'o': [o], 'p': p, 'v': 153, 'g': mark}
