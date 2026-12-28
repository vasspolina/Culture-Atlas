"""Mykolas Zilinskas Art Gallery, Nepriklausomybes a. 12, Kaunas (Eugenijus Miliunas, Kestutis Kisielius and Saulius
Juskys; opened 30 June 1989: pilotas.lt). Closed since 2020; the rebuilding keeps the volumes (structum.lt, 2025).

Pale stone boxes step back from the square round a raised court. At its inner corner a tall glass front stands between
two round columns under a steep gable, the end of one long roof that runs back on the diagonal. Two high dark halls
flank it, each with a strip of sloped glass at its foot; two more stand behind, with a curved hall between them.

Sources: OpenStreetMap (way 92332239, the state's survey outline: the walls agree with the drone pictures to about a
metre); a drone picture from straight above (welovelithuania.com), a picture from the church (15min.lt, 2022), two street
photographs (Panoramax, 2016 and 2025); Esri's aerial for the south end, which leans.
Heights: Lithuania's laser scans are not open without an account, so they were solved from the four photographs together,
on the plan's corners, to about 0.7 m, above the square: north-east wing 13.2 (its overhang at 2.9), stair block 13.4,
halls with roof lights 14.6 and 14.8, north-west block 10, high halls 21.6, gable 20.2 to 26, court 4. From fewer
points: the two stair towers 25, the halls behind 22.5. Estimated: the roof beside the gable 18.5, the curved hall 14.5
(from its lean in the aerial), where the gable ends at the back, the set-back under the overhang.
The basement was let to a club before the closing; the building itself is the gallery's. Left out: the statue, roof
lights, ducts, the low neighbour on the west side.

`along` runs south (bearing 183.2) from the record's pin, `out` runs west.
"""


