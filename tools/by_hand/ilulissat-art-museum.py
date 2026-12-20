"""Ilulissat Art Museum (Ilulissat Kunstmuseum), Aron Mathiesenip Aqqutaa 7, Ilulissat, Greenland: the former colony
manager's house, built in 1923 to designs by Helge Bojsen-Møller, a museum since 1995.

A red wooden house with blue trim on a white and stone plinth, its roofs of grey slate. The main block runs
north-south with two full storeys under a hipped roof. On its west side a steep cross gable with a storey and a half
in it (two windows in the gable and an attic window above) faces down the slope, with a small gabled porch reached
by a stair. In front of the south facade is a stone-walled terrace with a railing (the "ART MUSEUM" sign hangs on it).

Sources: OpenStreetMap way 405944254 (tagged as the museum, Wikidata Q84737718), whose outline matches the Google
aerial to well under a metre and is kept as it is. The photograph published by Scan Magazine (Feb 2025, credited to the
museum), taken from the west-south-west, shows the cross gable and the south facade. The aerial gives the roofs: one
long ridge north-south with its east slope unbroken, the cross gable's sunlit south slope reaching the main ridge, the
porch stair on the west, and the terrace south of the house. Nothing about the size is published. Estimated from the
photograph, scaled to the gable's width in the outline (7.4 m): the cross gable's eaves 3.4 m and ridge 8.0 m, the main
block's eaves 4.8 m and ridge 8.4 m, the porch 4.4 m, the terrace 1.2 m, all above the ground on the downhill side.

Frame: h.site(8) at the pin, which lies inside the house: `along` runs north (8 degrees east of north, with the
house), `out` runs east, in metres. The pin is on the building.
"""

# Corners of OpenStreetMap way 405944254, in the frame (along, out).
OUTLINE = [(-7.6, -2.4), (-7.6, -4.4), (-4.4, -4.4), (-4.4, -5.7), (3.0, -5.7), (3.0, -4.4), (9.1, -4.3), (9.1, 5.7),
           (-7.7, 5.6), (-7.7, 2.5), (-12.9, 2.6), (-12.9, -2.4)]


def draw(h):
    s = h.site(8)
    part = h.part
    p = []
    # The main block: two storeys under a hipped roof, its ridge running north-south.
    p.append(part(s.box(-7.7, 9.1, -4.4, 5.7), 0, 8.4, 3.6, 'hipped'))
    # The cross gable facing west, its ridge running out to the main ridge.
    cross = part(s.box(-4.4, 3.0, -5.7, 0.6), 0, 8.0, 4.6, 'gabled')
    cross[6] = 1
    p.append(cross)
    # The porch on the gable front, reached by the stair.
    porch = part(s.box(-1.6, 0.9, -7.0, -5.7), 0, 4.4, 1.0, 'gabled')
    porch[6] = 1
    p.append(porch)
    # The chimney just south of the cross ridge.
    p.append(part(s.box(-1.9, -1.2, 0.3, 1.0), 7.0, 9.3))
    # The stone-walled terrace in front of the south facade.
    p.append(part(s.box(-12.9, -7.6, -2.4, 2.6), 0, 1.2))
    # Its mark: the steep west gable with the porch, and the two-storey block beside it under its hipped roof.
    mark = ['...#.......',
            '..###......',
            '.#####.....',
            '#######.##.',
            '###########',
            '#.#.###.#.#',
            '#######.#.#',
            '#.#.#.#####',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    # Seen from the west-south-west, up the slope, as in the photograph: the gable and the south facade.
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 65, 'g': mark}
