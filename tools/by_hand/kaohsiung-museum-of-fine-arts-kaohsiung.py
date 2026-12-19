"""Kaohsiung Museum of Fine Arts, 80 Meishuguan Road, Neiweipi Cultural Park (opened 1994; built 1991 to 1994).

A five-storey museum (galleries on floors 1 to 4, a lecture hall below; 27,497 m2, Chinese Wikipedia) faced in
red-brown stone. Sources: Wikimedia Commons photographs of the front from the plaza ("高雄市立美術館20240704.jpg",
"Kaohsiung Museum of Fine Arts exterior with the sky.jpg", "Kaohsiung Museum of Fine Arts 01.jpg", "Kaohsiung
Museum of Fine Arts-20250403.jpg", "高雄美術館外觀.jpg") and Esri World Imagery at zoom 19, measured in this frame.
The front, to the northeast, is a long band with a deep colonnade; behind it rise two tall square blocks, the wider
to the northwest, with a hipped glass roof between them. On the park side to the northwest three white cubes with
pyramid skylights step out one behind another; the plant block with its cooling towers closes the back; a small
pavilion with a pyramid roof stands on the entrance plaza. Oyler Wu's competition canopy "Adrift" (2020) does not
appear in the photographs up to April 2025 and is not drawn.

Every plan size is measured from the aerial photograph. OpenStreetMap's outline has the right shape but lies about
11 m northwest of the building on the imagery, whose paths and curved colonnade agree with OpenStreetMap's, so the
footprint here follows the imagery. No height is published: the band (15 m), the tall blocks (22.5 m), the cubes and
the rest are estimates from the photographs (the blocks stand about one and a half times the band) and from the
shadows on the imagery.

`along` runs down the front from its northwest end toward the southeast (bearing 123.5); `out` runs from the front
back into the building, toward the southwest; the front wall is at out = 2.
"""


def draw(h):
    s = h.site(123.5, 22.657018, 120.286247)
    part = h.part
    box = s.box
    p = []
    # The front band with its colonnade, and the lower end of it to the northwest; a pyramid skylight on its roof.
    p.append(part(box(11, 74, 2, 21), 0, 15.0))
    p.append(part(box(-0.6, 11, 2, 21), 0, 10.0))
    p.append(part(box(17, 29, 6, 19), 15.0, 17.5, 2.5, 'pyramidal'))
    # The main block behind it.
    p.append(part(box(19, 82.5, 21, 76), 0, 15.0))
    # The two tall blocks: the wide one to the northwest (deeper than it is wide), the narrow one to the southeast.
    p.append(part(box(19, 37, 21, 55), 15.0, 22.5))
    p.append(part(box(19, 37, 55, 70), 15.0, 19.0))
    p.append(part(box(66, 80, 21, 45), 15.0, 22.0))
    # The glass roof between them, sloping up from the band, and the second skylight at the back.
    p.append(part(box(37, 66, 21, 45), 15.0, 21.0, 6.0, 'hipped'))
    p.append(part(box(40, 65, 55, 67.5), 15.0, 18.0, 3.0, 'hipped'))
    # The link along the park side and the three white cubes with their pyramid skylights.
    p.append(part(box(12, 19, 21, 76), 0, 10.0))
    for a0, a1, o0, o1 in ((-0.6, 13, 22, 37), (-6.5, 12, 40, 56), (-12.5, 16, 59, 75)):
        p.append(part(box(a0, a1, o0, o1), 0, 13.0))
        am, om = (a0 + a1) / 2 + 2.5, (o0 + o1) / 2
        p.append(part(box(am - 4, am + 4, om - 4, om + 4), 13.0, 15.5, 2.5, 'pyramidal'))
    p.append(part(box(-0.6, 12, 37, 40), 0, 10.0))
    p.append(part(box(-6.5, 12, 56, 59), 0, 10.0))
    # The plant block at the back, with its row of cooling towers.
    p.append(part(box(4.4, 71, 76, 94), 0, 8.0))
    for a in (19, 25, 39, 45, 51, 57):
        p.append(part(s.circle(a, 87, 2.4, 16), 8.0, 11.0))
    # The pavilion on the entrance plaza.
    p.append(part(box(10, 27.5, -28.8, -16.3), 0, 6.0, 3.0, 'pyramidal'))
    o = [s.ring([(-0.6, 2), (74, 2), (74, 21), (82.5, 21), (82.5, 76), (71, 76), (71, 94), (4.4, 94), (4.4, 76),
                 (-12.5, 76), (-12.5, 59), (-6.5, 59), (-6.5, 40), (-0.6, 40)]),
         box(10, 27.5, -28.8, -16.3)]
    # Its mark: the front, the narrow and the wide tall block with the glass roof between, over the colonnade.
    mark = ['.##....###.',
            '.##....###.',
            '.##.##.###.',
            '.#########.',
            '###########',
            '#.#..#..#.#',
            '#.#..#..#.#',
            '###########']
    # Seen from the plaza to the northeast, as in the photographs: the camera looks southwest.
    return {'o': o, 'p': p, 'v': 213.5, 'g': mark}
