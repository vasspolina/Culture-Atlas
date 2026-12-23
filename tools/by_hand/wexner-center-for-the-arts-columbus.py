"""Wexner Center for the Arts, Ohio State University, Columbus (Peter Eisenman with Richard Trott, 1983-1989, opened
17 November 1989).

Set between Weigel Hall (west) and Mershon Auditorium (east), the centre is a long north-south spine of glazed
galleries under a white steel scaffolding grid, from the 15th Avenue plaza in the south to the Oval side in the north,
with low gallery blocks west of it and, at the south end, fragmented brick towers that recall the castle-like Armory
that stood on the site until 1958. Sources: the Wikipedia article (three storeys, 108,000 sq ft, the white grid, the
brick turrets, the 12.25 degree shift between the campus and city grids); OpenStreetMap way 537538847 (named, tagged
Q2527311), whose outline matches the aerial image and is kept as `o`; Esri World Imagery at zoom 19, from which the
scaffold, the south blocks and the towers were traced; photographs on Wikimedia Commons: "Wexner Center for the Arts
S.jpg" (the entrance scaffold and the towers from the south plaza), "OSU Wexner Center.JPG" (the south front from the
southwest, along 15th Avenue) and "Wexner Tower.jpg" (the tall cylinder and the split half-shell beside it).
Published: none of the heights. Estimated from the photographs (people, doors, Mershon's cornice): the scaffold top at
12.5 m, the glazed spine at 8.5 m, the south brick block at 11 m, the lower gallery blocks at 8 to 9 m, the tall
towers at 18 to 19 m, the square brick pier at 14 m, the two short towers at 7.5 to 8.5 m. The scaffold is drawn as
its top rails, cross beams every 13 m and the posts of the open bays at both ends; the grid's finer members are left
out. Frames: `s` runs with the spine (bearing 4), `along` north from the pin, `out` east; `s0` is plain north/east
metres from the pin (bearing 0), used for what was traced from the aerial image. v = 340: the camera looks
north-northwest at the entrance scaffold and the towers, as from the 15th Avenue plaza.
"""

OUTLINE = [[-83.0096464, 40.0004844], [-83.0096626, 40.0004825], [-83.0096964, 40.0004789], [-83.0097213, 40.0004762],
           [-83.0097242, 40.0004634], [-83.0097289, 40.0004421], [-83.0097017, 40.0004455], [-83.0096805, 40.0004481],
           [-83.0096549, 40.0003146], [-83.0096443, 40.0002947], [-83.0096405, 40.0002875], [-83.0097348, 40.0002914],
           [-83.0097367, 40.0002727], [-83.0097387, 40.0002512], [-83.0097418, 40.0002198], [-83.0097465, 40.0001722],
           [-83.0097716, 40.0001695], [-83.0097652, 40.0001377], [-83.0097646, 40.0001348], [-83.0097824, 40.0001317],
           [-83.0097864, 40.000124], [-83.0097819, 40.0001164], [-83.0097728, 40.0001122], [-83.0097293, 40.0001186],
           [-83.0097237, 40.0001166], [-83.009718, 40.0001138], [-83.0097127, 40.0001083], [-83.0097106, 40.0001024],
           [-83.0097116, 40.0000968], [-83.0097164, 40.000091], [-83.0097237, 40.0000875], [-83.0097206, 40.0000822], [-83.0097273, 40.0000801],
           [-83.0097393, 40.0000801], [-83.0097389, 40.0000668], [-83.0097284, 40.0000666], [-83.009724, 40.0000665],
           [-83.0097125, 40.0000684], [-83.0097053, 40.0000725], [-83.0097004, 40.0000699], [-83.0096916, 40.0000656],
           [-83.0096836, 40.0000648], [-83.0096756, 40.0000655], [-83.0096593, 40.0000699], [-83.009649, 40.000076],
           [-83.0096376, 40.0000837], [-83.0095308, 40.0000781], [-83.0095277, 40.0000669], [-83.0095198, 40.0000571],
           [-83.0095082, 40.0000499], [-83.009494, 40.0000462], [-83.0094791, 40.0000462], [-83.0094796, 40.0000405],
           [-83.0094806, 40.0000278], [-83.0094845, 39.9999825], [-83.0093661, 39.9999783], [-83.0093499, 39.9999775],
           [-83.0093469, 40.0000148], [-83.0093025, 40.0005582], [-83.0092743, 40.0007983], [-83.0092568, 40.0009547],
           [-83.0092392, 40.0011119], [-83.0092369, 40.0011321], [-83.0092332, 40.001161], [-83.009208, 40.0013895],
           [-83.0092345, 40.0013909], [-83.0093688, 40.0013982], [-83.0093709, 40.0013842], [-83.0095611, 40.0013608],
           [-83.0096587, 40.0013487], [-83.0097564, 40.0013367], [-83.0097983, 40.0013315], [-83.0097954, 40.0013147],
           [-83.0097734, 40.001189], [-83.0095521, 40.0011779], [-83.0095329, 40.0010808], [-83.009618, 40.0010709],
           [-83.0095842, 40.0008888], [-83.0094879, 40.0008827], [-83.009421, 40.0005119], [-83.0096464, 40.0004844]]

