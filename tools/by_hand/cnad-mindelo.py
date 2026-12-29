"""Centro Nacional de Arte, Artesanato e Design (CNAD), Mindelo, Cape Verde (new building and restoration by Ramos Castellano
Arquitectos, 2022, as ArchDaily credits them).

Two buildings on one plot: the old white house on the square, one storey under a tiled hip, and behind it, across a paved
yard, the narrow new building wrapped in painted oil-drum lids, low at the west end and a tower at the east.
Measured off the architects' own plans and elevations on ArchDaily, which carry scale bars: every plan dimension and every
height (new building 33.3 by 6.7 m, 10.4 m and 20 m high; the house 20.4 by 12.4 m, parapet 5.6 m, ridge 7.9 m).
Photographs on ArchDaily and Flickr from the square, from the west and from above agree. The place comes from the house as
OpenStreetMap maps it, checked on Esri World Imagery; the new building is set from it by the plan. The depth of the terraces
behind the screens is an estimate. The slope of the plot (about half a metre) is left out.
`along` runs with the square, west to east; `out` runs south, towards the square. The middle of the frame is the record's pin.
"""


def draw(h):
    s = h.site(98, 16.8906185, -24.9877976)
    p = []

    # plan drawing to frame: 19.7 px to the metre, the house's front at out 37.9, its middle at along 1.6
    def A(x):
        return (x - 437) / 19.7 + 1.6

    def O(y):
        return 37.9 - (708 - y) / 19.7

    def box(x0, x1, y0, y1, z0, z1, roof=0, shape='', facing=None):
        q = h.part(s.box(A(x0), A(x1), O(y0), O(y1)), z0, z1, roof, shape)
        q[5] = facing
        p.append(q)

    # The new building: the low gallery to the west, the tower to the east, each with its screen standing above the roof.
    box(98, 361, 45, 177, 0, 9.4)
    box(98, 361, 172, 177, 9.4, 10.4)
    box(98, 103, 45, 172, 9.4, 10.4)
    box(361, 755, 45, 177, 0, 19.0)
    box(361, 755, 172, 177, 19.0, 20)
    box(361, 366, 45, 172, 19.0, 20)
    box(750, 755, 45, 172, 19.0, 20)
    # The old house: chamfered front corners, a parapet, and the tiled hip standing inside it.
    ring = [(237, 463), (638, 463), (638, 684), (614, 708), (261, 708), (237, 684)]
    p.append(h.part(s.ring([(A(x), O(y)) for x, y in ring]), 0, 5.6))
    box(267, 608, 489, 666, 5.6, 7.9, 2.3, 'hipped')
    # Its two lower wings: the east one flat, the west one under a tiled slope, with the chimney.
    box(638, 768, 463, 590, 0, 4.4)
    box(105, 237, 463, 571, 0, 4.6, 1.9, 'skillion', 278)
    box(129, 145, 505, 524, 2.6, 7.5)
    box(127, 147, 503, 526, 7.5, 7.9)
    # The glazed gallery along the back, sloping to the yard, and the screen gate that closes the yard to the east.
    box(105, 768, 407, 463, 0, 3.9, 0.7, 'skillion', 8)
    box(759, 763, 177, 407, 0, 3.2)
    # The porch over the front steps: two piers and a small tiled hip.
    box(400, 477, 708, 760, 0, 0.8)
    for x in (405, 460):
        box(x, x + 10, 789, 799, 0, 3.8)
    box(398, 477, 708, 803, 3.8, 4.7, 0.8, 'hipped')
    o = [s.box(A(98), A(755), O(45), O(177)), s.box(A(105), A(768), O(407), O(708))]
    # From the square: the lid-covered tower rising behind the low tiled house.
    mark = ['.....######',
            '.....#.#.##',
            '.....##.#.#',
            '.....#.#.##',
            '######.#.##',
            '#.#.##.#.##',
            '...######..',
            '..########.',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': o, 'p': p, 'v': 8, 'g': mark}
