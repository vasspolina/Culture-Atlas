"""SOMA Museum of Art, Seoul (2004), by Joh Sungyong (bravo.etoday.co.kr): flat wings around small courts, and a box over a pond.

The plan is measured on satellite pictures; OpenStreetMap maps only the box, which agrees to a metre. From three photographs: the box from
across the pond, the entrance (both mediahub.seoul.go.kr, 2021) and the back from the lawn (Bravo, 2021). Heights are estimates: the
wings 5.8 m from the entrance doors, the box 11.5 m from its perspective, and the lengths of the shadows keep the same proportion.
The ground falls about 4 m behind the building, where the tiled gallery block stands over a glazed lower floor; the drawing has level ground, so that
floor is not shown. The second building, which is underground, the pond and the garden walls are left out.
`along` runs 115 degrees, away from the entrance; `out` runs south-south-west, towards the pond.
"""


def draw(h):
    s = h.site(115, 37.51695, 127.1183)
    ramp = [[s.box(-3.5, -.3, 18, 50.5)], 0, 6.1, 1.6, 'skillion', 25, 0]
    p = [
        # The box, held clear of the water on a narrower base, and the glass ramp up to it.
        h.part(s.box(3.5, 15.8, 48.5, 57), 0, 1.4),
        h.part(s.box(1.5, 17.5, 46.2, 59), 1.4, 11.5),
        ramp,
        h.part(s.box(-.3, 1.5, 47, 50.5), 0, 6.1),
        # The wings, around an open court.
        h.part(s.box(-28.5, -17.8, 3.5, 32.5), 0, 5.8),
        h.part(s.box(-21.5, -.5, -3.5, 3.5), 0, 5.8),
        h.part(s.box(-17.8, -2, 10.5, 17.8), 0, 5.8),
        h.part(s.box(-7.5, -2, 3.5, 10.5), 0, 5.8),
        h.part(s.box(-.5, 12.5, -4, 0), 0, 5.8),
        h.part(s.box(-.5, 12.5, 0, 3.5), 0, 3.2),
        # The tiled gallery block with its two roof lights.
        h.part(s.box(-2, 16.8, 3.5, 17.8), 0, 6.4),
        h.part(s.box(-1.5, 13, 6.2, 9.2), 6.4, 7.3),
        h.part(s.box(-1.5, 13, 13, 16), 6.4, 7.3),
        # The long wing on the north side.
        h.part(s.box(-29, 7.5, -18, -10.8), 0, 5.8),
        # The entrance: a raised deck between two walls.
        h.part(s.box(-44, -28.5, 3, 9), 0, 1),
        h.part(s.box(-44, -28.5, 2.6, 3), 0, 2.4),
        h.part(s.box(-44, -28.5, 9, 9.4), 0, 2.2),
        # The stair house in the yard.
        h.part(s.box(-.3, 8.3, 21, 24.6), 0, 3),
    ]
    main = [(-44, 2.6), (-28.5, 2.6), (-28.5, 3.5), (-21.5, 3.5), (-21.5, -3.5), (-.5, -3.5), (-.5, -4), (12.5, -4), (12.5, 3.5), (16.8, 3.5), (16.8, 17.8), (-.3, 17.8),
            (-.3, 46.2), (17.5, 46.2), (17.5, 59), (1.5, 59), (1.5, 50.5), (-3.5, 50.5), (-3.5, 17.8), (-17.8, 17.8), (-17.8, 32.5), (-28.5, 32.5), (-28.5, 9.4), (-44, 9.4)]
    mark = ['....#######',
            '....#######',
            '....#######',
            '..#########',
            '###########',
            '#.#########',
            '###.#######',
            '.....#####.']
    return {'o': [s.ring(main), s.box(-29, 7.5, -18, -10.8)], 'p': p, 'v': 70, 'g': mark}
