"""Cummer Museum of Art & Gardens, 829 Riverside Avenue, Jacksonville, Florida.

A long low museum between Riverside Avenue and the river. The 'Cummer Gallery of Art' front is a tall pale portico with a
deep entrance, set in a two-storey brick block whose two arms reach back round an open court; single-storey galleries
surround it and end toward the river in a curved loggia. North of it a later wing (the Central Building of 2006) joins the
gallery to an older brick building with a sloping roof edge and a hipped bay on the avenue.

Sources: the 2018 laser survey of peninsular Florida (USGS 3DEP): every height and nearly every wall line, above the front
walk (3.6 m above sea; the ground at the north building is about 1.4 m higher). OpenStreetMap relation 5396251 agrees with
it to about 1 m, so the drawing is not moved. Esri aerial; photographs of the front (Jacksonville Hits, Club Continental,
Alamy) and of the north building (See Great Art). Date of the Central Building: Jacksonville Daily Record.
Measured: portico 11.1, brick block and its arms 10.3, low galleries 6.1, middle wing 10.5 and 8.1, court passage 7.4,
loggias 4.2 to 4.5, north building 12.0 with eaves at 9.2, its bay 13.6.
Estimated: the entrance opening's width, height (8.4) and depth, from the photographs; the eaves of the north bay (8.9).
Left out: the gardens, pergola and planters, roof machinery, the portico's reliefs.

`along` runs from the avenue to the river (bearing 111.7), `out` runs south along the avenue.
"""


def draw(h):
    B = 111.7
    s = h.site(B, 30.3149, -81.6769)
    p = []

    def box(a0, a1, o0, o1, top, base=0, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    def poly(pts, top, base=0, roof=0, turn=None):
        q = h.part(s.ring(pts), base, top, roof, '' if turn is None else 'skillion')
        if turn is not None:
            q[5] = (B + turn) % 360
        p.append(q)

    # brick block, its two arms and their stair heads
    box(-7.6, 6.3, -30.2, 15.3, 10.3)
    box(6.3, 24.7, -30.2, -22.7, 10.3)
    box(6.3, 24.7, 7.9, 15.3, 10.3)
    box(21.3, 24.5, -27.6, -23.7, 11.6, 10.3)
    box(21.3, 24.5, 8.6, 12.7, 11.6, 10.3)
    # portico with its deep entrance
    box(-11.2, -7.6, -16.4, -10.6, 11.1)
    box(-11.2, -7.6, -4.6, 1.3, 11.1)
    box(-11.2, -7.6, -10.6, -4.6, 11.1, 8.4)
    # low galleries round the court, and the court's two loggias
    box(6.3, 26.5, -22.7, -14.5, 6.1)
    box(6.3, 26.5, 0, 7.9, 6.1)
    box(6.3, 26.5, -14.5, -12.1, 4.2)
    box(6.3, 26.5, -2.4, 0, 4.5)
    box(-9.2, 24.7, 15.3, 23.8, 6.1)
    inner = [(48.6, -23.6), (45, -21), (42, -17), (40.4, -13), (39.8, -7), (40.4, -1.5), (41.8, 3), (44.4, 6.6), (49, 9.3)]
    outer = [(48.6, -20.8), (46.6, -20), (44.6, -17.6), (42.6, -10.4), (42.6, -3.7), (43.6, 1.6), (45.2, 4.1), (47.7, 5.9), (51.2, 6.5)]
    poly([(26.5, 7.9), (26.5, -22.7), (24.7, -22.7), (24.7, -37.6), (49, -37.6)] + inner + [(49, 23.8), (24.7, 23.8), (24.7, 7.9)], 6.1)
    poly(inner + [(51.2, 9.6)] + outer[::-1], 4.4)
    # passage across the back of the court
    box(26.5, 35, -15.6, 1, 7.4)
    box(35, 40, -13, -1.3, 7.4)
    # low rooms on the avenue side, north of the brick block
    box(-9, 3.9, -36.9, -30.2, 6.1)
    box(1.1, 3.9, -62.8, -36.9, 5.9)
    # middle wing
    box(3.9, 8, -62.8, -30.2, 10.5)
    box(8, 49.2, -62.8, -49.7, 10.5)
    box(8, 13.9, -49.7, -48.3, 10.5)
    box(25.2, 32.7, -56.6, -52.4, 11.6, 10.5)
    box(8, 46.9, -49.7, -37.6, 8.1)
    box(8, 44, -46, -42.2, 9.5, 8.1)
    box(8, 24.7, -37.6, -30.2, 6.1)
    box(8, 25.3, -36.4, -31.8, 9.4, 6.1)
    # north building: a flat roof with a sloping edge, and a hipped bay on the avenue
    W, E, N, S = -8.7, 38, -92.6, -62.8
    w, e, n, t = -4.9, 34.8, -90.2, -65
    box(W, E, N, S, 9.2)
    box(w, e, n, t, 12, 9.2)
    poly([(W, S), (w, t), (w, n), (W, N)], 12, 9.2, 2.7, 180)
    poly([(E, N), (e, n), (e, t), (E, S)], 12, 9.2, 2.7, 0)
    poly([(W, N), (w, n), (e, n), (E, N)], 12, 9.2, 2.7, 270)
    poly([(E, S), (e, t), (w, t), (W, S)], 12, 9.2, 2.7, 90)
    box(-11.4, -1, -86.2, -69.6, 13.6, 0, 4.7, 'hipped')
    box(3, 15, -96.9, -92.6, 4.6)
    box(38, 49, -64.4, -62.8, 5.1)
    o = [(-8.7, -92.6), (3, -92.6), (3, -96.9), (15, -96.9), (15, -92.6), (38, -92.6), (38, -64.4), (49, -64.4), (49.2, -49.7), (46.9, -49.7),
         (46.9, -37.6), (49, -37.6), (48.6, -20.8)] + outer[1:] + [(51.2, 9.6), (49, 9.3), (49, 23.8), (-9.2, 23.8), (-9.2, 15.3), (-7.6, 15.3),
         (-7.6, 1.3), (-11.2, 1.3), (-11.2, -16.4), (-7.6, -16.4), (-7.6, -30.2), (-9, -30.2), (-9, -36.9), (1.1, -36.9), (1.1, -62.8),
         (-8.7, -62.8), (-8.7, -69.6), (-11.4, -69.6), (-11.4, -86.2), (-8.7, -86.2)]
    return {'o': [s.ring(o), s.box(6.3, 26.5, -12.1, -2.4)], 'p': p, 'v': 125, 'g': [
        '..#######..',
        '..#######..',
        '..#######..',
        '..##...##..',
        '####...####',
        '#.##...##.#',
        '#.##...##.#',
        '####...####',
        '####...####']}
