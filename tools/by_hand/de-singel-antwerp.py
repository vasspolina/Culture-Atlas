"""DE SINGEL, Antwerp: Léon Stynen's low concrete figure-of-eight around two gardens, the tall white slab of the library and stage tower
over two halls, the long conservatory wing towards the Desguinlei, and Stéphane Beel's timber box standing on piers.

By Léon Stynen with Paul De Meyer, 1963-1988 (Flemish heritage inventory, 6723); Bauwelt 30/2010 gives the stages as 1968 the eight,
1980 the halls and slab, 1987 De Meyer's wing, 2000 the glass bridge and 2010 Beel's box, and prints plans, a section and photographs
from four sides. Plan: OpenStreetMap's outline, corrected to Bauwelt's plans. Roof heights are measured: Flanders' open lidar of
2013-2015 (6.8 m the eight, 34.8 m the slab, 16.6 to 20.4 m the halls, 15.7 and 19.1 m the wing, 21.7 m the timber box, 26 m its
plant rooms). Read from the section and photographs, so estimated: the underside of the box (12.3 m), of the eight (2.5 m) and of the
library (17 m), the piers and the footbridge's thickness. The ground falls 6 m to the ring road behind; it is drawn level.
`along` runs east-south-east (bearing 100) with the entrance front, `out` runs south, away from the Desguinlei.
"""


def draw(h):
    s = h.site(100, 51.19336917, 4.403606419)

    def b(a0, a1, o0, o1, base, top):
        return h.part(s.box(a0, a1, o0, o1), base, top)

    def slope(ring, base, top, rise):                       # falls to the south
        q = h.part(s.ring(ring), base, top, rise, 'skillion')
        q[5] = 190
        return q
    p = []
    for a0, a1, o0, o1 in ((-71.3, 65.5, -31, -18.8), (-71.3, -58.9, -18.8, 25.2), (-.4, 14.7, -18.8, 25.2), (-71.3, 14.7, 25.2, 37.5)):
        p.append(b(a0, a1, o0, o1, 2.5, 6.8))                # the eight, one storey lifted over a recessed one
    p += [b(-69, 65.5, -29, -21, 0, 2.5), b(-69, -61.2, -21, 27, 0, 2.5), b(2, 12.5, -21, 27, 0, 2.5), b(-69, 12.5, 27, 35.5, 0, 2.5),
          b(-58.5, -22.5, -28.5, -19.8, 6.8, 8.3), b(15, 58.5, -28.5, -19.8, 6.8, 8.3),
          b(14.7, 64, 14.7, 17.4, 2.8, 6.2),                                                              # glass bridge
          b(-25.4, -11, -55.3, -31, 5.7, 6.7)]                                                            # entrance canopy
    p += [b(a, a + .8, o, o + .8, 0, 5.7) for a in (-24.8, -12.4) for o in (-53, -38)]
    p += [h.part(s.ring([(63.9, -66.7), (77.1, -67.1), (79.1, 18.8), (65.4, 18.8)]), 0, 15.7), b(66, 76.5, -52, -24.5, 15.7, 19.1),
          b(45.5, 88, 18.8, 25.6, 0, 16.7),                                                               # the 1987 wing
          b(43.5, 88, 25.6, 41.4, 0, 34.8), b(15.5, 43.5, 25.6, 38, 17, 34.6), b(6.5, 15.5, 25.6, 38, 0, 34.6),
          b(16.5, 42, 29.5, 38, 0, 17),                                                                   # slab, bridging the hall's back
          b(-.5, 80.5, 38, 78.3, 0, 9), b(-1, 90.2, 78.3, 86.6, 0, 5), b(-11.6, -.5, 66.7, 84.6, 0, 8.6),
          b(80.5, 88, 49.1, 64.3, 0, 9.2), b(80.5, 88, 64.3, 78.3, 0, 4.9),
          h.part(s.ring([(10, 38), (38.5, 38), (40, 45), (10, 45)]), 9, 19.3),                            # concert hall
          slope([(10, 45), (40, 45), (40.5, 51), (37, 71), (15, 71), (10, 51)], 9, 20.4, 3.8),
          b(47.5, 70, 41.4, 48, 9, 15.7), slope([(47, 48), (71, 48), (74, 71), (43, 71)], 9, 19.8, 3.2),  # theatre
          b(-95, -41.2, 25, 70.4, 12.3, 21.7), b(-74, -62, 34, 46, 21.7, 26), b(-79, -73, 50, 59.5, 21.7, 26),  # Beel's box
          b(-92, -41.2, 46.3, 66, 0, 7.5), b(-90, -44, 47.5, 65, 7.5, 12.3), b(-69, -46, 38, 47.5, 6.8, 12.3),
          h.part(s.ring([(-66.4, 66), (-66.4, 76.4), (-49.5, 80.8), (-44.7, 81), (-44.7, 66)]), 0, 7.9),
          b(-41.2, -.5, 45.6, 66.5, 0, 8.6), b(-34, -10.5, 48.5, 66.5, 8.6, 9.7), b(-37.7, -17.6, 66.5, 79.3, 0, 10.3)]
    p += [b(a - .6, a + .6, o - 1.2, o + 1.2, 0, 12.3) for a, o in ((-80.6, 27), (-80.6, 36), (-93.8, 40), (-93.8, 68.6))]
    n = 9
    for i in range(n):                                       # footbridge climbing to the café
        z = 7 * (i + 1) / n
        p.append(b(-78.3, -74.2, -39.5 + 86 * i / n, -39.5 + 86 * (i + 1) / n, max(0, round(z - .8, 1)), round(z, 1)))
    o = [s.ring([(-71.3, -31), (-25.4, -31), (-25.4, -55.3), (-11, -55.3), (-11, -31), (64.6, -31), (63.9, -66.7), (77.1, -67.1), (79.1, 18.8),
                 (88, 18.8), (88, 41.4), (80.5, 41.4), (80.5, 49.1), (88, 49.1), (88, 78.3), (90.2, 78.3), (90.2, 86.6), (-1, 86.6), (-1, 84.6),
                 (-11.6, 84.6), (-11.6, 66.7), (-17.6, 66.7), (-17.6, 79.3), (-37.7, 79.3), (-37.7, 66.5), (-44.7, 66.5), (-44.7, 81),
                 (-49.5, 80.8), (-66.4, 76.4), (-66.4, 70.4), (-95, 70.4), (-95, 25), (-71.3, 25)]),
         s.box(-58.9, -.4, -18.8, 25.2), s.box(14.7, 64.8, -18.8, 14.7)]
    return {'o': o, 'p': p, 'v': 145, 'g': [
        '.....######',
        '.....######',
        '.....######',
        '.....######',
        '###..#....#',
        '###..#.##.#',
        '#.#..#.##.#',
        '...........',
        '###########',
        '#.#.#.#.#.#',
        '###########']}
