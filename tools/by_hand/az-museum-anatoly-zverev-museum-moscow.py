"""AZ Museum (Anatoly Zverev Museum), 2-ya Tverskaya-Yamskaya 20-22 str. 2, Moscow.

The record is a private single-artist museum, founded by Natalia Opaleva and opened in May 2015. By the organisation
rule it is drawn as the building it occupies: a small three-storey house at the north-west end of the block numbered
20-22 str. 2, wedged between a taller block to the north-west and the five-storey rest of str. 2 to the south-east
(Afisha reviewers: a small three-storey mansion between two large buildings; Forbes Russia: about 500 square metres on
three storeys). No architect or building date was found that could be checked. The narrow front, about 9 m wide,
faces south-west onto the street; the house runs about 15 m back into the block, with a courtyard garden behind.

Sources: OpenStreetMap relation 1389872 (str. 2) and its part 1389908 (3 levels, the house; the node 'Музей АЗ' lies
inside it), read from the OSM API; Esri World Imagery at zoom 19 (the low house in shadow between its taller
neighbours); Afisha's museum photographs (2015), which show a roof terrace with a glass balustrade and sail awnings,
looking across the street at third-floor height, with a higher pink rear wall with a door rising behind it. No
photograph of the street front was found. Published: the footprint (OSM part), three storeys. Estimated: the front
two storeys 8.5 m with the terrace on them, about 6 m deep; the rear three storeys 12.5 m; the balustrade 1.1 m.
The awnings are not drawn.

`along` runs north-west (bearing 316.1) along the street front from the house's south corner; `out` runs north-east,
back into the block. The front faces south-west, so the camera looks along 46.
"""

S_CORNER = (55.7721736, 37.5939228)   # lat, lon of the south (street, south-east) corner, from OSM

WIDTH, DEPTH = 8.9, 14.8
TERRACE = 6.0       # depth of the front part carrying the roof terrace (estimated)
FRONT, REAR = 8.5, 12.5


def draw(h):
    s = h.site(316.1, *S_CORNER)
    outline = s.box(0, WIDTH, 0, DEPTH)
    parts = [
        h.part(s.box(0, WIDTH, 0, TERRACE), 0, FRONT, 0, 'flat'),
        h.part(s.box(0, WIDTH, TERRACE, DEPTH), 0, REAR, 0, 'flat'),
        # glass balustrade along the terrace's street edge
        h.part(s.box(0, WIDTH, 0, 0.2), FRONT, FRONT + 1.1, 0, 'flat'),
    ]
    return {
        'o': [outline],
        'p': parts,
        'v': 46,
        'g': [
            '...........',
            '...........',
            '...#####...',
            '...#...#...',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
        ],
    }
