"""Habima Theatre, Habima Square, Tel Aviv: the National Theatre's house as rebuilt by Ram Karmi (reopened January
2012) around the earlier building (Oskar Kaufmann, opened 1945; enlarged in the 1970s). The Helena Rubinstein
Pavilion and the Culture Palace (Heichal HaTarbut) across the square are separate buildings and are not drawn here.

Sources: OpenStreetMap's outline of the theatre (way 149522836, tagged Habima, height 27, Wikidata Q555750), which
also places the Pavilion to the north and the Culture Palace to the north-east; photographs on Wikimedia Commons
("Habima Theatre (cropped).jpg" and "Habima 2018.jpg", the long east front from the square with the glass lobby to the
left; "Habima Theatre building-Tel Aviv.jpg", the lobby and south-east corner at night; "20190606 142832 Habima
national theatre June 2019.jpg", the curved glass lobby from the street to its south-west); Wikipedia on the 2012
renovation.

The building: a plain stone-clad box holding the four halls, about 27 m high (OpenStreetMap's height; it matches the
photographs), with a single-storey glazed foyer under a canopy along the east front to the square, a curved
three-storey glass lobby at the south end facing the end of Rothschild Boulevard with a white drum rising above it,
and a tall white cylinder with a narrow windowed wing at the north-east corner. Published: the 27 m height (as
mapped). Estimated from the photographs: the lobby's glass 13 m and the drum 19 m, the east foyer 6.5 m high and 5 m deep, the
north wing 25 m, the cylinder 27 m and about 7.5 m across. The west and north sides were not seen in any photograph
and are drawn as the plain box.

Outline: OpenStreetMap's, which fits the photographs (the lobby's arc, the foyer strip and the notch at the north-east
corner). Positions are in metres in a frame at the pin: `along` runs north-north-east (bearing 14) with the long east
front, `out` runs square to it towards the square (east-south-east). The pin stands on the building.
"""

RING = [[34.7788788, 32.0731821], [34.778988, 32.073159], [34.7789922, 32.0731731], [34.7792251, 32.0731237],
        [34.7792209, 32.0731094], [34.7793168, 32.0730891], [34.7792997, 32.0730311], [34.7793154, 32.0730277],
        [34.7793174, 32.0730311], [34.7793217, 32.0730334], [34.7793288, 32.0730335], [34.7793339, 32.0730309],
        [34.7793365, 32.0730272], [34.7793364, 32.0730233], [34.7793495, 32.0730205], [34.7792034, 32.0725257],
        [34.7791895, 32.0725375], [34.7791684, 32.0725411], [34.7791496, 32.0725372], [34.7791329, 32.0724808],
        [34.7790618, 32.0724942], [34.7790445, 32.0724814], [34.7790246, 32.0724663], [34.7790045, 32.0724552],
        [34.7789753, 32.0724408], [34.7789507, 32.0724359], [34.7789141, 32.0724354], [34.7788901, 32.0724392],
        [34.7788609, 32.072451], [34.7788411, 32.0724637], [34.7788249, 32.0724797], [34.7788202, 32.0725022],
        [34.7788192, 32.0725237], [34.778815, 32.0725484], [34.7787808, 32.0725554], [34.778699, 32.0725728],
        [34.7788788, 32.0731821]]


def draw(h):
    s = h.site(14)
    P = h.part
    arc = [s.of(p) for p in RING[19:34]]          # the lobby's curved glass front, from the outline
    parts = [
        # the main box with the halls
        P(s.box(-31.9, 31.3, -23.2, 19.4), 0, 27),
        # north wing: the narrow windowed block and the strip beyond it
        P(s.ring([(31.3, -23.2), (38.0, -23.2), (38.0, -12.6), (39.7, -12.6), (39.6, 10.1), (38.0, 10.1),
                  (38.0, 19.4), (31.3, 19.4)]), 0, 25),
        # the white cylinder at the north-east corner
        P(s.circle(34.6, 15.6, 3.8, 24), 0, 27),
        # single-storey glazed foyer under its canopy along the east front
        P(s.box(-25.4, 31.3, 19.4, 24.2), 0, 6.5),
        # the white wall south of the foyer, under the box's overhang
        P(s.box(-31.9, -25.4, 12.0, 18.9), 0, 13),
        # curved glass lobby to the south
        P(s.ring(arc + [(-28.0, -12.0), (-28.0, 18.9)]), 0, 13),
        # the white drum set back above the lobby
        P(s.circle(-30.0, 0.0, 10.0, 36), 13, 19),
    ]
    return {
        'o': [RING],
        'p': parts,
        'v': 295,
        'g': [
            "...........",
            "...#######.",
            "...######.#",
            "...######.#",
            ".########.#",
            "##.######.#",
            "##.######.#",
            "##........#",
            "##.#.#.#.##",
            "##.#.#.#.##",
            "###########",
        ],
    }
