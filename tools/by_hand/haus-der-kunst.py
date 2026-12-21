"""Haus der Kunst, Munich (Paul Ludwig Troost, continued by Leonhard Gall after Troost's death in 1934; built 1933-37,
opened 18 July 1937).

A long flat-roofed limestone block on Prinzregentenstrasse at the south edge of the Englischer Garten, symmetrical on
both axes. Each long side, south to the street and north to the garden, carries a colonnade of colossal unfluted
square-cut columns running the building's full height, 21 bays, between solid corner pylons; the ends step back in two
lower, narrower wings (east and west), and the central exhibition halls rise through the full height under skylights.

Sources: OpenStreetMap way 150797531 (name Haus der Kunst), whose outline is kept as it is; German Wikipedia (175 m
long, 50 m deep in the middle, 75 m with porticoes and steps; 21 bays to each portico); the Commons photograph
Haus_der_Kunst_-_Munich_-_2013.jpg (the west end and the south colonnade, seen from the south-west).
Published: the length (OSM's outline measures 157 m wall to wall; the 175 m figure likely includes terraces), the depth,
the 21 bays. Estimated from the photograph: cornice 18 m, columns to 15.5 m on a 1.2 m plinth, corner pylons 19 m,
the end wings 16.5 m and 15 m, the skylit lantern over the central halls (20 m).

Frame: `along` runs east-south-east (bearing 106.5) with the long facades, 0 at the middle; `out` runs to the south,
toward Prinzregentenstrasse (south colonnade at out +25..+33.7, north colonnade at -25..-33.7).
"""


def draw(h):
    s = h.site(106.5)
    P = h.part
    p = []
    # mapped outline (OSM), unchanged
    o = s.ring([(53.2, 33.7), (-54.3, 33.7), (-54.3, 28.3), (-63.9, 28.3), (-63.8, 18.4), (-78.1, 18.4), (-78.1, -18.3),
                (-63.2, -18.3), (-63.2, -28.2), (-53.2, -28.2), (-53.2, -33.4), (53.7, -33.4), (53.7, -28.0), (64.4, -28.0),
                (64.4, -17.9), (78.7, -17.9), (78.6, 18.4), (63.4, 18.4), (63.4, 29.8), (53.2, 29.8)])

    # plinth under the whole main block, colonnades included
    p.append(P(s.box(-54, 54, -33.6, 33.6), 0, 1.2))
    # main block behind the colonnades
    p.append(P(s.box(-54, 54, -25, 25), 1.2, 18))
    # lantern over the skylit central halls
    p.append(P(s.box(-30, 30, -15, 15), 18, 19.6))
    # end wings, stepping down twice
    for sg in (-1, 1):
        a0, a1 = sorted((sg * 54, sg * 64))
        p.append(P(s.box(a0, a1, -28.2, 28.5), 0, 16.5))
        a0, a1 = sorted((sg * 64, sg * 78.4))
        p.append(P(s.box(a0, a1, -18.3, 18.4), 0, 15))
    for side in (-1, 1):
        o0, o1 = sorted((side * 25, side * 33.6))
        # solid corner pylons that frame each colonnade
        for a0, a1 in ((-54, -46), (46, 54)):
            p.append(P(s.box(a0, a1, o0, o1), 1.2, 19))
        # entablature over the columns
        p.append(P(s.box(-46, 46, o0, o1), 15.5, 18))
        # the columns: 21 bays between the pylons, 20 columns on the front line
        f0, f1 = sorted((side * 31.6, side * 33.2))
        bay = 92 / 21
        for i in range(1, 21):
            a = -46 + bay * i
            p.append(P(s.box(a - 0.8, a + 0.8, f0, f1), 1.2, 15.5))

    g = [
         '###########',
         '###########',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '###########']
    return {'o': [o], 'p': p, 'v': 16.5, 'g': g}
