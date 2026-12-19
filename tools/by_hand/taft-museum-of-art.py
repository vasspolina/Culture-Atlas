"""Taft Museum of Art, 316 Pike Street, Cincinnati: the Baum-Longworth-Taft house (1820, Federal style, architect
unrecorded, sometimes given to James Hoban), a museum since 1932, and the wing at its back by Ann Beha Architects (2004).

The house: a square central block of a raised basement and two storeys, the upper one lit by oval windows, under a low
hipped roof with four chimneys; a portico of four columns, set in two pairs, with a pediment, on the south-west front
over a flight of steps; a one-storey wing on each side, set back a little, under low hipped roofs, running back to the
north-east. Behind the north-west wing a flat-roofed link runs back to the 2004 wing: a gabled block with a green metal
roof, a flat block with plant on its roof, and a gallery under a long white hipped roof with a smaller one beside it,
standing on the parking deck along Butler Street, round a garden terrace.

Sources: OpenStreetMap (way 95555601 and the building parts of relation 20080002, 33 parts with heights), Esri World
Imagery at zoom 19 (the roofs at the back: the green gable, the white hipped gallery roofs, the plant deck, the link),
and photographs of the south-west front: Wikimedia Commons "Taft-Museum-of-Art-Facade.jpg" and "TaftMuseum.jpg", and
GBBN's photographs of the 2022 restoration (the front at dusk, square on; the front from the south garden).

No dimensions are published. The plan is OpenStreetMap's, which fits the aerial view: the central block 17 m square, the
portico 6.5 m wide and 2.8 m deep, the wings 11 m wide. The heights are scaled from the square-on photograph, the
central block's width (17 m) giving the scale: the basement 2.0 m, the block's cornice 8.8 m, the pediment 11.4 m, the
wings' eaves 5.5 m; the hipped roofs (2 m) and the chimneys (12 m) are estimates. OpenStreetMap's heights for the house
(central block 16 m, wings 11 m, chimneys 17.6 m) run about 1.47 times these throughout, so its heights for the back
wing are divided by the same factor (the green gabled block 16 m becomes 10.9 m, the plant block 12 m becomes 8.2 m,
the parking deck 6 m becomes 4.1 m); the white gallery roofs, which OpenStreetMap leaves out, are estimates (eaves
8 m, ridge 9.5 m). The ground is drawn flat, though the back may stand lower on Butler Street.

`along` runs north-west along the front (bearing 321) from the house's middle (39.10206, -84.50284); `out` runs
north-east, back from the front: the portico's columns stand at out = -11.1, the central block's front at -8.8, the back
of the 2004 wing at 73.7.
"""

F = 1.47   # OpenStreetMap's heights for this building over the photographed ones