TOP = 12.5      # the scaffold's top, estimated
W = 0.5         # a scaffold member, wide and deep


def draw(h):
    part = h.part
    s = h.site(4)       # along the spine, north; out east
    s0 = h.site(0)      # north / east metres, for what was traced from the aerial image
    p = []

    # the glazed gallery spine under the grid, from the south blocks to the north block
    p.append(part(s.box(-57, 72, -3.5, 7.5), 0, 8.5))
    # the narrow galleries between the spine and Weigel Hall (the OSM outline's edge along Weigel)
    p.append(part(s.ring([(-18.7, -3.5), (22.0, -11.6), (22.1, -19.9), (42.2, -24.1), (43.8, -17.0),
                          (54.4, -19.4), (54.4, -3.5)]), 0, 8.0))
    # the north block, to the Oval side, its west edge on the other grid
    p.append(part(s.ring([(54.3, -38.3), (70.0, -41.5), (72.8, -29.8), (74.7, -21.6), (78.4, -5.6),
                          (80.0, -5.5), (80.0, -3.5), (54.4, -3.5)]), 0, 9.0))

    # the south end: a lower gallery block, then the brick block on the plaza
    p.append(part(s0.box(-42, -22.5, -25, -2), 0, 9.0))
    p.append(part(s0.box(-60.5, -46, -31, -2), 0, 11.0))
    # the brick towers, after the Armory: a short one at the west corner, the tall cylinder, the split half-shells,
    # the square pier, and a short round one east of the entrance
    p.append(part(s0.circle(-63, -28.5, 2.7, 24), 0, 8.5))
    p.append(part(s0.circle(-64, -23.5, 2.8, 24), 0, 19.0))
    p.append(part(s0.arc(-70.6, -19.4, 0.4, 3.4, 180, 360, 12), 0, 18.0))
    p.append(part(s0.arc(-70.6, -18.0, 0.4, 3.4, 0, 180, 12), 0, 18.0))
    p.append(part(s0.box(-64.5, -61, -14.5, -10.5), 0, 14.0))
    p.append(part(s0.circle(-52.5, 4.9, 2.2, 24), 0, 7.5))

    # the scaffold: three top rails the whole length of the spine
    for o in (-3.5, 2.0, 7.5):
        p.append(part(s.box(-77.5, 80.5, o - W / 2, o + W / 2), TOP - W, TOP))
    # cross beams every 13 m
    for a in range(-77, 81, 13):
        p.append(part(s.box(a - W / 2, a + W / 2, -3.75, 7.75), TOP - W, TOP))
    # the arm across the south block, at the brick block's north face
    for y in (-46, -42):
        p.append(part(s0.box(y - W / 2, y + W / 2, -30.5, 2.6), TOP - W, TOP))
    # posts of the open bays: over the entrance stair in the south and the ramp in the north
    for a in (-77, -70.5, -64, 74, 80):
        for o in (-3.5, 7.5):
            p.append(part(s.box(a - W / 2, a + W / 2, o - W / 2, o + W / 2), 0, TOP))

    return {
        'o': [OUTLINE],
        'p': p,
        'v': 340,
        'g': [
            '...........',
            '.#.#.......',
            '.#.#.......',
            '.#.#.######',
            '.#.#.#.#.#.',
            '##.#######.',
            '####.#.#.#.',
            '####.######',
            '####.#.#.#.',
            '####.#.#.#.',
            '...........',
        ],
    }
