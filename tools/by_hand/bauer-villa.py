"""Bauer Villa (Bauerova vila), Libodřice 111 (Josef Gočár, 1912 to 1914), cubist villa now run by the Museum of
Decorative Arts in Prague.

From the five photographs on Wikimedia Commons (Category:Bauerova vila: "Bauerova vila - Libodřice.JPG", "- 2", "- 3",
"Bauerova vila.jpg", "Vila Libodřice.JPG"), all of the garden front, and Esri aerial imagery: a two-storey block on
a stone plinth under a broken (mansard) roof that shows its steep lower slope at the two ends, with three polygonal
bays across the garden front, the middle one wide and deep, the side ones shallow; a raised terrace on piers in front
of the middle bay with a broad stair down to the garden; two brick chimneys. Seen from above the roof is one hip with
small hips over the bays. The footprint is OpenStreetMap's (RÚIAN cadastre, way 216503881, named Bauerova vila):
18.8 by 14.6 m, the bays on its south-southwest side, as in the aerial view. No heights are published; all are
estimated from the photographs, scaled by the 18.8 m front: plinth 2.0 m, ground-floor cornice 5.8 m, bay tops and
the top of the lower roof slope 9.0 m, ridge about 11.6 m, chimneys about 12.8 m. The other three sides were not seen
in any photograph and are drawn plain. `along` runs along the garden front from west-northwest to east-southeast
(bearing 112); `out` runs from the house toward the garden (south-southwest); the front wall is at out = 1.2.
"""


def draw(h):
    s = h.site(112, 50.0062531, 15.0876306)
    part = h.part
    p = []
    # The block: plinth and ground floor up to the cornice, with the cornice's projecting band.
    p.append(part(s.box(-9.4, 9.4, -13.4, 1.2), 0, 5.4))
    p.append(part(s.box(-9.8, 9.8, -13.8, 1.6), 5.4, 5.8))
    # The broken roof: the steep lower slope in two steps, then the hip.
    p.append(part(s.box(-9.0, 9.0, -13.0, 0.8), 5.8, 7.4))
    p.append(part(s.box(-8.4, 8.4, -12.4, 0.2), 7.4, 9.0))
    p.append(part(s.box(-8.2, 8.2, -12.2, 0.0), 9.0, 11.6, 2.6, 'hipped'))
    # The upper storey stands as a wall behind the three bays, up to their tops.
    p.append(part(s.box(-6.9, 6.9, -1.0, 1.2), 5.8, 9.0))
    # The three bays, full height, each under a low hip.
    mid = [(-3.1, 0.6), (-3.1, 2.4), (-2.1, 3.5), (2.1, 3.5), (3.1, 2.4), (3.1, 0.6)]
    p.append(part(s.ring(mid), 0, 9.0))
    p.append(part(s.ring([(a * 1.06, o + 0.15) for a, o in mid]), 9.0, 10.6, 1.6, 'hipped'))
    for k in (-1, 1):
        side = [(k * 6.9, 0.6), (k * 6.9, 1.7), (k * 6.3, 2.3), (k * 3.7, 2.3), (k * 3.1, 1.7), (k * 3.1, 0.6)]
        p.append(part(s.ring(side), 0, 9.0))
        p.append(part(s.ring(side), 9.0, 10.3, 1.3, 'hipped'))
    # The chimneys, either side of the middle.
    for a in (-2.3, 2.3):
        p.append(part(s.box(a - 0.4, a + 0.4, -5.9, -5.1), 9.0, 12.8))
    # The terrace in front of the middle bay: a deck at plinth height on squat piers, and the stair to the garden.
    p.append(part(s.ring([(-4.8, 1.2), (-4.8, 4.6), (-3.8, 5.6), (3.8, 5.6), (4.8, 4.6), (4.8, 1.2)]), 1.6, 2.0))
    for a, o0, o1 in ((-4.6, 3.6, 4.6), (4.6, 3.6, 4.6), (-3.4, 4.8, 5.6), (3.4, 4.8, 5.6)):
        p.append(part(s.box(a - 0.45, a + 0.45, o0, o1), 0, 1.6))
    for i, z in enumerate((1.6, 1.2, 0.8, 0.4)):
        p.append(part(s.box(-1.9, 1.9, 5.6 + 0.75 * i, 5.6 + 0.75 * (i + 1)), 0, z))
    # The ground it covers: OpenStreetMap's outline (along, out of each corner).
    ring = [(2.5, 3.0), (0.1, 3.7), (-2.4, 2.9), (-3.1, 1.9), (-4.6, 2.4), (-6.9, 1.8), (-6.9, 1.2), (-9.4, 1.2),
            (-9.5, -13.4), (9.2, -13.4), (9.4, 1.3), (6.9, 1.2), (6.9, 1.8), (4.6, 2.4), (3.1, 2.0)]
    # Its mark: the garden front, the mansard ends, three bays, the terrace and its stair.
    mark = ['...#...#...',
            '..#######..',
            '.#########.',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '...#####...',
            '..#######..']
    # The camera looks north-northeast at the garden front, as in every photograph.
    return {'o': [s.ring(ring)], 'p': p, 'v': 22, 'g': mark}
