"""MUNCYT, Museo Nacional de Ciencia y Tecnologia, A Coruna, by aceboXalonso (Victoria Acebo
and Angel Alonso): a cube of channelled glass, with a block of bare concrete let into its south-east corner for the
entrance and long clear windows cut flush into the skin. It opened as a museum in May 2012.

Sources: the photographs of the finished building on ArchDaily (206771, Santos-Diez / BISimages): the south front seen
square on, the south-east corner, the south-west corner; the IGN's aerial photograph (PNOA) and lidar surface model;
the Spanish Catastro (parcel 7026001), whose outline has the right size (38.6 m square) but lies about 5 m too far
south, so the place is taken from the aerial and the lidar, to about a metre. Measured: the roof, 28.5 m over the
square, and the plant house on it, about 2 m more. Scaled from the photographs: the concrete block (12.2 m high, 9.4 m
wide on the south, 31 m on the east), the entrance, the windows. No good photograph of the north and west sides was
found; the aerial shows both as plain planes. The clear windows are flush in reality and are set back half a metre
here so that they show.

Frame: h.site(98) at the pin: `along` runs east with the south front, `out` runs south towards the square, in metres.
"""

A0, A1, O0, O1, TOP, T = -17.0, 21.7, -19.7, 19.0, 28.5, 0.5


def draw(h):
    s = h.site(98)
    P = h.part
    B = s.box
    e = lambda d0, d1, lo, hi: P(B(A1 - T, A1, O1 - d1, O1 - d0), lo, hi)      # a piece of the east skin, d from the corner
    f = lambda a0, a1, lo, hi: P(B(a0, a1, O1 - T, O1), lo, hi)                # a piece of the south skin
    p = [
        P(B(A0 + T, A1 - T, O0 + T, 15.5), 0, TOP - 0.6),
        P(B(A0 + T, 13.2, 15.5, O1 - T), 0, 4),                                # the entrance is a deep hole beside this
        P(B(A0 + T, A1 - T, 15.5, O1 - T), 4, TOP - 0.6),
        # north and west skins
        P(B(A0, A1, O0, O0 + T), 0, TOP),
        P(B(A0, A0 + T, O0 + T, O1 - T), 0, TOP),
        # south: glass, with the long window
        f(A0, 12.3, 0, 8.8), f(4.3, 12.3, 8.8, 15.6), f(12.3, A1, 12.2, 15.6), f(A0, A1, 15.6, TOP),
        # south: concrete round the entrance
        f(12.3, 13.2, 0, 12.2), f(13.2, 21.0, 4, 12.2), f(21.0, A1, 0, 12.2),
        # east: concrete, with its window; glass foot; glass above, with the high window
        e(T, 19.3, 0, 12.2), e(19.3, 38.2, 0, 4.4), e(31.4, 38.2, 4.4, 8.5), e(31.4, 38.2, 8.5, 12.2),
        e(19.3, 31.4, 11.3, 12.2), e(T, 19.3, 12.2, TOP), e(19.3, 38.2, 12.2, 16.2), e(19.3, 38.2, 20.3, TOP),
        # plant house
        P(B(-11, 3.7, -12, -2), TOP - 0.6, 30.4),
    ]
    return {
        'o': [B(A0, A1, O0, O1)],
        'p': p,
        'v': 325,   # from the south-east: the concrete corner with the entrance
        'g': [
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#######.#.#',
            '#.....#.#.#',
            '###########',
            '#.#.#.#####',
            '#.#.#.#####',
            '#.#.#.#...#',
            '#.#.#.#...#',
        ],
    }
