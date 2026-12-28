"""Meguro Museum of Art (1987): stepped blocks of pale panels beside a park, the entrance cut away under a corner of the largest.

The plan is OpenStreetMap's outline, with the roofs and set-backs from the aerial picture of Japan's mapping agency and dated Esri
pictures. The city's 3D model (Project PLATEAU) gives 14.7 m for the main roof, 17.1 m for the highest point and 6.8 m for the low
strip on the road. Photographs show the park front with the entrance, the wing beyond it, and the road corner behind. The heights
between are estimated from those: overhang 4.2 m, lower tier 12 m, wing 12.6 m, back tier 10.8 m, terrace 8.5 m.
The pergola and the community centre next door, whose basement holds the museum's hired gallery, are left out.
`along` runs north-east (49.8 degrees) to the park, `out` south-east with the park front.
"""

def draw(h):
    s = h.site(49.8, 35.634960, 139.707754)
    curve = [(9.8, -15.2), (11.8, -10), (12.5, -5), (12.2, 0.4), (11.3, 4.1), (9.8, 8.2)]
    p = [
        # The gallery block; its ground floor is cut back under the south-east corner for the entrance.
        h.part(s.box(-19, -0.5, 8, 28.5), 0, 4.2),
        h.part(s.box(-0.5, 4, 8, 17.5), 0, 4.2),
        h.part(s.box(-19, 4.5, 8, 28.5), 4.2, 12),
        h.part(s.box(-19, 3.5, 8, 26.5), 12, 14.8),
        h.part(s.box(4.5, 5.4, 17, 28.5), 4.2, 5.6),             # the deep fascia over the entrance
        h.part(s.circle(3.4, 26.3, 0.6, 16), 0, 4.2),            # its column
        # The back block: a tier, and a higher ring round the sunk flat with the plant.
        h.part(s.box(-19, 3, -11.8, 8), 0, 10.8),
        h.part(s.box(-15.3, 3, -8.3, -5), 10.8, 14.4),
        h.part(s.box(-15.3, -13, -5, 8), 10.8, 14.4),
        h.part(s.box(-2, 3, -5, 8), 10.8, 14.4),
        h.part(s.box(-13, -2, 6.5, 8), 10.8, 14.4),
        h.part(s.box(-23, -19, -11.5, 7.5), 0, 6.8),             # the low strip on the road
        h.part(s.box(-19, -10.8, -13.4, -11.8), 0, 6.8),
        # The wing with the curved front, and the roof terrace behind its high wall.
        h.part(s.ring([(-3, -15.2)] + curve + [(6.5, 8.2), (6.5, -11.6), (-3, -11.6)]), 0, 12.6),
        h.part(s.box(3, 6.5, -11.6, 8), 0, 8.5),
        # The two glass bays high on the block.
        h.part(s.box(3.5, 5, 5, 8), 12, 16.4),
        h.part(s.box(-16.8, -15.3, 4.5, 7.5), 10.8, 15.4),
    ]
    o = [(-23, -11.5), (-19, -13.4), (-10.8, -13.4), (-10.8, -11.8), (-3, -11.8), (-3, -15.2)] + curve + [(4.5, 8.2), (4.5, 17), (5.4, 17), (5.4, 28.5), (-19, 28.5), (-19, 7.5), (-23, 7.5)]
    mark = ['.######....',
            '.#######.##',
            '###########',
            '###########',
            '###########',
            '########.##',
            '.#...###.##',
            '.#...###.##']
    return {'o': [s.ring(o)], 'p': p, 'v': 255, 'g': mark}