def draw(h):
    s = h.site(321, 39.10206, -84.50284)
    part = h.part
    p = []

    def poly(pts, base, top, roof=0, shape=''):
        p.append(part(s.ring(pts), base, top, roof, shape))

    # The central block and its low hipped roof.
    poly([(8.6, -8.8), (8.7, 8.6), (-8.3, 8.5), (-8.3, -8.8)], 0, 10.8, 2.0, 'hipped')
    # Four chimneys at the corners of the roof, as OpenStreetMap places them.
    for a, o in ((5.5, -1.8), (5.1, 1.8), (-4.4, -1.9), (-3.9, 1.7)):
        p.append(part(s.box(a - 0.75, a + 0.75, o - 0.35, o + 0.35), 8.0, 12.0))
    # The portico: the porch at the basement's height, the steps before it, four columns in pairs, and the entablature
    # and pediment, its roof running back into the block's.
    poly([(3.8, -8.8), (-2.7, -8.8), (-2.7, -11.6), (3.8, -11.6)], 0, 2.0)
    p.append(part(s.box(-1.2, 2.3, -15.0, -11.6), 0, 1.0))
    for a in (-2.2, -1.5, 2.8, 3.5):
        p.append(part(s.box(a - 0.3, a + 0.3, -11.4, -10.8), 2.0, 8.2))
    p.append(part(s.box(-3.1, 4.2, -11.9, -1.0), 8.2, 11.4, 2.2, 'gabled'))

    # The wings, as OpenStreetMap draws their hipped roofs (flat tops and sloping pieces), at the photographed heights:
    # eaves 5.5 m, ridge 7.5 m.
    eave, ridge = 5.5, 7.5
    wing_flat = [
        [(-8.3, 8.5), (-8.3, -1.8), (-14.2, -1.8), (-14.2, 8.5)],
        [(15.4, 2.1), (15.3, -1.6), (8.6, -1.6), (8.7, 2.0)],
    ]
    wing_slopes = [
        [(19.6, 19.3), (19.6, 22.0), (15.3, 22.0), (15.3, 19.3)],
        [(15.4, 2.1), (15.3, 19.3), (19.6, 16.7), (19.8, -6.6), (15.3, -1.6)],
        [(11.2, 11.8), (8.7, 8.6), (-14.2, 8.5), (-17.2, 11.7)],
        [(-14.2, 8.5), (-14.2, -1.8), (-19.0, -6.5), (-19.0, 6.4), (-17.2, 6.3), (-17.2, 11.7)],
        [(-8.3, -1.8), (-14.2, -1.8), (-19.0, -6.5), (-8.3, -6.5)],
        [(8.7, 2.0), (11.2, 6.0), (11.2, 11.8), (8.7, 8.6)],
        [(19.8, -6.6), (8.6, -6.6), (8.6, -1.6), (15.3, -1.6)],
        [(15.3, 19.3), (11.3, 16.7), (11.2, 6.0), (15.4, 2.1)],
        [(15.4, 2.1), (8.7, 2.0), (11.2, 6.0)],
        [(9.9, 19.4), (9.9, 16.7), (11.3, 16.7), (15.3, 19.3), (19.6, 16.7), (19.6, 19.3)],
    ]
    for r in wing_flat:
        poly(r, 0, ridge)
    for r in wing_slopes:
        poly(r, 0, ridge, ridge - eave, 'skillion')

    # The link behind the north-west wing, flat-roofed, to the 2004 wing.
    poly([(15.3, 22.0), (15.3, 19.3), (9.9, 19.4), (9.9, 25.3), (7.9, 25.2), (7.8, 34.4), (9.7, 34.4), (9.4, 49.5),
          (15.0, 49.6)], 0, round(11.0 / F, 1))
    # The 2004 wing: the parking deck under the gallery, the block with plant on its roof, the green gabled block and
    # the strips beside it, OpenStreetMap's rings at its heights over F.
    deck = round(6.0 / F, 1)
    poly([(-7.4, 73.4), (-22.7, 73.2), (-22.0, 37.6), (9.6, 38.2), (9.4, 49.5), (-1.2, 49.5), (-1.3, 54.4), (-3.1, 54.4),
          (-3.5, 68.1), (-1.8, 68.2), (-1.8, 69.2), (-7.4, 69.1)], 0, deck)
    poly([(23.1, 49.8), (22.8, 72.9), (18.0, 72.8), (18.0, 73.7), (8.8, 73.6), (9.4, 49.5)], 0, round(12.0 / F, 1))
    poly([(9.4, 49.5), (8.8, 73.6), (-1.7, 73.6), (-1.2, 49.5)], 0, round(16.0 / F, 1), 2.0, 'gabled')
    poly([(-1.3, 54.4), (-3.1, 54.4), (-3.5, 68.1), (-1.8, 68.2)], 0, round(12.0 / F, 1))
    poly([(-1.8, 69.2), (-7.4, 69.1), (-7.4, 73.4), (-1.7, 73.6)], 0, round(9.0 / F, 1))
    poly([(-22.7, 73.2), (-19.0, 73.2), (-18.7, 57.0), (-22.5, 56.9)], deck, round(9.0 / F, 1))
    # The gallery on the deck, under the long white hipped roof, and the smaller white roof beside it (from the aerial).
    p.append(part(s.box(-17.5, -7.5, 41.0, 67.5), deck, 9.5, 1.5, 'hipped'))
    p.append(part(s.box(-7.5, -3.3, 55.5, 67.5), deck, 9.0, 1.2, 'hipped'))

    # The ground the building covers, as OpenStreetMap outlines it.
    outline = [(22.8, 72.9), (18.0, 72.8), (18.0, 73.7), (-22.7, 73.2), (-22.0, 37.6), (9.6, 38.2), (9.7, 34.4),
               (7.8, 34.4), (7.9, 25.2), (9.9, 25.3), (9.9, 16.7), (11.3, 16.7), (11.2, 11.8), (-17.2, 11.7),
               (-17.2, 6.3), (-19.0, 6.4), (-19.0, -6.5), (-8.3, -6.5), (-8.3, -8.8), (-2.7, -8.9), (-2.6, -11.6),
               (3.8, -11.5), (3.8, -8.8), (8.6, -8.8), (8.6, -6.6), (19.8, -6.6), (19.6, 22.0), (15.3, 22.0),
               (15.0, 49.6), (23.1, 49.8)]
    # Its mark: the front, the pediment over the block, the columns, the low wings either side.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '..#.#.#.#..',
            '###.#.#.###',
            '###.#.#.###',
            '###########']
    # Seen from the lawn on Pike Street: the camera looks north-east at the portico.
    return {'o': [s.ring(outline)], 'p': p, 'v': 51, 'g': mark}
