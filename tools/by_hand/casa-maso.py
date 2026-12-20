"""Casa Maso, Carrer de les Ballesteries 29, Girona: the birthplace of the architect Rafael Maso i Valenti, who joined
four artisans' houses (Nos. 29 to 35) running through from the street to the river Onyar into one, 1910 to 1912, and
finished the river front with its crowning in 1918. Now the Fundacio Rafael Maso's house museum.

Sources: the Catalan Wikipedia article (ground floor, three floors and a roof terrace; four houses joined; a glazed
gallery and a pergola crowning the river front) and two Wikimedia Commons photographs, "Girona-20120223-00005.jpg"
(the river front seen from the south-west, from the Onyar) and "Casa Maso Ballesteries.jpg" (the street front). The
river front is the white one among the coloured Onyar houses, with blue and yellow bands of galleries on three floors
over a white ground floor; on its terrace the north half carries a white parapet storey pierced by a round arch, and
the south half a blue pergola in front of a small white room, with a tall chimney between them.

OpenStreetMap maps no building named Casa Maso; the pin and the node "Fundacio Rafael Maso - Casa Maso" (No. 29) fall
inside the city-survey block local_code 6007 (relation 1011756), between the river and the street, about 16 m along the
river and 13 m deep, the width of four narrow houses; its outline is used as it is. No dimension is published: the
heights are estimated from the river photograph, scaled by the 16 m front: terrace 17 m above the river walk, the
parapet storey to 21 m with its raised middle to 22.3 m, the pergola at 19.8 m, the room behind it 20.5 m, the
chimney 24 m.

`along` runs north-north-west (bearing 343) with the river front; `out` runs east-north-east, from the river
(out = -9) to the Carrer de les Ballesteries (out = 4). The origin is the pin, which stands on the building.
"""

OUTLINE = [
    [2.8246949, 41.9859617], [2.824765, 41.9859804], [2.82482, 41.9859951], [2.8247637, 41.9861284],
    [2.8247632, 41.9861294], [2.8246364, 41.9860866], [2.8246269, 41.9860834], [2.8246166, 41.9860799],
    [2.8246642, 41.9859929], [2.8246567, 41.9859879], [2.8246672, 41.9859585], [2.8246764, 41.9859569],
    [2.8246949, 41.9859617]]
TERRACE = 17.0


def draw(h):
    s = h.site(343)
    part = h.part
    p = []
    # The joined houses up to the roof terrace.
    p.append(part(OUTLINE, 0, TERRACE))
    # North half of the river front: the parapet storey with the round arch, its middle raised.
    p.append(part(s.box(0.5, 7.4, -9.0, -5.0), TERRACE, 21.0))
    p.append(part(s.box(2.6, 5.4, -9.0, -6.2), 21.0, 22.3))
    # South half: the small white room behind the pergola, and the pergola on four posts.
    p.append(part(s.box(-6.5, -0.5, -5.5, -2.5), TERRACE, 20.5))
    for a in (-8.0, -1.0):
        for o in (-8.6, -5.6):
            p.append(part(s.box(a - 0.15, a + 0.15, o - 0.15, o + 0.15), TERRACE, 19.3))
    p.append(part(s.box(-8.3, -0.7, -8.9, -5.3), 19.3, 19.8))
    # The chimney between the two halves, and the stair head on the street side.
    p.append(part(s.box(-0.2, 0.7, -5.0, -4.1), TERRACE, 24.0))
    p.append(part(s.box(-3.0, 1.0, 0.0, 3.0), TERRACE, 19.5))
    mark = [
        '...........',
        '...#####...',
        '..##...##..',
        '.###...###.',
        '.#########.',
        '.#.#.#.#.#.',
        '.#########.',
        '.#.#.#.#.#.',
        '.#########.',
        '.#.#.#.#.#.',
        '.#########.',
    ]
    return {'o': [OUTLINE], 'p': p, 'v': 73, 'g': mark}
