"""Sinuiju Art Gallery (North Pyongan Provincial Art Gallery), south-east side of the square west of Kim Il Sung
Square, Sinuiju (founded 1968; architect and building date not published).

A two-storey block in a shallow U on the square: a long front range between two end wings that run back from it,
all under hipped roofs, the middle of the front set back behind a ground-floor loggia of square piers carrying a
flat canopy over the entrance steps, and a low flat-roofed block in the court behind. Sources: OpenStreetMap way
207106559 (named 평안북도미술창작사, tagged tourism=museum, traced from Bing), which is the outline used here;
Esri World Imagery at zoom 19, which shows the hipped U, the court and the low block in it; and one photograph of the
entrance (The Rambling Wombat, May 2017, "Sinuiju Cultural Square", picture 3, which places the gallery on the
square's south-east side, with the theatre on its west side, as OpenStreetMap does). Koryo Tours and Koryo Studio show
only the rooms inside. No dimensions or heights are published: the plan (64 m by 33 m) is OpenStreetMap's; the
heights are estimates from the photograph (two storeys, the ground floor raised some 1.2 m on steps, the piers
about 4.4 m) and the roof shapes from the aerial view. The court block's place is read off the aerial view. The
unmapped white buildings that adjoin the two ends in the aerial view are left out, as nothing shows they belong to
the gallery. `along` runs with the front, from its south-west end towards the north-east; `out` runs away from
the square (south-east); the front is at out = 0, its set-back middle at out = 3.6.
"""


def draw(h):
    s = h.site(42.0, 40.0977637, 124.3926823)
    part = h.part
    TOP, ROOF = 13.5, 3.5
    p = []
    # The two end wings and the front range between them.
    p.append(part(s.box(0.0, 12.0, 0.0, 32.4), 0, TOP, ROOF, 'hipped'))
    p.append(part(s.box(52.3, 63.9, -0.2, 33.1), 0, TOP, ROOF, 'hipped'))
    p.append(part(s.box(11.0, 53.3, 3.6, 14.0), 0, TOP, ROOF, 'hipped'))
    # The loggia in front of the set-back middle: its raised floor, the entrance steps, the piers and the canopy.
    p.append(part(s.box(12.0, 52.3, 0.0, 3.6), 0, 1.2))
    p.append(part(s.box(25.0, 39.3, -2.4, 0.0), 0, 0.8))
    n = 8
    for i in range(n):
        a = 12.0 + 40.3 * (i + 0.5) / n
        p.append(part(s.box(a - 0.35, a + 0.35, 0.3, 1.0), 1.2, 5.6))
    p.append(part(s.box(12.0, 52.3, 0.0, 3.6), 5.6, 6.2))
    # The low flat-roofed block in the court behind.
    p.append(part(s.box(16.0, 48.0, 22.0, 33.0), 0, 5.0))
    o = s.ring([(0.0, 0.0), (11.8, 0.0), (11.9, 3.6), (52.3, 3.6), (52.3, -0.2), (63.7, -0.2), (63.9, 33.1),
                (53.1, 33.1), (53.0, 14.0), (48.0, 14.0), (48.0, 33.0), (16.0, 33.0), (16.0, 14.0), (12.1, 14.0),
                (12.1, 32.4), (0.2, 32.4)])
    # Its mark: the hipped end wings either side of the lower loggia of piers.
    mark = ['...........',
            '.##.....##.',
            '###########',
            '###########',
            '###########',
            '##.......##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    # Seen from the square: the front faces north-west, so the camera looks south-east.
    return {'o': [o], 'p': p, 'v': 132, 'g': mark}
