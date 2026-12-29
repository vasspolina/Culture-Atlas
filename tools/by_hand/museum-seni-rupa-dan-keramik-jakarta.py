"""Museum Seni Rupa dan Keramik, the former court of justice on Taman Fatahillah, Jakarta (completed January 1870).

One white front with a temple portico of eight fluted Doric columns, facing the square; behind it three tiled ranges run
back, with two planted courts between them, closed at the far end by two short ranges. From photographs on Wikimedia
Commons (the front in January 2025 from both sides, a court the same day, the front across the square in an old
Tropenmuseum print) and Esri's satellite picture. The plan is OpenStreetMap's outline with its two courts; the ridges
are read off the satellite picture. No height is published: the portico's, 12.2 m to the point, comes from its width of
17.4 m and its proportions in the frontal print; the others are estimated beside it, the back ranges' least surely.
`along` runs east from the square (75 degrees), `out` runs south; the portico's front is at along = -14.6.
"""


def draw(h):
    s = h.site(75, -6.134122, 106.814242)
    p = []

    def add(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The front range with its two end pavilions, parapets with low tiled roofs behind them.
    add(-7.4, -0.8, -3, 44.2, 0, 8.2)
    add(-6.6, -1.4, -9, 50, 8.2, 9.8, 1.6, 'gabled')
    for o0, o1 in ((-15.7, -3), (44.2, 56.9)):
        add(-9.9, -0.8, o0, o1, 0, 8.4)
        add(-9.1, -1.4, o0 + 0.8, o1 - 0.8, 8.4, 10.2, 1.8, 'hipped')
    # The portico: steps, eight columns with one more behind each corner, the entablature and the pediment.
    add(-15.6, -7.4, 13.0, 30.5, 0, 0.9)
    for i in range(8):
        p.append(h.part(s.circle(-13.7, 14.0 + i * 15.5 / 7, 0.62, 10), 0.9, 7.4))
    for o in (14.0, 29.5):
        p.append(h.part(s.circle(-10.9, o, 0.62, 10), 0.9, 7.4))
    add(-14.6, -7.4, 13.1, 30.4, 7.4, 9.3)
    add(-14.9, 4.0, 12.9, 30.6, 9.3, 12.2, 2.9, 'gabled')
    # The middle range, the widest, with a hipped far end.
    add(-0.8, 45, 13.6, 30.0, 0, 6.2)
    add(-6, 46, 12.6, 30.8, 6.2, 10.4, 4.2, 'hipped')
    # The side ranges.
    for o0, o1 in ((-14.6, -3.8), (44.6, 55.0)):
        add(-0.8, 50, o0, o1, 0, 7.8, 3.2, 'gabled')
    # The two short ranges that close the courts.
    for o0, o1 in ((-3.8, 12.0), (30.4, 44.6)):
        add(44.3, 51.5, o0, o1, 0, 7.6, 2.4, 'hipped')
    o = s.ring([(-0.8, 55.2), (-0.8, 56.9), (-9.9, 56.9), (-9.9, 44.2), (-7.4, 44.2), (-7.4, 30.4), (-14.6, 30.4), (-14.6, 13.1),
                (-7.4, 13.1), (-7.4, -3), (-9.9, -3), (-9.9, -15.7), (-0.8, -15.7), (-0.8, -14.6), (52.9, -14.6), (53.5, 54.7)])
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########']
    return {'o': [o], 'p': p, 'v': 75, 'g': mark}
