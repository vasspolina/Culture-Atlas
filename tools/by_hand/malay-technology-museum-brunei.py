"""Malay Technology Museum (Muzium Teknologi Melayu), Kota Batu, Bandar Seri Begawan: opened in 1988, a gift of the Royal
Dutch Shell group. Two long three-storey wings at a right angle, white piers the full height under Malay roofs (a low
skirt with a steep gabled top), an eight-sided hall where they meet, and a twin-gabled porch on each long side of the
front wing.

The plan is read off Esri World Imagery at zoom 19; OpenStreetMap's outline (way 1209443166) has the same two wings
within a metre or two and leaves out the eight-sided hall and the porches. The fronts come from photographs that show
the museum's name board before them (bruneimaps.com, Holidify, a Flickr view, the Brunei history centre's page).
Nothing is published for the heights. Read from the photographs: eaves 10.5 m (three storeys of windows on the side of
the north wing), ridge about 15, porch eaves 3.5 against the doors. Estimated: the height of the eight-sided hall, seen
only from above and given the eaves of the wings; the low end bay at the south-west.

`along` runs with the front wing (bearing 48.8, north-east), `out` runs to its right, south-east towards the river;
both from the pin. The entrance is on the north-west side, on the drive.
"""


def draw(h):
    s = h.site(48.8)
    p = []

    def add(a0, a1, o0, o1, z0, z1, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), z0, z1, roof, shape))

    # The front wing and the north wing: walls, the skirt of the roof, the gabled top.
    add(-31, 7, -11.5, 4, 0, 10.5)
    add(-32, 7, -12.5, 5, 10.5, 12.2, 1.7, 'hipped')
    add(-30, 7, -8, .5, 11.6, 15, 3.4, 'gabled')
    add(6.5, 21, -58, -11.5, 0, 10.5)
    add(5.5, 22, -58.6, -11.5, 10.5, 12.2, 1.7, 'gabled')
    add(9.5, 18, -58, -11.5, 11.6, 15, 3.4, 'gabled')
    # The low bay on the south-west end of the front wing.
    add(-37.5, -31, -9.5, 2, 0, 10.5, 1.5, 'hipped')
    # The eight-sided hall at the corner.
    p.append(h.part(s.circle(14.5, -4.5, 8, 8), 0, 10.5))
    p.append(h.part(s.circle(14.5, -4.5, 8.8, 8), 10.5, 14.5, 4, 'pyramidal'))
    # The porches: two gabled canopies side by side on posts, one to the drive and one to the river.
    for o0, o1 in ((-22, -11.5), (4, 10.5)):
        for a in (-13.6, -9.2):
            add(a, a + 4.4, o0, o1, 3.5, 6.3, 2.8, 'gabled')
            for o in (o0 + .3, o1 - .9):
                add(a + .2, a + .7, o, o + .5, 0, 3.5)
                add(a + 3.7, a + 4.2, o, o + .5, 0, 3.5)

    outline = [s.ring([(-37.5, -9.5), (-31, -9.5), (-31, -11.5), (6.5, -11.5), (6.5, -58), (21, -58), (21, -9.5), (22.5, -4.5),
                       (19, 2.5), (11, 3.5), (7, 4), (-31, 4), (-31, 2), (-37.5, 2)])]
    # The long front: roof with its raised top, tall piers, the twin gables of the porch.
    mark = ['..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.###.#.#',
            '#.########.',
            '###########']
    return {'o': outline, 'p': p, 'v': 139, 'g': mark}
