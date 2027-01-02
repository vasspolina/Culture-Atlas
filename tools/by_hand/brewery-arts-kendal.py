"""Brewery Arts, 122a Highgate, Kendal: the former brewery behind Highgate, with the cinema block against the hill.

Outline: OpenStreetMap way 71307135, drawn in to the walls the lidar and the aerial show (the mapped line takes in
the terrace in front). Heights: Environment Agency 1 m lidar, laid on the outline with a shift of 1 m, measured from the
garden in front: twin gables 11.1 and 11.4 m, high block 14.2 m, theatre roof 8.5 m, east range 6.3 m, cinema ridge
17.4 m. The ground at the cinema is 3 to 8 m above the garden, which the drawing leaves out, so that block looks
taller than it is. Checked on photographs from the garden. Left out: the brewery chimney, outside stairs, terraces,
and the separate buildings on Highgate.
`along` runs east, towards Highgate, `out` runs south, towards the garden.
"""


def draw(h):
    s, p = h.site(90, 54.32469, -2.74836), h.part
    nw, ne, se, sw = (-56.2, -20.6), (-44.2, -23.1), (-38.7, 4.1), (-50.6, 6.5)     # cinema block
    mid = lambda a, b, t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    w, e = mid(nw, sw, .66), mid(ne, se, .66)
    return {'o': [s.ring([(-35.5, -21), (-18.5, -21), (-18.5, -16.5), (16.5, -16.5), (16.5, -6), (37.5, -6), (37.5, 1.7),
                          (20, 3.5), (16.5, 4), (-35.5, 4), (-39.5, 0), se, sw, nw, ne, (-41, -9), (-35.5, -10)])], 'p': [
        # cinema
        p(s.ring([nw, ne, e, w]), 0, 17.4, 5.2, 'gabled'),
        p(s.ring([w, e, se, sw]), 0, 11.8),
        s.slope((sw, se), (w, e), 11.8, 15.2),
        p(s.box(-42, -35.5, -9, -1), 0, 6.2),
        # twin gables over the bar
        p(s.box(-35.5, -26.6, -16.5, 4), 0, 11.1, 2.0, 'gabled'),
        p(s.box(-26.6, -17.9, -16.5, 4), 0, 11.4, 2.1, 'gabled'),
        p(s.box(-34.5, -19, -21, -16.5), 0, 6.2),
        s.slope(((-34.5, -21), (-19, -21)), ((-34.5, -16.5), (-19, -16.5)), 6.2, 7.6),
        # theatre and the front range with its lean-to roofs
        p(s.box(-17.9, 16.5, -12.5, -3.5), 0, 8.5),
        p(s.box(-17.9, 16.5, -16.5, -12.5), 0, 6.6),
        s.slope(((-17.9, -16.5), (16.5, -16.5)), ((-17.9, -12.5), (16.5, -12.5)), 6.6, 8.5),
        p(s.box(-17.9, 6, -3.5, 4), 0, 6.2),
        s.slope(((-17.9, 4), (6, 4)), ((-17.9, -3.5), (6, -3.5)), 6.2, 8.5),
        p(s.box(6, 16.5, -3.5, 4), 0, 4.2),
        s.slope(((6, 4), (16.5, 4)), ((6, -3.5), (16.5, -3.5)), 4.2, 8.3),
        p(s.box(-17.5, -4.6, -9, -1.4), 0, 14.2, 1.5, 'gabled'),      # high block
        p(s.box(16.5, 37.5, -6, 1.7), 0, 6.3, 0.8, 'gabled'),         # east range
    ], 'v': 325, 'g': ['......##...',
                      '.....####..',
                      '.#..######.',
                      '##########.',
                      '###########',
                      '#.#.#.#.#.#',
                      '###########',
                      '#.#.#.##..#',
                      '###########']}
