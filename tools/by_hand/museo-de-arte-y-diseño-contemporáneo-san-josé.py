"""Museo de Arte y Diseño Contemporáneo (MADC), San José, Costa Rica.

The museum (opened 1994) sits inside the Centro Nacional de la Cultura (Cenac), the former Fábrica Nacional de Licores
(Fanal), a walled block it shares with the Ministry of Culture, the Teatro de la Danza, Teatro 1887 and other bodies.
The record is a museum organisation; by the organisation rule only the part it occupies is drawn: OpenStreetMap way
1046358343, tagged with the museum's name and Wikidata id. The rest of the Cenac (towers, theatres, ministry) is not
drawn.

What the museum holds (es.wikipedia): Sala 1, the old rum cellar (bodega de los rones, 1856), stone walls almost 1 m
thick under a bitter-cedar truss roof with clay tiles, about 40 m by 13 m with a ceiling near 10 m (published); and
Salas 2 to 4, storage and offices in concrete-and-block wings of 1947 (two upper levels of a 1941 pavilion were taken
down when the Cenac was made). Esri World Imagery shows the roofs: one long north-south gable over the east part (Sala
1), two parallel north-south gables over the north-west wings, and a narrow lower strip between them; two round
metal water tanks stand just north of the hall.

Footprint and positions: the mapped outline (eight corners, all square in this frame). The imagery sits about 4 m
east and 4 m south of the mapping; roof divisions were read from it and shifted onto the mapped outline. Heights are
estimates: hall eaves 8 m and ridge 12.5 m (from the 10 m ceiling), the 1947 wings eaves 7 m and ridge 10 m, the
strip 6.5 m, the tanks about 5 m. The pin stands on the building.

Frame: h.site(3.8) at the pin: `along` runs north up the long hall (bearing 3.8), `out` runs east towards Calle 15.
"""


def draw(h):
    s = h.site(3.8)
    P = h.part
    outline = s.ring([(22.2, -28.2), (22.3, 15.9), (-18.6, 15.9), (-18.7, -0.3), (-5.7, -0.3),
                      (-5.7, -16.0), (3.5, -16.0), (3.5, -28.2)])
    parts = [
        # Sala 1, the 1856 rum cellar: one long gable running north-south
        P(s.box(-18.6, 22.3, -0.3, 15.9), 0, 12.5, 4.5, 'gabled'),
        # 1947 wings to the north-west, two parallel gables
        P(s.box(3.5, 22.2, -28.2, -16.0), 0, 10, 3, 'gabled'),
        P(s.box(-5.7, 22.2, -16.0, -5.5), 0, 10, 3, 'gabled'),
        # lower strip between the wings and the hall
        P(s.box(-5.7, 22.2, -5.5, -0.3), 0, 6.5),
        # the two metal water tanks north of the hall
        P(s.circle(26.8, 6.4, 3.0, 20), 0, 5, 1, 'dome'),
        P(s.circle(26.6, 12.0, 2.8, 20), 0, 5, 1, 'dome'),
    ]
    return {
        'o': [outline],
        'p': parts,
        'v': 274,
        'g': [
            '...........',
            '.##.##.....',
            '####.###...',
            '####.###...',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
        ],
    }
