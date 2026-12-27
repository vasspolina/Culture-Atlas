"""York Art Gallery, Exhibition Square: the front building and hall of the Yorkshire Fine Art and Industrial Exhibition of
1879 (Edward Taylor), a gallery since 1892, with the roof-top gallery and garden balcony added at the back in 2013-15
(Ushida Findlay with Simpson & Brown).

Sources: Building, RIBA Journal and other press on the rebuilding (architects, dates); OpenStreetMap's outline; the
Environment Agency's 1 m lidar surface model; Esri's aerial view; Wikimedia Commons photographs of the front and the back.
Measured: the plan (OpenStreetMap) and, from the lidar, less 0.7 m for the paving of the square: the front range's
ridge 16 m, the hall's ridge 15.4 m with roofs of 10.8 and 12.9 m beside it, the back range 11.2 to 12.6 m, the loggia
6 m, the balcony's deck 6 m. Read off a square-on photograph with those: the cornice at 13.3 m, the pediment and the
attics of the end pavilions near 15.8 m. Estimated: the arches of the loggia and the posts of the balcony.
`along` runs up the front from the south-west (bearing 39); `out` runs toward the square, south-east.
"""


def draw(h):
    s = h.site(39, 53.963055, -1.086389)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))
    m = -3.2                                                                                      # the middle of the front
    # the front range
    box(-18.7, 13.4, 17.7, 27.8, 0, 13.3)
    box(-18.9, 13.6, 17.7, 28.2, 12.6, 13.3)                                                      # the cornice
    box(-18.4, 13.1, 18.2, 27.0, 13.3, 16.0, 2.6, 'hipped')
    for a0, a1 in ((-18.9, -12.2), (5.8, 13.6)):                                                  # the end pavilions and their attics
        box(a0, a1, 27.0, 28.3, 0, 13.3)
        box(a0 + 0.9, a1 - 0.9, 25.4, 28.0, 13.3, 14.6)
        box(a0 + 1.6, a1 - 1.6, 25.6, 27.8, 14.6, 15.8, 0.8, 'round')
    box(-12.2, 5.8, 27.4, 27.9, 13.3, 13.9)                                                       # the balustrade
    for i in range(5):                                                                            # the pediment
        c = 5.7 * (1 - (i + 0.5) / 5)
        box(m - c, m + c, 26.8, 28.2, round(13.3 + 2.4 * i / 5, 2), round(13.3 + 2.4 * (i + 1) / 5, 2))
    box(m - 0.35, m + 0.35, 27.2, 27.9, 15.7, 16.5)
    # the loggia: five arches
    w = 16.4 / 5
    for i in range(6):
        a = -11.4 + i * w
        box(max(-11.4, a - 0.45), min(5.0, a + 0.45), 31.6, 32.5, 0, 4.8)
    for a0, a1 in ((-11.4, -10.6), (4.2, 5.0)):
        box(a0, a1, 27.8, 28.8, 0, 4.8)
    box(-11.4, 5.0, 27.8, 32.5, 4.8, 6.1)
    # the exhibition hall behind and the roofs at its sides
    box(-18.7, -10.6, -8.4, 17.7, 0, 10.8)
    box(-10.6, 3.4, -8.4, 17.7, 0, 15.4, 4.0, 'gabled')
    box(3.4, 13.4, 12.6, 17.7, 0, 11.9)
    box(3.4, 13.4, -9.6, 12.6, 0, 12.9, 1.5, 'gabled')
    box(-4.2, -3.0, 16.2, 17.8, 14.8, 16.2)
    # the back range, with the gallery of 2015 on top, and the balcony over the garden door
    box(-18.7, 16.1, -17.8, -8.4, 0, 11.2)
    box(-18.7, -1.6, -17.6, -8.6, 11.2, 12.6)
    box(-15.3, 7.0, -23.5, -17.8, 5.4, 6.0)
    box(-15.3, 7.0, -23.5, -23.3, 6.0, 7.1)
    for i in range(6):
        a = -14.9 + i * 4.3
        box(a - 0.2, a + 0.2, -23.2, -22.8, 0, 5.4)
    o = [(-18.7, -17.8), (-15.3, -17.8), (-15.3, -23.5), (7.0, -23.5), (7.0, -17.8), (16.1, -17.8), (16.1, -9.6), (13.4, -9.6),
         (13.4, 28.0), (5.0, 28.0), (5.0, 32.5), (-11.4, 32.5), (-11.4, 28.0), (-18.7, 28.0)]
    mark = ['.....#.....',
            '##..###..##',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [s.ring(o)], 'p': p, 'v': 309, 'g': mark}
