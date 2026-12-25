"""Zhdanov Museum, Heorhiivska Street 55, Mariupol: a one-storey brick town house of the late nineteenth or early
twentieth century (builder and date not found), from 1969 the A. Zhdanov house-museum, from 1989 the Museum of Folk
Life (branch of the Mariupol Museum of Local Lore), and since 2024/25 again a museum to Andrei Zhdanov under the
occupation authorities (UNN: the Museum of Folk Life building "was repurposed"; English Wikipedia "Museum of Folk
Life" gives the address and the 1969 house-museum).

Mapped in OpenStreetMap as way 334316666 (addr. Heorhiivska 55, one level, pyramidal roof): an L-shaped ring, a
17.8 m range on the north side of Heorhiivska Street, fronting it, 8.3 m deep, and a rear wing 13.3 m wide on
the west, reaching 15.3 m back from the street. The ring is kept as mapped. Photograph seen: Wikimedia Commons
"Музей_народного_побуту.JPG" (2010), the street front with the number 55, a tall single storey on a dark plinth,
corner pilasters, a deep cornice and a low hipped roof of sheet metal. No heights are published: eaves about 4.6 m
(tall storey over plinth), roof ridge about 7 m, rear wing about 4 m to the eaves, all estimated from the photograph.

The frame runs along the street front: `along` runs east (bearing 98) from the south-west corner, `out` runs south,
so the building lies at negative `out`.
"""

SW = (47.0938701, 37.5500216)


def draw(h):
    s = h.site(98, *SW)
    # Corners of the mapped ring, in (along, out).
    ring = [[37.5500508, 47.0940062], [37.5500216, 47.0938701], [37.5502542, 47.093847], [37.5502701, 47.093921],
            [37.5502108, 47.0939269], [37.5502241, 47.093989], [37.5500508, 47.0940062]]
    pts = [s.of(p) for p in ring[:-1]]
    front_depth = -pts[3][1]                      # about 8.3 m back from the street
    width = pts[2][0]                             # about 17.8 m
    wing_east = pts[4][0]                         # where the rear wing ends, about 13.3 m along
    back = -pts[0][1]                             # about 15.3 m
    parts = [
        # Street range: tall single storey, low hipped roof.
        h.part(s.box(0, width, -front_depth, 0), 0, 7.0, 2.4, 'hipped'),
        # Rear wing, a little lower.
        h.part(s.box(0, wing_east, -back, -front_depth + 0.5), 0, 6.0, 2.0, 'hipped'),
    ]
    return {
        'o': [ring],
        'p': parts,
        'v': 8,
        'g': [
            '...........',
            '..#######..',
            '.#########.',
            '###########',
            '.#.#..##.#.',
            '.#.#..##.#.',
            '.#....##...',
            '.#.#..##.#.',
            '.#....##...',
            '###########',
            '...........',
        ],
    }
