"""mudel, Museum van Deinze en de Leiestreek, Lucien Matthyslaan 3-5, Deinze: white brick, one tall storey, opened in 1981 (mudel.be).

The rooms step back from each other in plan under one level roof; a glazed lantern stands over the middle.
Measured: plan from OpenStreetMap; heights from the Flemish 1 m surface model (2013-2015): roof 6.4 m, entrance porch 3 m,
lantern about 10.5 m. Photographs from the entrance path and the garden show the same.
Estimated: the lantern's exact shape (the surface model reads through its glass).
Left out: the solar panels, sculptures, and the low building at no. 7 behind the museum.
`along` runs east (bearing 95.7), `out` runs south, away from the entrance, measured from the record's pin.
"""


def draw(h):
    s = h.site(95.7, 50.981297, 3.525561)
    P = h.part
    ring = [(-42.8, -34), (-29.3, -33.6), (-29.2, -21.6), (-17.3, -21.5), (-17.2, -5.6), (-6.6, -5.6), (-6.6, -3.8), (5.2, -3.8), (5.2, -11.5), (17.6, -11.8),
            (17.7, -8.4), (19.2, -8.4), (19.4, 34.5), (5.7, 34.6), (5.6, 40.3), (-7, 40.3), (-6.9, 32.8), (-18.7, 32.9), (-18.7, 16.6), (-24.6, 16.6),
            (-24.5, 17.5), (-30.6, 17.7), (-30.7, 4.7), (-36.7, 4.6), (-36.7, 5.6), (-42.4, 5.7)]
    p = [P(s.ring(ring), 0, 6.4),
         P(s.box(-.9, 5.2, -13.7, -3.8), 0, 3),
         P(s.box(-6.5, 3, 4, 13.2), 6.4, 10.5, 4.1, 'pyramidal')]
    out = ring[:7] + [(-.8, -3.8), (-.9, -13.7), (5.2, -13.7)] + ring[8:]
    # The white walls either side of the entrance, the lantern over them.
    mark = ['......#....',
            '.....###...',
            '#####......',
            '###########',
            '###########',
            '#####...###',
            '#####.#.###',
            '#####.#.###']
    return {'o': [s.ring(out)], 'p': p, 'v': 215, 'g': mark}
