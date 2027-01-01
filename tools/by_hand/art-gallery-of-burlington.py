"""Art Gallery of Burlington, 1333 Lakeshore Road, Burlington, Ontario (opened 1978 as the Burlington Cultural Centre,
enlarged since): a spread of low flat-roofed studios and galleries round a garden court, with a higher hall at the
back, a glazed ridge over the middle, and at the corner of Nelson Avenue the entrance: a two-storey glass cube turned
45 degrees to the street, with a stone fin that narrows to its top beside the door.

The plan is OpenStreetMap's outline (way 150705322, tagged with the gallery's name), checked on the Esri aerial
picture, from which the court, the hall at the back (its roof reaches 4 m further north than the mapped line), the
glazed ridge and the cube are placed. No heights are published. From photographs of the entrance with the gallery's
sign (Wikipedia, Doors Open Ontario, the gallery's own pages), by the doors: the low parts about 4.2 m, the glass
cube 6.5 m, the fin 7.5 m at its top. The hall at the back (6 m) and the glazed ridge (1.8 m above the roof) are
estimated from their shadows beside the cube's on the aerial picture; no photograph found shows them.
`along` runs north-east with Lakeshore Road (bearing 43.6), `out` runs south-east, to the road and the lake.
"""

RING = [(-70.4, -33.1), (-38.3, -33.1), (-38.5, -36.2), (-19.3, -55.7), (-17.5, -56.0), (-18.0, -80.2), (-13.3, -80.5), (-8.0, -79.7),
        (-8.0, -78.5), (16.0, -78.5), (16.0, -79.1), (20.9, -79.9), (21.0, -43.7), (14.5, -43.6), (14.4, -34.8), (20.9, -35.0)]
FRONT = [(20.8, -10.5), (19.6, -7.9), (16.9, -4.3), (13.4, -0.7), (9.0, -5.4), (7.2, -3.6), (8.3, -2.5), (3.2, 2.6), (-1.4, -1.6),
         (-6.0, -3.9), (-8.0, -4.2), (-9.8, -3.2), (-11.7, -2.7), (-13.2, -2.4), (-15.5, -3.5), (-22.4, -9.8), (-17.4, -15.2), (-16.8, -14.0),
         (-15.6, -15.0), (-15.9, -19.3), (-18.1, -21.3), (-19.2, -20.2), (-20.8, -21.5), (-22.1, -20.3), (-23.4, -21.3), (-24.6, -20.3),
         (-26.1, -21.8), (-27.1, -20.7), (-28.5, -21.9), (-36.0, -13.9), (-35.9, -15.8), (-40.5, -15.4), (-42.2, -13.6), (-43.8, -15.0),
         (-45.1, -13.3), (-46.5, -14.4), (-47.8, -13.4), (-49.0, -14.6), (-50.1, -13.6), (-47.7, -10.7), (-47.3, -3.7), (-48.9, -3.6),
         (-50.5, -2.9), (-51.4, -1.9), (-52.3, -0.6), (-52.5, 0.6), (-53.3, 1.3), (-54.9, 2.3), (-57.3, 2.4), (-62.3, 1.9), (-62.8, 3.4),
         (-63.6, 4.8), (-64.7, 5.6), (-66.4, 6.0), (-67.7, 5.6), (-68.8, 4.9), (-69.7, 3.5), (-70.0, 1.8), (-69.1, 0.4), (-67.9, -0.6),
         (-68.2, -11.5), (-66.0, -11.6), (-63.5, -13.9), (-63.3, -18.3), (-70.2, -17.8)]


def draw(h):
    s = h.site(43.6)
    part, box = h.part, s.box
    low = 4.2
    p = [
        # The low studios and galleries south of the court, with the whole street front.
        part(s.ring([(-70.4, -33.1), (-38.3, -33.1), (-38.5, -36.2), (-34.8, -40.0), (14.45, -40.0), (14.4, -34.8), (20.9, -35.0)] + FRONT), 0, low),
        # West and east of the court, and the strips beside the hall.
        part(s.ring([(-34.8, -40.0), (-19.3, -55.7), (-17.5, -56.0), (-17.6, -58.0), (-14.0, -58.0), (-14.0, -40.0)]), 0, low),
        part(s.ring([(1.0, -59.0), (21.0, -59.0), (21.0, -43.7), (14.5, -43.6), (14.5, -40.0), (1.0, -40.0)]), 0, low),
        part(s.ring([(-17.6, -58.0), (-18.0, -80.2), (-13.3, -80.5), (-9.0, -79.8), (-9.0, -58.0)]), 0, low),
        part(s.ring([(16.0, -59.0), (16.0, -79.1), (20.9, -79.9), (21.0, -59.0)]), 0, low),
        # The hall at the back, a raised roof east of the court, and the glazed ridge.
        part(box(-9.0, 16.0, -78.5, -59.0), 0, 6.0),
        part(box(5.0, 14.0, -47.0, -37.0), 0, 5.2),
        part(box(-32.0, -17.0, -35.0, -27.0), low, 6.0, 1.8, 'gabled'),
        # The glass cube of the entrance, and the stone fin beside the door.
        part(s.ring([(11.65, -15.2), (17.25, -9.6), (11.65, -4.0), (6.05, -9.6)]), 0, 6.5),
        part(box(17.3, 18.1, -10.2, -9.3), 0, 7.5),
        s.slope(((17.3, -12.5), (18.1, -12.5)), ((17.3, -10.2), (18.1, -10.2)), 0, 7.5),
        s.slope(((17.3, -7.0), (18.1, -7.0)), ((17.3, -9.3), (18.1, -9.3)), 0, 7.5),
    ]
    outline = s.ring(RING + FRONT)
    # Low flat roofs, the glass cube at the corner and the fin beside it.
    mark = ['...........',
            '...........',
            '...........',
            '...........',
            '.........#.',
            '.....#####.',
            '.....#.#.##',
            '.....#####.',
            '######.#.##',
            '#.#.######.',
            '###########']
    return {'o': [outline], 'p': p, 'v': 314, 'g': mark}
