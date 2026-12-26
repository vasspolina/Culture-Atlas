"""Musée de Grenoble, place Lavalette: the white building by the Isère opened in 1994 (Olivier and Antoine Félix-Faure and
Philippe Macary, of Groupe 6, with Lorenzo Piqueras; names and date from French Wikipedia), and the medieval Tour de
l'Isle, which holds the museum's drawings and is joined to it by a footbridge.

The plan is OpenStreetMap's outline; the roofs, rooflights and the central street were placed on the IGN's orthophotograph
and every main height was read from the IGN's LiDAR HD surface model (height above ground, 0.5 m grid): central street
20.5 m, galleries 15 to 18 m, the curved wing about 14 m, the tower 21.7 m. The overhang of the front roof, the cafe and
the footbridge were set by eye from photographs on Wikimedia Commons (Musée de Grenoble 01.jpg, Museum of Grenoble.jpg,
Grenoble - Musee.jpg). The separate ornamental wall of the sculpture garden is left out.
`along` runs up the river (bearing 55), `out` runs from the river to the entrance.
"""


def draw(h):
    s = h.site(55, 45.1950, 5.7324)
    b, part = s.box, h.part
    p = [
        # The curved wing on the river: its wall, and rows of rooflights.
        part(s.ring([(-51.0, -40.9), (-47.0, -47.4), (-40.7, -52.1), (-29.8, -58.7), (-19.8, -62.7), (-7.8, -65.8), (3.4, -66.9), (14.8, -67.8),
                     (25.1, -65.7), (28.9, -64.6), (32.4, -47.0), (28.9, -31.8), (0.8, -31.8), (0.8, -36.0), (-11.0, -36.0), (-11.0, -31.8), (-51.2, -31.8)]), 0, 13.4),
        part(b(-44.0, -20.0, -46.0, -41.5), 13.4, 14.6),
        part(b(-33.0, -20.0, -54.0, -47.5), 13.4, 14.6),
        part(b(-17.5, -4.0, -58.0, -42.0), 13.4, 14.6),
        part(b(-1.5, 11.0, -60.0, -42.0), 13.4, 14.8),
        part(b(13.5, 25.0, -59.0, -42.0), 13.4, 14.8),
        part(b(-49.0, 28.0, -40.0, -36.5), 13.4, 16.6),
        # Its low triangular end by the garden.
        part(s.ring([(28.9, -64.6), (39.4, -57.0), (49.3, -51.6), (57.3, -45.9), (51.5, -44.3), (53.6, -36.3), (32.2, -30.5), (29.6, -34.0), (32.4, -47.0)]), 0, 6.8),
        # The central street, a tall spine from the river wing to the entrance.
        part(b(-10.6, 1.4, -36.4, 60.5), 0, 19.6),
        part(b(-10.0, 0.8, -36.0, 60.0), 19.6, 21.0, 1.4, 'gabled'),
        # West of it, the old masters' galleries, each block carrying two glazed ridges.
        part(b(-51.2, -14.8, -31.8, 40.4), 0, 14.9),
        part(b(-14.8, -10.6, -31.8, 42.0), 0, 14.4),
        # East of it, the temporary exhibitions and stores, round the pool.
        part(b(1.4, 28.8, -33.0, -19.6), 0, 7.4),
        part(b(1.4, 23.8, -19.6, 41.0), 0, 16.6),
        part(b(23.8, 28.8, -18.2, 41.0), 0, 14.0),
        part(b(3.0, 13.6, -17.6, -7.4), 16.6, 17.4),
        part(b(3.0, 13.6, -3.4, 9.0), 16.6, 17.4),
        part(b(3.0, 13.6, 12.6, 23.6), 16.6, 17.4),
        part(b(3.0, 13.6, 27.0, 38.4), 16.6, 17.4),
        # The entrance front: white walls, a set-back band of glass, a wide flat roof.
        part(s.ring([(-33.3, 42.0), (-10.6, 42.0), (-10.6, 60.0), (-15.6, 62.0), (-15.6, 70.0), (-33.3, 72.4)]), 0, 13.6),
        part(b(-32.0, -12.0, 43.6, 69.0), 13.6, 16.4),
        part(s.ring([(-34.4, 41.0), (-10.6, 41.0), (-10.6, 60.0), (-15.0, 62.0), (-15.0, 71.4), (-34.4, 74.0)]), 16.4, 17.2),
        part(s.arc(-7.6, 66.0, 6.4, 7.6, -20, 200), 0, 9.0),
        part(s.ring([(1.4, 50.0), (13.0, 50.0), (13.0, 41.0), (24.0, 41.0), (36.0, 59.0), (1.4, 66.4)]), 0, 18.0),
        # The café terrace beside the door.
        part(s.ring([(-49.7, 40.7), (-33.3, 40.7), (-33.3, 60.4), (-41.3, 60.4), (-44.5, 51.1)]), 0, 6.4),
        # The long low tail to the north-east.
        part(s.ring([(24.0, 40.4), (87.3, 40.4), (87.3, 48.1), (36.0, 59.0)]), 0, 12.4),
        part(b(32.0, 35.0, 43.0, 52.0), 12.4, 14.8),
        part(b(38.0, 41.0, 43.0, 52.0), 12.4, 14.8),
        part(b(44.0, 47.0, 43.0, 51.0), 12.4, 14.8),
        # The Tour de l'Isle and its footbridge.
        part(s.ring([(-62.6, -50.4), (-50.5, -52.3), (-52.2, -61.3), (-63.9, -59.3)]), 0, 16.6),
        part(s.ring([(-63.4, -49.6), (-49.7, -51.7), (-51.6, -62.1), (-64.7, -60.1)]), 16.6, 21.7, 3.6, 'hipped'),
        part(s.ring([(-54.6, -51.6), (-48.0, -43.2), (-46.2, -44.8), (-52.4, -52.0)]), 8.0, 11.0),
    ]
    for o in (-29.2, -23.0, -14.0, -7.6, 1.0, 7.2, 16.2, 22.2, 31.4, 37.4):
        p.append(part(b(-50.4, -16.2, o - 1.8, o + 1.8), 14.9, 17.9))
    outline = s.ring([(-51.0, -40.9), (-56.4, -35.1), (-51.2, -33.0), (-51.2, 40.6), (-49.7, 42.1), (-44.5, 51.1), (-41.3, 60.4), (-33.3, 60.4),
                      (-33.3, 72.4), (5.5, 65.5), (87.3, 48.1), (87.3, 40.3), (28.8, 40.3), (28.8, -32.5), (53.6, -36.3), (51.5, -44.3),
                      (57.3, -45.9), (49.3, -51.6), (39.4, -56.5), (28.9, -64.6), (14.8, -67.8), (3.4, -66.9), (-7.8, -65.8), (-19.8, -62.7),
                      (-29.8, -58.7), (-40.7, -52.1), (-47.0, -47.4)])
    tower = s.ring([(-62.6, -50.4), (-50.5, -52.3), (-52.2, -61.3), (-63.9, -59.3)])
    # The front: the glazed ridges on the left, the wide flat roof over its band of glass on the right.
    mark = ['....#######',
            '.....#.#.#.',
            '#.#..#.#.#.',
            '#.#.######.',
            '#########..',
            '####..####.',
            '####..#..#.',
            '##########.']
    return {'o': [outline, tower], 'p': p, 'v': 0, 'g': mark}
