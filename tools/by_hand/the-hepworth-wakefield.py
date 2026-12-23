"""The Hepworth Wakefield, Gallery Walk, Wakefield (David Chipperfield Architects, 2008-2011, opened 21 May 2011).

Ten trapezoidal blocks of pigmented, cast-in-place concrete on the south bank of the River Calder, beside the weir,
each with its own low pitched roof and a rooflight band that lights the upper galleries. Sources: the Wikipedia
article (ten trapezoidal blocks, pitched roofs, 1,600 m2 of galleries); OpenStreetMap way 150573971 (named, tagged
Q1567478), whose outline matches the aerial image and is kept as `o`; Esri World Imagery at zoom 19, from which each
block's four corners were traced (they are not on one grid, so the rings are given in [lon, lat]); and photographs on
Wikimedia Commons: "Hepworth Gallery, Wakefield, evening (7573492102).jpg" and "A view across the River Calder towards
the Hepworth ... (31st May 2024) 001.jpg" (the river front from the north and northwest), "Hepworth Gallery -
geograph.org.uk - 5833690.jpg" (the river front) and "The Hepworth Art Gallery, Wakefield - geograph.org.uk -
2761582.jpg" (the east block with the lettering, from Doncaster Road).
Published: the number of blocks, the pitched roofs. Estimated from the photographs (windows, doors): every height,
11 to 15.5 m to the ridge, with the roofs about 2 m deep; the low dark block between the north blocks (a shadowed
lower roof in the aerial image) at 8 m. The ground is treated as level. No local frame is used (the blocks' corners are
absolute [lon, lat]), so there is no `along` or `out`. v = 160: the camera looks south-southeast across the river.
"""

OUTLINE = [[-1.4916784, 53.6761222], [-1.4915336, 53.6760046], [-1.4915711, 53.675984], [-1.4915385, 53.6759408],
           [-1.4915175, 53.6759157], [-1.4915486, 53.6758961], [-1.4914906, 53.6758394], [-1.4915926, 53.675806],
           [-1.4915577, 53.6756964], [-1.4912975, 53.6757377], [-1.4912868, 53.6757155], [-1.4911194, 53.6757515],
           [-1.4911275, 53.6757897], [-1.4908576, 53.6758489], [-1.490873, 53.6758961], [-1.4906527, 53.6759263],
           [-1.4907895, 53.6761217], [-1.4909397, 53.6761059], [-1.4909558, 53.6761487], [-1.4911462, 53.6760995],
           [-1.4911731, 53.6761313], [-1.4913512, 53.6761111], [-1.4914177, 53.6761932], [-1.4916784, 53.6761222]]

# name: (corners [lon, lat], top m, roof m)
BLOCKS = {
    # the river front, west to east
    'northwest': ([[-1.491607, 53.676131], [-1.491356, 53.676191], [-1.491242, 53.676048], [-1.49148, 53.676005]], 14.0, 2.0),
    'north': ([[-1.491296, 53.676113], [-1.491115, 53.676134], [-1.491061, 53.676046], [-1.491209, 53.676001]], 13.0, 2.0),
    'north-middle': ([[-1.49109, 53.676107], [-1.490896, 53.67615], [-1.490838, 53.675954], [-1.49099, 53.675951]], 15.5, 2.0),
    'northeast': ([[-1.490875, 53.676113], [-1.490744, 53.676126], [-1.49061, 53.675927], [-1.490829, 53.675903]], 15.0, 2.0),
    # the middle row
    'west-narrow': ([[-1.491508, 53.675994], [-1.491249, 53.676045], [-1.491233, 53.676009], [-1.491464, 53.675927]], 12.0, 2.0),
    'west-middle': ([[-1.491501, 53.675909], [-1.491245, 53.676007], [-1.49116, 53.675906], [-1.491437, 53.675851]], 13.5, 2.0),
    'centre': ([[-1.49116, 53.675925], [-1.490842, 53.675951], [-1.490825, 53.675835], [-1.491057, 53.675798]], 12.5, 2.0),
    # the south front, to the garden
    'southwest': ([[-1.491535, 53.675813], [-1.491267, 53.675851], [-1.491238, 53.675718], [-1.491517, 53.675705]], 11.0, 2.0),
    'south': ([[-1.491269, 53.675892], [-1.49116, 53.675906], [-1.491061, 53.675776], [-1.491238, 53.675721]], 13.5, 2.0),
}
LOW = [[-1.491209, 53.676001], [-1.491061, 53.676046], [-1.491008, 53.675951], [-1.491182, 53.675941]]


def draw(h):
    part = h.part
    p = []
    for corners, top, roof in BLOCKS.values():
        ring = corners + [corners[0]]
        p.append(part(ring, 0, top, roof, 'gabled'))
    p.append(part(LOW + [LOW[0]], 0, 8.0))
    return {
        'o': [OUTLINE],
        'p': p,
        'v': 160,
        'g': [
            '...........',
            '...........',
            '.....##....',
            '..#.####.#.',
            '.##.####.##',
            '.##.####.##',
            '.##.####.##',
            '.##.####.##',
            '.##.####.##',
            '...........',
            '...........',
        ],
    }