def draw(h):
    s = h.site(183.2, 54.89633, 23.92069)
    P = lambda pts, b, t, r=0, k='': h.part(s.ring(pts), b, t, r, k)
    B = lambda a0, a1, o0, o1, b, t: h.part(s.box(a0, a1, o0, o1), b, t)
    p = []
    # north-east wing: two window storeys over an open ground floor on dark piers
    p.append(B(-16, 12.1, -25.9, -13.4, 2.9, 13.2))
    p.append(B(-12.5, 12.1, -23.5, -13.4, 0, 2.9))
    for i in range(7):
        o = -25.7 + i * 1.87
        p.append(B(-15.8, -14.4, o, o + 0.9, 0, 2.9))
    for i in range(4):
        a = -12.4 + i * 2.6
        p.append(B(a, a + 1, -25.7, -24.6, 0, 2.9))
    # stair block, with its glass pyramid
    p.append(P([(-3.2, -13.4), (-3.2, -4.9), (4.2, -4.9), (8.1, -4.9), (8.1, -8), (3.8, -8), (3.8, -13.4)], 0, 13.4))
    p.append(P([(-1.6, -11.6), (-1.6, -7.8), (2.2, -7.8), (2.2, -11.6)], 13.4, 15.3, 1.6, 'pyramidal'))
    # hall with fifteen roof lights
    p.append(B(4.2, 29.3, -4.9, 5.9, 0, 14.6))
    # north-west block, its outer foot set back
    p.append(P([(-16.1, 5.6), (-8.7, 5.7), (-3.3, 20), (-16.1, 20.1)], 3.0, 10))
    p.append(P([(-14.6, 5.6), (-8.7, 5.7), (-3.3, 20), (-14.6, 20.1)], 0, 3.0))
    # hall with nine roof lights
    p.append(P([(-16.1, 20.1), (-1.3, 20), (-1.3, 30.2), (-16.1, 30.2)], 0, 14.8))
    # high halls beside the gable, each over a lower wall with a strip of sloped glass
    p.append(B(-20.4, 10.5, 33.1, 42, 0, 21.6))
    p.append(P([(-16.1, 30.2), (10.0, 30.2), (10.5, 33.1), (-16.1, 33.1)], 0, 14.0))
    p.append([[s.box(-16.1, 10.5, 30.6, 33.1)], 14.0, 16.2, 2.0, 'skillion', 93.2, 0])
    p.append(B(24.6, 35.9, 1.6, 20, 0, 21.6))
    p.append(P([(21.8, 5.9), (24.6, 5.9), (24.6, 19), (21.8, 18.3)], 0, 14.0))
    p.append([[s.box(22.1, 24.6, 6.2, 18.6)], 14.0, 16.2, 2.0, 'skillion', 3.2, 0])
    # raised court and the way up from the square
    p.append(P([(-16.5, -4.9), (-16.5, 5.6), (-8.7, 5.7), (-6, 12), (-3.2, 12), (-3.2, -4.9)], 0, 0.8))
    p.append(P([(-16.5, -13.4), (-16.5, -4.9), (-3.2, -4.9), (-3.2, -13.4)], 0, 0.8))
    p.append(P([(-4.4, -4.9), (4.2, -4.9), (4.2, 5.9), (21.8, 5.9), (21.8, 19), (10, 31), (-1.3, 31), (-1.3, 20), (-3.3, 20), (-4.4, 17)], 0, 4.0))
    # the gable: glass front, side walls, two round columns, the long roof
    c, n = (13.4, 22.7), 0.7071
    G = lambda f, w: (c[0] + n * f + n * w, c[1] + n * f - n * w)     # f back along the ridge, w towards the south-east
    p.append(P([G(2.5, -3.6), G(2.5, 3.6), G(6, 3.6), G(6, -3.6)], 0, 20.2))
    p.append(P([G(6, -5.3), G(6, 5.3), G(40.6, 5.3), G(40.6, -5.3)], 0, 20.2))
    p.append(P([G(1.6, 3.6), G(1.6, 8.6), G(6, 8.6), G(6, 3.6)], 0, 19.3))
    p.append(P([G(1.6, -8.6), G(1.6, -3.6), G(6, -3.6), G(6, -8.6)], 0, 19.3))
    for w in (-3.4, 3.4):
        a, o = G(-0.2, w)
        p.append(h.part(s.circle(a, o, 0.8, 16), 4.0, 20.2))
    p.append(P([G(-1.2, -5.7), G(-1.2, 5.7), G(41, 5.7), G(41, -5.7)], 20.2, 26, 5.8, 'gabled'))
    # roof beside it, towers, the halls behind and the curved hall
    p.append(P([(24.6, 20), (35.9, 20), (35.9, 24.4), (45, 32.5), (45, 42), (34, 50.7), (17, 50.7), (16.8, 42), (10.5, 42), (10.5, 33.1)], 0, 18.5))
    p.append(B(17, 24.4, 42.2, 50.7, 0, 25))
    p.append(B(35.9, 45, 24.2, 32.5, 0, 25))
    p.append(P([(24.5, 56), (25, 70.9), (33.5, 70.6), (33.5, 50.7), (24.5, 50.7)], 0, 22.5))
    p.append(P([(45, 32.5), (64.9, 32.6), (64.7, 41.5), (45, 41.5)], 0, 22.5))
    p.append(P([(33.5, 50.7), (33.5, 70.5), (35.3, 70.4), (42.2, 69), (48.2, 66.6), (53, 62.6), (56.9, 57.5), (59.1, 53), (60.5, 48.1), (61.9, 41.5), (45, 41.5)], 0, 14.5))
    o = [(12.1, -26.1), (-16, -25.8), (-16.5, -13.4), (-16.5, 5.6), (-16.1, 5.6), (-16.2, 33.4), (-20.4, 33.4), (-20.3, 42), (16.8, 42), (17.1, 51), (24.3, 50.7), (25, 70.9), (35.3, 70.4), (48.2, 66.6), (56.9, 57.5), (60.5, 48.1), (61.9, 42.1), (64.7, 42.3), (64.9, 32.6), (45.1, 32.5), (44.9, 24), (35.9, 24.5), (35.9, 1.2), (29.3, 1.6), (29.3, -4.8), (8.1, -4.6), (8.1, -8), (3.7, -8.1), (3.8, -13), (12.2, -13.3)]
    return {'o': [s.ring(o)], 'p': p, 'v': 220, 'g': [
        '.....#.....',
        '....###....',
        '...#####...',
        '##.#.#.#.##',
        '##.#.#.#.##',
        '####.#.####',
        '####.#.####',
        '####.#.####',
        '####...####',
        '###########']}
