"""Storm King Art Center, the Museum Building, 1 Museum Road, New Windsor (a stone country house of 1935, built to
resemble a Norman chateau; architect not found). The art center is a 500-acre sculpture park; only this
house, on the hill at its middle, is drawn.

From OpenStreetMap's outline of the building (way 359620749, "Museum Building"), Esri's aerial view of the hilltop,
and two photographs on Wikimedia Commons ("Storm King Art Center views 09.jpg", the lawn front with the arched
entrance pavilion; "Storm King Museum Building Jul 12.jpg", the stone walls and dormered slate roofs close up). No
dimensions are published: every height is estimated from the photographs (two storeys of stone to eaves at about 8 m,
steep slate roofs, the tall chimney stacks), and the plan from the outline and the aerial view, which shows the main
block broader to the west than the outline (its roof reaches about 9 m past the axis). A narrow, lower wing curves away
to the north, toward the car park.

`along` runs down the main block's axis, south-southwest (bearing 207); `out` runs square to it, to the west-northwest,
toward the lawn. along = 0 is near the north end of the main block.
"""


def draw(h):
    s = h.site(207, 41.42497, -74.05930)
    part = h.part
    p = []
    # The main block: two storeys of stone under a steep hipped slate roof.
    p.append(part(s.box(-6, 21, -10, 9), 0, 17.0, 9.0, 'hipped'))
    # The entrance pavilion on the lawn front, with the two arches below: taller roof, hipped.
    p.append(part(s.box(-5, 6, 3, 13), 0, 19.0, 10.5, 'hipped'))
    # Two small gabled wings that break forward from the lawn front further south.
    p.append(part(s.box(11, 16, 8, 11.5), 0, 13.0, 4.5, 'gabled'))
    p.append(part(s.box(16.5, 21, 8, 10.5), 0, 11.0, 3.5, 'gabled'))
    # The north wing, lower, its line bending as the outline does.
    p.append(part(s.ring([(-6, -5.5), (-13.3, -4.6), (-14.3, 4.2), (-6.4, 1.7)]), 0, 10.5, 5.5, 'hipped'))
    p.append(part(s.ring([(-13.3, -4.6), (-17.1, -2.6), (-23.6, 2.2), (-19.7, 7.9), (-14.3, 4.2)]), 0, 10.0, 5.5, 'hipped'))
    # The chimney stacks: the tall one beside the pavilion, one on the north wing, one on the main roof.
    p.append(part(s.box(7, 9, 7.5, 9.5), 0, 20.0))
    p.append(part(s.box(-12.5, -11, -1, 0.5), 0, 12.5))
    p.append(part(s.box(14, 15.5, -4, -2.5), 0, 18.5))
    # The ground it covers, as OpenStreetMap outlines it, widened on the west to the roof seen from the air.
    o = s.ring([(-19.7, 7.9), (-23.6, 2.2), (-17.1, -2.6), (-13.3, -4.6), (-10.4, -5.4), (-6, -5.5), (-6, -10),
                (21, -10), (21, 10.5), (16.5, 10.5), (16, 11.5), (11, 11.5), (11, 9), (6, 9), (6, 13), (-5, 13),
                (-5, 3), (-6.4, 1.7), (-10.3, 2.4), (-14.3, 4.4)])
    # Its mark: the lawn front, the low north wing at the left, the pavilion's steep roof, the tall chimney at the right.
    mark = ['.......#...',
            '.....#.#...',
            '....####...',
            '...######..',
            '#.########.',
            '##########.',
            '###########',
            '###.#.#####',
            '###.#.#####',
            '###########']
    # Seen from the lawn, as in the photograph: the camera looks east-southeast at the entrance front.
    return {'o': [o], 'p': p, 'v': 117, 'g': mark}
