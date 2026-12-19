"""Typography Center for Contemporary Art, Krasnodar: the former Sovetskaya Kuban printing works, Rashpilevskaya ulitsa 106.

The centre (founded 2012 by the ZIP group with Nikolai Moroz) took two floors of the former workshops of the
Sovetskaya Kuban printing enterprise at Rashpilevskaya 106 (rambler weekend guide; Russian Art Archive), and gave its
name from them. Around 2021 it moved into a ZIP-plant building at Zipovskaya 5 (Afisha Daily, Jan 2022), the address
the record carries, and it closed in May 2022. This file draws the printing works, the building the name comes from.

Sources: the OpenStreetMap outline (way 202653292, addr Rashpilevskaya 106, building:levels 4), an Esri World Imagery
aerial view (roofs) and a Wikimedia Commons photograph of the Rashpil monument with the south-west corner behind it
(white plastered walls, a tall shop floor, four storeys). No published heights: the 18 m eaves (a tall ground floor and
three storeys of about 4 m) and the 3 m pitched roofs are estimates from the photograph and the level count.

The plan is an E: a range along Rashpilevskaya (west), a south wing along Budyonnogo with a pitched roof, and a
middle wing, the large flat-roofed hall, with open yards between. The roof pitches follow the aerial view; the lighter
strip on the hall's north side is left out (its height is not known).

Frame: `along` runs north-north-east up Rashpilevskaya (bearing 13.4) from the south-west corner; `out` runs
east-south-east into the block. The record's pin (45.0355, 38.9753) is on the city administration, about 280 m away.
"""


def draw(h):
    s = h.site(13.4, 45.0365044, 38.9723159)          # south-west corner, Rashpilevskaya x Budyonnogo
    p = h.part
    outline = s.ring([(0, 0), (0, 56.5), (18, 56.5), (18, 13.7), (36.5, 13.7), (36.5, 64.5),
                      (69.7, 64.5), (69.7, 13.5), (89, 13.3), (89, 0)])
    parts = [
        p(s.box(0, 18, 0, 56.5), 0, 21, 3, 'gabled'),        # south wing on Budyonnogo, ridge along the wing
        p(s.box(18, 70, 0, 13.6), 0, 21, 3, 'gabled'),       # range on Rashpilevskaya, ridge along the street
        p(s.box(70, 89, 0, 13.4), 0, 18),                    # north end of the range, flat
        p(s.box(36.5, 69.7, 13.5, 64.5), 0, 18),             # middle wing: the big flat-roofed hall
    ]
    return {
        'o': [outline],
        'p': parts,
        'v': 40,
        'g': [
            '...........',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#..#...#..#',
            '#..#...#..#',
        ],
    }
