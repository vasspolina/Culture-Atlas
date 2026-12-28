"""MORERA, Museu d'Art Modern i Contemporani de Lleida: the old Palace of Justice on Rambla de Ferran (Francisco
Clavera, opened 1949), its front kept and the rest rebuilt by the city's architect Jaume Teres (opened 2024), as the
museum's press dossier says.

A white corner block of five storeys, and on top a new storey of two long roofs that tip towards each other, the front
one a sharp-edged box behind the cornice, the back one rising towards the terrace.
Measured: the walls, from the Spanish cadastre and OpenStreetMap over the state aerial photograph. Published: the
floor plans in the dossier, which place the top rooms, the terrace and the glazed roof at the west corner. Estimated:
all heights. The state lidar is older than the works; its roof level (about 21 m above the Rambla) and people in the
dossier's photograph both give a cornice of about 20.5 m, and the photograph a top storey about 5 m high. The slopes
of the two roofs are read from light and shadow on aerial photographs; the narrow strip by the south-west neighbour
(19 m) and the glazed roof (12.8 m) are the least certain.
Left out: the engaged columns and balcony of the front, and the plant on the roof.

`along` runs north-north-east (bearing 33) with the Rambla front; `out` runs east-south-east, to the Rambla.
"""


def draw(h):
    s = h.site(33, 41.61748, 0.62952)
    part = h.part

    def back(a):        # the lane behind, slanting
        return -15.6 - (a + 7.0) * 6.8 / 28.1

    BACK, FRONT = 303, 123
    p = [
        part(s.ring([(1.7, 7.8), (20.9, 7.8), (21.1, back(21.1)), (-1.6, back(-1.6)), (-1.6, -9.4), (-5.8, -9.4), (-4.7, -3.6),
                     (1.7, -3.6)]), 0, 20.5),                                            # the old block
        part(s.ring([(-4.7, -3.6), (1.7, -3.6), (1.7, 7.8), (-2.5, 7.8)]), 0, 19.0),     # the strip by the neighbour
        part(s.ring([(-7.0, -15.6), (-1.6, back(-1.6)), (-1.6, -9.4), (-5.8, -9.4)]), 0, 12.8),   # the glazed roof
        # The new top storey: the front box, and its roof falling back to the valley.
        part(s.box(1.7, 20.2, 1.8, 7.0), 20.5, 25.4),
        [[s.box(1.7, 20.2, -3.5, 1.8)], 20.5, 25.4, 2.6, 'skillion', BACK, 0],
        # The back roof, rising to the terrace.
        [[s.box(-1.6, 15.5, -12.3, -3.5)], 20.5, 25.4, 2.6, 'skillion', FRONT, 0],
        part(s.box(-4.6, -1.6, -8.6, -3.6), 20.5, 22.8),                                 # the stair and lift head
    ]
    outline = [s.ring([(-2.5, 7.8), (20.9, 7.8), (21.1, -22.4), (-7.0, -15.6)])]
    # The Rambla front: the new box, three rows of windows, and the tall pairs of columns.
    mark = ['..#########',
            '..#########',
            '###########',
            '##.#.#.#.##',
            '###########',
            '##.#.#.#.##',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########']
    # From the Rambla, at the corner by Baixada de l'Audiencia.
    return {'o': outline, 'p': p, 'v': 268, 'g': mark}
