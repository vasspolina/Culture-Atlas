"""Robben Island Museum: the Maximum Security Prison, Robben Island (built by prison labour, 1960s; a museum since 1997).

The record's pin (-33.8053, 18.36888) falls on open ground by the old airstrip, about 620 m south-south-west of the prison;
the model stands where the prison stands, around -33.8004, 18.3721 (OpenStreetMap's "Robben Island Prison", alt name
Maximum Security Prison, way 474688222, Wikidata Q55819532), the building the museum is known for.

Sources: OpenStreetMap, which maps the four H-shaped communal sections (C, D, E, F), the kitchens, the hall, the
hospital wing, the watchtowers and the yard walls but not the main block; an Esri World Imagery aerial (z19) laid out
in this frame and measured, for the main block: the north court, the garden court and, south of a covered passage, the
long court of B Section, whose west range holds Nelson Mandela's cell (OpenStreetMap's point for it is the origin here),
with the walled yard beyond; photographs on Wikimedia Commons ("Robben Island Maximum Security Prison administration
building.jpg", "Maximum Security Prison, Robben Island (01).jpg", "Maximum security prison, Robben Island, South Africa
(1).jpg", "Robben Island, Prison Courtyard.jpg", "Courtyard with walkway in Robben Island maximum security prison.jpg").
They show every block single-storey, stone or rendered, under low corrugated gabled roofs, with the yard walls a little
higher than the eaves. Plans are from OpenStreetMap and the aerial; no heights are published: the eaves (about 4.5 m),
ridges (6 to 7 m), walls (5 m) and watchtowers (8.5 m) are estimated from people and doors in the photographs.

`along` runs south-south-east (bearing 148.6) down the main block, from its north court to B Section and the yard;
`out` runs west-south-west, from the road and the administration building across the main block to the communal
sections. The administration building faces the road at out = -26; its front, with the flagpole, is the familiar view.
"""


def draw(h):
    s = h.site(148.6, -33.8000549, 18.3725144)
    part = h.part
    p = []
    box = s.box
    EAVE, RIDGE = 4.5, 6.5

    def block(a0, a1, o0, o1, eave=EAVE, ridge=RIDGE, shape='gabled'):
        p.append(part(box(a0, a1, o0, o1), 0, ridge, ridge - eave, shape))

    def wall(a0, a1, o0, o1, top=5.0):
        p.append(part(box(a0, a1, o0, o1), 0, top))

    # The main block: two long ranges, north, middle and south ranges between them, three courts.
    block(-62.6, 47.0, -8.0, 1.0)                # west range; B Section's cells, Mandela's among them, at its south half
    block(-62.6, 76.0, 24.5, 33.0)               # east range, running on past the yard
    block(-62.6, -56.0, 1.0, 24.5)               # north range
    block(-38.0, -32.0, 1.0, 24.5)               # middle range, between the north court and the garden court
    block(37.0, 47.0, 1.0, 24.5)                 # south range, closing B Section's court
    p.append(part(box(-15.0, -9.0, -10.0, 40.0), 0, 4.0))   # the covered passage across, south of the garden court
    # The walled yard south of B Section, and the wall of the narrow yards along the east range.
    wall(46.5, 77.0, -20.3, -19.7)
    wall(76.4, 77.0, -20.0, 24.5)
    wall(-6.0, 76.0, 40.0, 40.6)
    wall(75.7, 76.3, 33.0, 40.6)
    # Along the road: the hospital wing, the administration building and the small wing south of it.
    block(-63.7, -35.2, -24.4, -11.0, 4.0, 6.5)
    block(-35.2, 3.0, -26.0, -11.0, 4.5, 7.0)
    block(17.7, 48.8, -18.4, -8.3, 4.0, 5.5)

    # The four communal sections, each an H: two long cell wings joined by a wide stem.
    def h_block(a0, a1, o0, o1):
        block(a0, a0 + 8.6, o0, o1, 4.0, 6.0)
        block(a1 - 8.6, a1, o0, o1, 4.0, 6.0)
        block(a0 + 4.0, a1 - 4.0, o0 + 16.0, o1 - 16.0, 4.0, 6.2)
    h_block(-72.0, -40.5, 42.2, 89.2)            # C Section
    h_block(-72.4, -40.9, 118.5, 165.5)          # F Section
    h_block(-27.2, 4.4, 79.8, 126.8)             # D Section
    h_block(17.5, 49.0, 118.8, 165.7)            # E Section
    # Kitchens and the hall, at the far side.
    block(-26.5, 0.5, 185.3, 195.7, 4.5, 6.5)
    block(-26.7, 0.4, 196.6, 214.4, 4.5, 6.5)
    block(8.8, 49.2, 187.2, 204.7, 5.0, 7.5)
    # Walls: the long west wall and the walls of E Section's yard.
    wall(-86.1, 61.0, 175.5, 176.1)
    wall(10.2, 10.8, 114.0, 175.8)
    wall(10.5, 60.4, 114.1, 114.7)
    # Watchtowers at the corners of the fences.
    for a, o in ((59.4, -24.0), (-12.1, 172.6), (-31.0, 210.3), (58.4, 230.2), (-98.9, 217.1)):
        p.append(part(box(a - 2.0, a + 2.0, o - 2.0, o + 2.0), 0, 8.5, 1.5, 'pyramidal'))

    o = [box(-62.6, 47.0, -8.0, 33.0), box(47.0, 76.0, 24.5, 33.0), box(46.5, 77.0, -20.3, 24.5),
         box(-63.7, -35.2, -24.4, -11.0), box(-35.2, 3.0, -26.0, -11.0), box(17.7, 48.8, -18.4, -8.3),
         box(-72.0, -40.5, 42.2, 89.2), box(-72.4, -40.9, 118.5, 165.5), box(-27.2, 4.4, 79.8, 126.8),
         box(17.5, 49.0, 118.8, 165.7), box(-26.7, 0.5, 185.3, 214.4), box(8.8, 49.2, 187.2, 204.7)]
    # Its mark: the long, low administration building with its gable end, and a watchtower beside it.
    mark = ['.........#.',
            '........###',
            '........#.#',
            '........###',
            '..####...#.',
            '.######..#.',
            '########.#.',
            '#.#..#.#.#.',
            '#.#..#.#.#.',
            '########.#.',
            '###########']
    # From the road, looking south-west at the administration building's front.
    return {'o': o, 'p': p, 'v': 238.6, 'g': mark}
