"""Centro Cultural General San Martin, Sarmiento 1551, by Mario Roberto Alvarez, opened in 1970: a twelve-storey slab end on to
Sarmiento, a low block with a ribbed rooflight roof beside it, and the corner plaza on Parana closed by the tall white
curved screen that carries the name, with a glass prism before it.

It stands back to back with the Teatro General San Martin, whose stage, hall and Corrientes front share the plot; those
are left out, and so are the flats behind the white screen.

Sources: photographs of the plaza from the south-east and from Parana (La Nacion, Perfil), of the marble south wall (city
government), ten dated Esri satellite pictures from several sides, OpenStreetMap's outline, the parcel (Buenos Aires
cadastre) and the city's photogrammetric survey of building fabric (low block: five storeys counted at 2.8 m, 14 m).
Measured on them: the outlines, the 14 m block, the screen's line and length. Published: twelve storeys. Estimated: the
slab's 39 and 43 m, the screen's 32 to 35 m, the prism's size and exact place, the plaza's height.

`along` runs back from Sarmiento (bearing 356), `out` runs east towards Parana, from the plot's south-west corner.
"""


def draw(h):
    s = h.site(356, -34.605339, -58.388732)
    P = h.part
    b = s.box
    p = [
        # the slab: the taller rear half, the street half with its roof well and plant
        P(b(43, 70, -6.8, 6.4), 0, 43),
        P(b(0.5, 43, -6.8, 6.4), 0, 38),
        P(b(0.5, 43, -6.8, -6.3), 38, 39.4), P(b(0.5, 43, 5.9, 6.4), 38, 39.4), P(b(0.5, 1, -6.3, 5.9), 38, 39.4),
        P(b(29, 34, -3.5, 5.9), 38, 40.6), P(b(8, 16, 0, 5.6), 38, 40),
        # the low link between slab and block
        P(b(3, 42, 6.4, 13.6), 0, 5),
        # the low block: recessed ground floor, two broad floors over it, boxes hung on the plaza side
        P(b(3, 39, 13.6, 36.2), 0, 4.2),
        P(b(1, 39, 13.6, 39.4), 4.2, 13.2),
        P(b(5, 31, 39.4, 41), 7.6, 9.8),
        P(b(1, 39, 13.6, 14), 13.2, 14), P(b(1, 39, 39, 39.4), 13.2, 14), P(b(1, 1.4, 14, 39), 13.2, 14),
        # the plaza on the corner, raised on steps
        P(b(1, 26, 41.2, 69), 0, 1.0), P(b(6, 26, 69, 70.5), 0, 0.5),
        # the glazed foot under the screen and the entrance pier
        P(b(28.2, 30, 42, 67), 0, 4.6), P(b(26.8, 29, 41, 44.6), 0, 8.5),
        # the white screen in three leaves, the middle one curved and standing forward
        P(b(28.9, 30, 40, 47), 8.5, 33),
        P(s.ring([(26.0, 46), (26.7, 49), (27.1, 52), (27.2, 55), (27.0, 58), (26.6, 61), (26.0, 63.5), (30, 63.5), (30, 46)]), 4.6, 35),
        P(b(28.0, 30, 63.5, 69), 4.6, 32.4),
    ]
    # the ribs of the rooflight roof
    for i in range(14):
        a = 2.2 + i * 2.62
        p.append(P(b(a, a + 1.4, 14.4, 38.6), 13.2, 14.6))
    # the glass prism over the way down: its ridge falls from the gable on Parana to the ground
    n = 7
    for i in range(n):
        t = 1 - (i + 0.5) / n       # each layer a triangle, its broad end the gable
        p.append(P(s.ring([(20.5, 59.5 - 13 * t), (20.5 + 4.4 * t, 59.5), (20.5 - 4.4 * t, 59.5)]), 1 + 6.4 * i / n, 1 + 6.4 * (i + 1) / n))
    o = [b(0.5, 70, -6.8, 6.4), b(1, 42, 6.4, 39.4), b(1, 30, 39.4, 69)]
    g = ['....#####..',
         '##..######.',
         '##.#######.',
         '##.#######.',
         '##.#######.',
         '#####.####.',
         '#####.####.',
         '#####..#...',
         '#####.###..',
         '#.#.#######']
    return {'o': o, 'p': p, 'v': 318, 'g': g}
