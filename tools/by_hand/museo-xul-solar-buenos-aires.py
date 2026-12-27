"""Museo Xul Solar, Laprida 1212: a two-storey row of four old dwellings, the painter's home among them, kept as a street
front, with a concrete interior by Pablo Tomas Beitia (1987 to 1993) built behind and under it over the whole plot.

Sources: two city street photographs (parcel 015-103-022), ArchDaily (dates, land area 372 m2, front kept), Flickr
photographs of the inside with its rooflights, five dated Esri satellite pictures, the parcel outline (Buenos Aires
cadastre) and the city's photogrammetric survey of building fabric (outlines, storeys counted at 2.8 m). Measured on
them: the plot, the front range's roof, the rooflights, how the storeys step. Estimated: heights in metres (cornice
8.8 m, balustrade 9.8 m; rear roofs 5.8 m). The rear is seen from above only, mostly in its neighbour's shadow.

`along` runs up Laprida (bearing 20), `out` runs towards the street, both in metres from the pin; the street face is at
out = 5.2.
"""


def draw(h):
    s = h.site(20, -34.594733, -58.407894)
    P = h.part
    b = s.box
    a0, a1 = -4.7, 14.3
    p = [
        # the old street range under a flat roof, its cornice and balustrade
        P(b(a0, a1, -2.9, 5.0), 0, 8.7),
        P(b(a0, a1, 4.6, 5.5), 8.4, 8.8),
        P(b(a0, a1, 4.7, 5.1), 8.8, 9.7),
        P(b(a0, a0 + 0.3, -2.9, 4.7), 8.7, 9.2), P(b(a1 - 0.3, a1, -2.9, 4.7), 8.7, 9.2),
        P(b(a0, a1, -2.9, -2.6), 8.7, 9.2),
        # rooflights on it
        P(b(6.2, 7.2, -2.0, 2.6), 8.7, 9.3), P(b(12.0, 13.6, -2.2, 1.2), 8.7, 10.0),
        # the rear hall over the rest of the plot
        P(s.ring([(a0, -12), (a1, -14.2), (a1, -2.9), (a0, -2.9)]), 0, 5.8),
        P(b(12, a1, -13.9, -9.6), 5.8, 6.4),
        # upper pieces at the far corner and by the south wall
        P(b(9.9, a1, -7.9, -2.9), 5.8, 10.0), P(b(8, 9.9, -6.6, -3.4), 5.8, 8.4), P(b(10.2, a1, -9.6, -7.9), 5.8, 8.4),
        P(b(a0, -2.6, -6.2, -2.9), 5.8, 8.6),
        # the concrete rooflights in a cluster, one pentagonal
        [[b(-1.6, 0.4, -7.4, -5.2)], 5.8, 7.8, 0.6, 'skillion', 200, 0], [[b(0.9, 3.0, -7.2, -4.8)], 5.8, 8.2, 0.6, 'skillion', 200, 0],
        P(b(-1.2, 1.4, -10.2, -8.1), 5.8, 7.4), P(b(2.0, 4.2, -10.0, -7.8), 5.8, 7.4),
        P(s.ring([(5.2, -10.8), (8.2, -10.8), (8.2, -8.6), (6.7, -7.6), (5.2, -8.6)]), 5.8, 7.2),
    ]
    # the first-floor balconies
    for a in (-3.2, 0.2, 5.6, 9.0, 12.0):
        p.append(P(b(a - 0.9, a + 0.9, 5.0, 5.8), 4.4, 5.5))
    o = [s.ring([(a0, -12), (a1, -14.2), (a1, 5.2), (a0, 5.2)])]
    g = ['###########',
         '#.#.#.#.#.#',
         '###########',
         '##.#.#.#.##',
         '##.#.#.#.##',
         '###########',
         '#...##.#.##',
         '#...##.#.##',
         '#...##.#.##',
         '###########']
    return {'o': o, 'p': p, 'v': 270, 'g': g}
