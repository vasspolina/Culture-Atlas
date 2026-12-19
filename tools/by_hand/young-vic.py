"""Young Vic, 66 The Cut, Waterloo, London (Frank Dunlop's theatre of 1970 on a bomb site and a butcher's shop;
rebuilt round the kept auditorium and shop by Haworth Tompkins, reopened October 2006).

Sources: the photographs of the street front on Wikimedia Commons ("Young Vic theatre London sept 07.jpg",
"Young Vic Theatre, Southwark.jpg", "The Young Vic - geograph.org.uk - 920578.jpg", "Young Vic.jpg"), Esri World
Imagery over the block, and OpenStreetMap's outlines (way 109866484 "The Young Vic", the auditorium with its four
chamfered corners; way 109866481 to its west, the shop, foyer and studio; way 1193611064 to its east, by Greet Street).
Published: the auditorium's outer wall carries 180 painted panels of 8 by 4 ft behind aluminium mesh (Public Art Online),
which the photographs show as four rows of upright panels, about 9.8 m, over a black base. Estimated from the
photographs, scaled from the butcher's shop (a shop storey, two brick storeys and a slate mansard): the auditorium 13.5 m
with a roof light to 15 m, the shop's parapet 10.2 m and its mansard 12.2 m, the two-storey glazed foyer 7.5 m, the
brick studio at the west end 10 m, the long block behind them 11 m, the low wing on the Greet Street side 9 m.
`along` runs west-south-west down The Cut, from the Greet Street side towards the Old Vic; `out` runs back from the
street (the auditorium's front is at out = -11.5, the kerb at about -21).
"""


def draw(h):
    s = h.site(242, 51.50328, -0.10732)
    part = h.part
    p = []
    # The auditorium, as OpenStreetMap outlines it: a box of about 27 by 23 m with its corners cut.
    hall = [(11.0, 11.6), (-10.6, 11.4), (-12.8, 9.4), (-13.2, -9.8), (-11.0, -11.8), (11.0, -11.3), (13.7, -9.1),
            (12.9, 9.4)]
    ca = sum(a for a, o in hall) / len(hall)
    co = sum(o for a, o in hall) / len(hall)
    inset = [(ca + (a - ca) * 0.97, co + (o - co) * 0.97) for a, o in hall]
    # The black base under the mesh, a little in, then the mesh-clad walls, then the roof light over the stage.
    p.append(part(s.ring(inset), 0, 3.8))
    p.append(part(s.ring(hall), 3.8, 13.5))
    p.append(part(s.box(-6, 6, -3, 5), 13.5, 15.0))
    # The butcher's shop, the old foyer: a narrow brick house with its slate mansard set behind the parapet.
    p.append(part(s.box(14.0, 20.5, -11.4, 1.0), 0, 10.2))
    p.append(part(s.box(14.0, 20.5, -10.8, -3.0), 10.2, 12.2, 2.0, 'mansard'))
    # The 2006 foyer and bar: two storeys, the upper one glazed behind a terrace.
    p.append(part(s.box(20.5, 34.5, -11.5, 1.0), 0, 7.5))
    # The brick studio that closes the front at the west end.
    p.append(part(s.box(34.5, 47.0, -11.5, 1.0), 0, 10.0))
    # Behind the shop, foyer and studio, the long block with its ribbon windows that rises over the foyer.
    p.append(part(s.ring([(13.5, 1.0), (47.0, 1.0), (46.8, 7.7), (46.1, 13.3), (16.0, 10.5), (13.5, 10.3)]), 0, 11.0))
    # The lower wing on the east side of the auditorium, towards Greet Street.
    p.append(part(s.ring([(-13.1, -8.5), (-21.9, -8.2), (-21.9, 10.7), (-10.7, 12.4), (-10.6, 11.4), (-12.8, 9.4)]), 0, 9.0))
    outline = [(-21.9, -8.2), (-13.1, -8.5), (-13.2, -9.8), (-11.0, -11.8), (11.0, -11.3), (14.2, -11.0), (31.5, -11.5),
               (46.5, -11.5), (47.0, -1.6), (47.0, 6.4), (46.8, 7.7), (46.1, 13.3), (16.0, 10.5), (15.9, 9.5), (12.9, 9.4),
               (11.0, 11.6), (-10.6, 11.4), (-10.7, 12.4), (-21.9, 10.7)]
    # Its mark: the narrow shop house with its mansard beside the tall mesh box over its black base.
    mark = ['....#######',
            '.#..#.#.#.#',
            '###.##.#.##',
            '###.#.#.#.#',
            '#.#.##.#.##',
            '###.#.#.#.#',
            '#.#.#######',
            '###.#######',
            '###.#######',
            '#.#.#######',
            '#.#.#######']
    # Seen from The Cut, as in the photographs: the camera looks north-north-west at the street front.
    return {'o': [s.ring(outline)], 'p': p, 'v': 335, 'g': mark}
