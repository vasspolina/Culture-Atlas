"""German Occupation Museum, Les Houards, Forest, Guernsey: a long low whitewashed cottage under red pantiles, its
door near the south end of the front and a field gun in the yard before it, with the museum's slate-roofed hall
built on behind. Opened in 1966 by Richard Heaume.

Sources: OpenStreetMap's outline (way 539887164, named German Occupation Museum), corrected on its east side from
Esri's aerial view, where the pantile roof is narrower than mapped; Alamy's captioned photographs BDB14G, BJCN1C and
E6DFTK (the front from the yard) and CW1AHH (the north gable with the turret gun on the lawn); Visit Guernsey's page.
Measured: the plan (OpenStreetMap and the aerial view). No height is published.
Estimated from the photographs, taking the doors as 2 m: the cottage's eaves 2.5 m and ridge 5.3 m, its shorter
north part 4.8 m. The hall behind appears in no photograph seen: its 4 m walls and low roof are a guess.
`along` runs north and `out` east; the front faces south-south-west.
"""


def draw(h):
    s = h.site(0)
    part = h.part
    cottage = [(-12.4, -6.7), (-1.3, -24.3), (5.9, -19.8), (-5.2, -2.2)]
    north = [(1.3, -22.6), (6.7, -31.3), (12.2, -27.8), (6.8, -19.1)]
    link = [(-10.5, -2.4), (-2.0, 2.9), (-5.7, 8.7), (-10.4, 5.7)]
    hall = [(-16.9, 16.0), (-1.5, 25.8), (11.4, 5.5), (1.3, -0.9), (-2.0, 2.9), (-5.7, 8.7), (-10.4, 5.7)]
    p = [part(s.ring(cottage), 0, 5.3, 2.8, 'gabled'),
         part(s.ring(north), 0, 4.8, 2.3, 'gabled'),
         part(s.ring(link), 0, 2.8),
         part(s.ring(hall), 0, 5.5, 1.5, 'hipped')]
    o = [(-12.4, -6.7), (-1.3, -24.3), (1.3, -22.6), (6.7, -31.3), (12.2, -27.8), (6.8, -19.1), (5.9, -19.8), (-4.0, -4.0), (1.3, -0.9),
         (11.4, 5.5), (-1.5, 25.8), (-16.9, 16.0), (-10.4, 5.7), (-10.5, -2.4), (-9.1, -4.6)]
    mark = ['...........',
            '..#........',
            '.####.#####',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [s.ring(o)], 'p': p, 'v': 32, 'g': mark}
