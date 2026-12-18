"""Kyoto National Museum, Kyoto: the Meiji Kotokan, the former Imperial Museum of Kyoto (Katayama Tokuma, 1892 to 1895).

The record's pin stands at the west front of the Meiji Kotokan, the museum's brick hall in the French Renaissance
manner (an Important Cultural Property), on the axis from the main gate on Yamato-oji past the fountain with Rodin's
Thinker. That is the building drawn here. Taniguchi Yoshio's Heisei Chishinkan (2014), north of it across the lawn, is
left as OpenStreetMap maps it: no source seen gives its heights.

Sources: the museum's base plan for the hall's seismic retrofit (kyohaku.go.jp, meiji-master-plan.pdf), with its
room plan and its description: a building area of 2,896.5 m2, one storey, three courtyards, seven square-plan domes
under slate, the ranges between them under tile; OpenStreetMap's footprint pieces (ways 457378520 to 457378540, from
the GSI base map), which match that plan within a metre or so and give the plan dimensions used here; Esri satellite
imagery (the seven domes, the hipped roof over the central hall, the open east courtyard, which OpenStreetMap maps as
roofed); and Wikimedia Commons photographs of the west front ("Kyoto National Museum 20200909 02.jpg", straight on;
"Special Exhibition Hall of the Kyoto National Museum 20051112-01.jpg", from the south-west).

Published: the building area and the plan. Measured from the footprint: the main block about 75 by 39 m with its
north and south courtyards, the storage wing behind it about 37 by 26 m round the east courtyard. Estimated from the
photographs (scaled from the 15 m wide pedimented porch): the pediment's cornice at 9.7 m and apex at 12.5 m, the
central dome at about 17 m, the corner domes at about 13.5 m, the ranges at about 9 m to the balustrade. The central
hall's roof, the storage wing and its two domes are estimated from the satellite view.

`along` runs north-north-east up the west front (bearing 2.7, as the footprint lies); `out` runs east, into the
building. The origin is the record's pin, 1 m in front of the porch steps; the main block spans along = -28.4 to 46.5.
"""


def draw(h):
    s = h.site(2.7, 34.9899, 135.77286)
    p = []

    def add(a0, a1, o0, o1, base, top, roof=0, shape='', across=0):
        p.append([[s.box(a0, a1, o0, o1)], base, top, roof, shape, None, across])

    S, N = -28.4, 46.5          # the south and north fronts of the main block
    F, FW, B = 6.7, 8.1, 46.1   # the pavilions' front, the ranges' front, the back of the main block
    X, E = 60.5, 72.0           # the storage wing's back range

    # The four corner pavilions, each under a square dome.
    for a0, a1 in ((S, -16.6), (34.8, N)):
        for o0, o1 in ((F, 19.8), (34.7, B)):
            add(a0, a1, o0, o1, 0, 13.5, 4.5, 'dome')
    # The ranges between them, tiled, with the balustrade at about 9 m: the west front either side of the porch,
    # the north and south wings, and the east range either side of the central hall.
    for a0, a1 in ((-16.6, 0.0), (17.8, 34.8)):
        add(a0, a1, FW, 19.1, 0, 10.8, 2.0, 'gabled')
        add(a0, a1, 35.4, B, 0, 10.8, 2.0, 'gabled')
    add(-27.8, -17.1, 19.8, 34.7, 0, 10.8, 2.0, 'gabled')
    add(35.4, 45.7, 19.8, 34.7, 0, 10.8, 2.0, 'gabled')
    # The central pavilion over the entrance hall, its square dome, and the pedimented porch facing the gate.
    add(0.0, 17.8, F, 21.0, 0, 10.5)
    add(1.8, 16.0, 7.4, 20.4, 10.5, 17.0, 6.5, 'dome')
    add(1.4, 16.4, 3.0, 9.0, 0, 12.5, 2.8, 'gabled', 1)
    add(2.2, 15.6, 1.0, 3.0, 0, 1.3)
    # The central hall behind it, under a hipped roof.
    add(0.0, 17.8, 21.0, B, 0, 15.0, 5.0, 'hipped')
    # The storage wing round the east courtyard, with a small dome at each of its back corners.
    add(16.8, 27.5, B, X, 0, 10.0, 2.0, 'gabled')
    add(-9.7, 1.0, B, X, 0, 10.0, 2.0, 'gabled')
    add(2.0, 16.0, X, E, 0, 10.0, 2.0, 'gabled')
    add(16.0, 27.5, X, E, 0, 12.5, 4.0, 'dome')
    add(-9.7, 2.0, X, E, 0, 12.5, 4.0, 'dome')

    outline = [s.ring([(S, F), (-16.6, F), (-16.6, FW), (0.0, FW), (0.0, F), (1.4, F), (1.4, 1.0), (16.4, 1.0),
                       (16.4, F), (17.8, F), (17.8, FW), (34.8, FW), (34.8, F), (N, F), (N, B), (27.5, B),
                       (27.5, E), (-9.7, E), (-9.7, B), (S, B)])]
    # Its mark: the west front, the central dome over the pediment, a corner dome at each end.
    mark = ['.....#.....',
            '...#####...',
            '##..###..##',
            '##.#####.##',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the main gate: the camera looks east at the west front.
    return {'o': outline, 'p': p, 'v': 93, 'g': mark}
