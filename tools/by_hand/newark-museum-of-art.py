"""The Newark Museum of Art, 49 Washington Street, Newark: the limestone building (Jarvis Hunt, 1926), the former YMCA (YWCA in some sources) to
its south, the Ballantine House (George Edward Harney, 1885) and the wings behind, joined by Michael Graves in 1989.

The plan is OpenStreetMap's outline with the roofs measured inside it from the State of New Jersey's 2020 orthophotograph
(0.19 m to the pixel). The street fronts come from three photographs on Wikimedia Commons (Newark Museum Facade.jpg, The
Newark Museum of Art (55175400957).jpg, Newark Museum sunny jeh.jpg); their heights are estimates, scaled by the mapped
widths of the Ballantine House (16.5 m) and the limestone front (31 m with its low ends). The rear wings were seen only
from above, so their heights are guesses; that the garden carriage house is the museum's is unconfirmed. `q` takes pixels of the orthophotograph turned square to the street: `along`
runs from the garden to Washington Street (bearing 116.5), `out` runs down the street, north to south.
"""


def draw(h):
    s = h.site(116.5, 40.743065, -74.1717)
    m = 170 / 900

    def q(a0, a1, o0, o1):
        return s.box(a0 * m, a1 * m, o0 * m, o1 * m)

    part = h.part
    p = [
        # The limestone front: a tall block with a lower one at each end, a cornice, and a low glazed roof along the top.
        part(q(112, 150, -65, 50), 0, 18.6),
        part(q(110, 152, -67, 52), 18.6, 19.6),
        part(q(118, 144, -55, 40), 19.6, 21.0, 1.2, 'hipped'),
        part(q(103, 148, -89, -65), 0, 8.4),
        part(q(110, 148, 50, 74), 0, 8.4),
        # The doorway and its steps.
        part(q(150, 153, -16, 1), 0, 7.4),
        part(q(153, 161, -14, -1), 0, 1.2),
        # Behind it: the upper galleries with the red plant room, then the galleries round the glazed court.
        part(q(40, 112, -89, 58), 0, 16.0),
        part(q(40, 112, -80, -24), 16.0, 22.0),
        part(q(46, 112, -20, 50), 16.0, 18.4),
        part(q(-152, 40, -89, -46), 0, 13.0),
        part(q(-152, -54, -46, 0), 0, 13.0),
        part(q(-152, 40, 28, 78), 0, 14.0),
        part(q(-152, -54, 0, 28), 0, 14.0),
        part(q(-152, -88, 52, 82), 14.0, 16.5),
        part(q(-54, 40, -46, 28), 0, 10.0),
        part(q(-30, 14, -27, 0), 10.0, 12.2, 1.8, 'hipped'),
        part(q(-146, -72, 78, 100), 0, 5.0),
        # The former YMCA: the front with its tiled roof between two chimneys, the back, and the low glazed court.
        part(q(118, 206, 88, 188), 0, 19.6),
        part(q(196, 212, 90, 186), 19.0, 20.0),
        part(q(178, 210, 96, 180), 20.0, 23.0, 3.0, 'gabled'),
        part(q(186, 206, 88, 97), 19.6, 25.0),
        part(q(186, 206, 179, 188), 19.6, 25.0),
        part(q(204, 212, 98, 178), 5.4, 6.2),
        part(q(-69, 28, 100, 194), 0, 17.0),
        part(q(28, 118, 90, 134), 0, 17.0),
        part(q(28, 118, 134, 193), 0, 4.6),
        part(q(49, 104, 160, 212), 4.6, 8.0, 1.6, 'gabled'),
        # The Ballantine House: a hipped roof, a gable over the door, bays, and the lower rooms behind.
        part(q(72, 148, -212, -126), 0, 15.2, 2.9, 'hipped'),
        part(q(118, 151, -182, -156), 10.0, 14.8, 2.4, 'gabled'),
        part(q(148, 153, -180, -158), 0, 8.6),
        part(q(147, 152, -150, -132), 0, 8.0),
        part(q(38, 87, -150, -115), 0, 13.6, 2.6, 'hipped'),
        part(q(24, 72, -178, -149), 0, 11.0),
        part(q(110, 116, -210, -204), 13.0, 17.4),
        part(q(110, 116, -134, -128), 13.0, 17.4),
        # The north wing and its long tail along the garden.
        part(q(-172, -2, -217, -109), 0, 12.6),
        part(q(-140, -86, -187, -152), 12.6, 15.0),
        part(q(-172, -142, -205, -130), 12.6, 14.4),
        part(q(-412, -172, -207, -142), 0, 12.0),
        part(q(-412, -330, -204, -160), 12.0, 13.6),
        part(q(-62, 38, -109, -89), 0, 6.0),
        part(q(-14, 69, -217, -178), 0, 6.0),
        # The carriage house in the garden.
        part(q(-226, -142, 107, 164), 0, 7.6, 2.6, 'hipped'),
    ]
    main = s.ring([(a * m, o * m) for a, o in (
        (206, 188), (206, 88), (148, 88), (148, -89), (103, -89), (87, -115), (87, -126), (150, -126), (150, -212), (69, -212),
        (69, -217), (-412, -207), (-412, -142), (-172, -142), (-172, -109), (-62, -109), (-62, -89), (-152, -89), (-152, 100),
        (-69, 100), (-69, 194), (49, 194), (49, 212), (104, 212), (104, 194))])
    # The limestone front with its three tall windows, between the YMCA's chimneys and the Ballantine gable.
    mark = ['#.#........',
            '###.#####..',
            '###.#####..',
            '#.#.#.#.#..',
            '###.#.#.#.#',
            '#.#.#.#.###',
            '###.#.#.#.#',
            '#.#.#######',
            '#######.#.#',
            '#.#####.###']
    return {'o': [main, q(-226, -142, 107, 164)], 'p': p, 'v': 296.5, 'g': mark}
