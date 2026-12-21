"""The Kitchen, 512 West 19th Street, Chelsea, New York.

The record's address is the Westbeth loft (163B Bank Street) that The Kitchen uses while its own building is
renovated; by the organisation rule it is drawn at its home, 512 West 19th Street, which it has occupied since 1986,
bought in 1987 and has to itself (theatre, gallery and offices on all three floors; The Kitchen's 512w19 site).
The building is a 1920s ice house, later a film studio and artists' studios: a tall, nearly windowless box of buff
brick, three very tall storeys, a lower brick band of about 7 m with the entrance, diamond-patterned panels above,
and a plain brick parapet over a stone cornice.

Sources: OpenStreetMap way 264627630 (addr 512 West 19th Street, wikidata Q1796286, height 21.1 m); two Commons
photographs of the north (street) front ("The Kitchen 512 West 19th Street.jpg", "The Kitchen.jpg").
Published: the outline and 21.1 m height (OSM), three storeys (The Kitchen). Estimated from the photographs: the
cornice at about 19.6 m with the parapet above it, the base band at 7 m.
The renovation by Rice+Lipka (filed 2022) adds an enclosed rooftop area; that work is not finished and is not drawn.

`along` runs WNW with West 19th Street (bearing 299) from the lot's east-rear corner; `out` runs NNE, from the rear
lot line (0) to the street front (28 m). The front faces NNE, so the camera looks along 209.
"""


def draw(h):
    s = h.site(299, 40.7452382, -74.0068812)
    W, D = 15.4, 28.0
    o = s.box(0, W, 0, D)
    t = 0.45          # parapet wall thickness
    p = [
        h.part(s.box(0, W, 0, D), 0, 7.0),                      # base band with the entrance
        h.part(s.box(0, W, 0, D), 7.0, 19.6),                   # the tall upper storeys, up to the cornice
        h.part(s.box(-0.15, W + 0.15, D - 0.3, D + 0.15), 19.3, 19.7),   # stone cornice on the front
        # parapet walls round the roof
        h.part(s.box(0, W, D - t, D), 19.6, 21.1),
        h.part(s.box(0, W, 0, t), 19.6, 21.1),
        h.part(s.box(0, t, 0, D), 19.6, 21.1),
        h.part(s.box(W - t, W, 0, D), 19.6, 21.1),
    ]
    g = [
        '.#########.',
        '.#.......#.',
        '.#.#.#.#.#.',
        '.#..#.#..#.',
        '.#.#.#.#.#.',
        '.#..#.#..#.',
        '.#.#.#.#.#.',
        '###########',
        '.#...#...#.',
        '.#..###..#.',
        '.#..###..#.',
    ]
    return {'o': [o], 'p': p, 'v': 209, 'g': g}
