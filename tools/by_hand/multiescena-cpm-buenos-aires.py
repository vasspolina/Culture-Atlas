"""Multiescena CPM, Avenida Corrientes 1764: the former cinema Los Angeles, by Abel Lopez Chas and Federico Zemborain
(opened in 1945 or 1947, sources differ), a deep narrow hall behind one tall glass front between party walls.

Sources: Cinema Treasures (architects, a photograph of the front when new, two of the inside), two city street
photographs (parcel 005-004-009C), five dated Esri satellite pictures and the parcel outline (Buenos Aires cadastre:
14.9 m wide, 58 m deep). Measured on them: the plot, the long hall roof, the ribbed roof over its rear end, the low
strip behind. Estimated from doors in the photographs and lean in the satellite pictures: heights (front 19 m, hall
17 m, rear 18 m).

Positions are metres in a frame at the pin turned to the avenue (bearing 85): `along` runs east on Corrientes, `out`
runs back from it.
"""


def draw(h):
    s = h.site(85, -34.604504, -58.391683)
    P = h.part
    W, E = -12.9, 2.3       # the plot is all but square to this frame
    b = s.box
    y = 1.7                 # the street line
    p = [
        # the front: glass set in a raised frame of two side walls and a head, with the marquee
        P(b(W + 1.2, E - 1.2, y + 0.9, y + 6), 0, 18.0),
        P(b(W, W + 1.2, y, y + 6), 0, 19.0), P(b(E - 1.2, E, y, y + 6), 0, 19.0),
        P(b(W + 1.2, E - 1.2, y, y + 1.6), 17.2, 19.0),
        P(b(W + 0.4, E - 0.4, y - 2.0, y + 0.9), 3.6, 4.5),
        # mullions of the glass
        *[P(b(a - 0.12, a + 0.12, y + 0.6, y + 0.9), 4.5, 17.2) for a in (-9, -6.8, -4.6, -2.4, -0.2)],
        # the long hall
        P(b(W, E, y + 6, 41), 0, 17),
        # the rear end under its ribbed roof
        P(b(W, E, 41, 52.5), 0, 17.8),
        *[P(b(a - 0.25, a + 0.25, 41, 52.5), 17.8, 18.4) for a in (-11.9, -9.7, -7.5, -5.3, -3.1, -0.9, 1.3)],
        # the low strip on the back line
        P(b(W, E, 52.5, 58.6), 0, 3.2),
    ]
    o = [b(W, E, y, 58.6)]
    g = ['###########',
         '#.........#',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '#.#######.#',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '###########',
         '#.##.#.##.#',
         '#.##.#.##.#']
    return {'o': o, 'p': p, 'v': 190, 'g': g}
