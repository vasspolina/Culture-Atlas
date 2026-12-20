"""MUHBA Bon Pastor, Carrer de Barnola 22, Bon Pastor, Barcelona.

One block of the 'cases barates' of Bon Pastor (Grupo de Casas Baratas Milans del Bosch), built in 1929 by the
Patronat Municipal de l'Habitatge: sixteen single-storey workers' houses, back to back in two rows of eight, kept
when the rest of the estate was cleared and opened as a site of the Barcelona History Museum in 2023.

Sources: OpenStreetMap maps the sixteen houses one by one (ways 641568075 ... 641568127, building=house,
building:levels=1, historic=yes), with the museum's entrance node (MUHBA Bon Pastor, no. 22) on the west row; the
houses together make a clean 48.1 m by 17.05 m rectangle, each house 6.0 m wide and 8.5 m deep, the two rows meeting
along the spine. The positions here are those mapped corners. The look comes from the photograph on the Iconic Houses
entry (the block from its south-west corner): whitewashed walls on a dark plinth, one storey, and one low hipped
roof of red tiles that runs the length of the block and turns the corners at the ends.
Published: one storey, 1929, sixteen houses. Estimated from the photograph: the walls 3.6 m to the eaves (about
1.6 door heights), the roof 2.4 m high (a low pitch over the 17 m depth), the eaves standing out about 0.3 m.

Frame: origin at the block's south-west corner; `along` runs north-north-west up Carrer de Barnola (bearing 350.6),
`out` runs east across the block. The museum front, with the entrance, is the west row (out 0) on Barnola.
"""

SW = (41.4370308, 2.2059366)     # the block's south-west corner, as mapped
LONG, DEEP, ROWS = 48.12, 17.05, 8
EAVE, RIDGE = 3.6, 6.0


def draw(h):
    s = h.site(350.6, *SW)
    w = LONG / ROWS
    parts = []
    for i in range(ROWS):                       # the sixteen houses: west row on Barnola, east row behind
        for o0, o1 in ((0, DEEP / 2), (DEEP / 2, DEEP)):
            parts.append(h.part(s.box(i * w, (i + 1) * w, o0, o1), 0, EAVE))
    e = 0.3                                     # the tiled hipped roof over the whole block
    parts.append(h.part(s.box(-e, LONG + e, -e, DEEP + e), EAVE, RIDGE, RIDGE - EAVE, 'hipped'))
    return {
        'o': [s.box(0, LONG, 0, DEEP)],
        'p': parts,
        'v': 60,
        'g': [
            '...........',
            '...........',
            '...........',
            '..#######..',
            '.#########.',
            '###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.##.#.##.#.',
            '.#########.',
            '...........',
        ],
    }
