"""The National Museum of Montenegro, Cetinje: Vladin dom, the Government House, which carries the museum's name over its
door and is its main seat (the museum also keeps other houses in the town, not drawn here).

Four two-storey ranges round a square court, under dark hipped roofs. The east front steps forward in the middle, where a
stone gable with a clock and an eagle stands on the eaves and a columned porch carries a balcony; the west side steps
forward too. Rows of dormers on the north and south roofs.

Measured: the outline and the court from OpenStreetMap; the ranges, dormers and roof lines from Esri's aerial picture.
Seen in photographs (Flickr): the east front straight on, its south-east and north-east corners, and the rear corner.
Estimated: every height, scaled from the straight-on photograph against the porch's mapped width of 11.4 m.

`along` runs up the east front from south to north; `out` runs east, towards the street. The origin is the pin.
"""


def draw(h):
    s = h.site(350, 42.3893055, 18.9231634)
    part = h.part
    E, R = 11.6, 14.8    # eaves and ridges
    p = [
        # The north and south ranges run the full depth; the east and west ones close the court between them.
        part(s.box(18.2, 32.8, -49.7, 0.7), 0, R, R - E, 'hipped'),
        part(s.box(-33.7, -17.6, -49.6, 1.1), 0, R, R - E, 'hipped'),
        part(s.box(-30, 30, -10.0, 0.7), 0, R, R - E, 'hipped'),
        part(s.box(-30, 30, -49.6, -40.4), 0, R, R - E, 'hipped'),
        # The middle of the east front and of the west side, a step forward.
        part(s.box(-17.6, 15.9, -9.0, 5.0), 0, R + 0.3, R + 0.3 - E, 'hipped'),
        part(s.box(-21.3, 20.8, -54.5, -41), 0, R + 0.3, R + 0.3 - E, 'hipped'),
        # Behind the gable the roof rises to meet it.
        part(s.box(-5.0, 2.4, -2.5, 4.2), 12.0, 15.6),
        # The gable over the eaves, stepped where the stone scrolls curve, with the eagle on top.
        part(s.box(-6.6, 4.0, 4.2, 5.2), E, 12.5),
        part(s.box(-5.3, 2.7, 4.2, 5.2), 12.5, 13.3),
        part(s.box(-4.2, 1.6, 4.2, 5.2), 13.3, 14.2),
        part(s.box(-3.5, 0.9, 4.2, 5.2), 14.2, 16.4, 0.8, 'gabled'),
        part(s.box(-1.8, -0.8, 4.4, 5.0), 16.2, 17.4),
        # The two statues at the gable's ends.
        part(s.box(-6.5, -5.9, 4.4, 5.0), 12.5, 14.3),
        part(s.box(3.3, 3.9, 4.4, 5.0), 12.5, 14.3),
        # The porch: corner piers, the pillars between them, the balcony and its rail.
        part(s.box(-7.0, -4.9, 5.0, 9.8), 0, 5.4),
        part(s.box(2.3, 4.4, 5.0, 9.8), 0, 5.4),
        part(s.box(-3.5, -2.8, 8.8, 9.6), 0, 5.4),
        part(s.box(0.2, 0.9, 8.8, 9.6), 0, 5.4),
        part(s.box(-7.0, 4.4, 5.0, 9.8), 5.4, 6.4),
        part(s.box(-7.0, 4.4, 9.4, 9.8), 6.4, 7.4),
        part(s.box(-7.0, -6.6, 5.0, 9.8), 6.4, 7.4),
        part(s.box(4.0, 4.4, 5.0, 9.8), 6.4, 7.4),
    ]
    # The dormers: outer slope of the north range (two, then six), inner slope of the south range.
    for o in (-39.5, -37, -25.5, -22.3, -19.2, -16.1, -13, -10):
        p.append(part(s.box(28.2, 30.4, o - 0.65, o + 0.65), 12.2, 14.6, 0.5, 'gabled'))
    for o in (-39.2, -35.8, -32.4, -29, -25.6, -22.2, -17.4, -13):
        p.append(part(s.box(-21.8, -19.6, o - 0.65, o + 0.65), 12.2, 14.6, 0.5, 'gabled'))
    outer = s.ring([(32.8, -49.8), (20.8, -49.8), (20.8, -54.4), (-21.3, -54.5), (-21.3, -49.6), (-33.7, -49.6), (-33.7, 1.1),
                    (-17.6, 1.1), (-17.6, 5.0), (-7.0, 5.0), (-7.0, 9.8), (4.4, 9.8), (4.4, 5.0), (15.9, 5.0), (15.9, 0.5), (32.8, 0.5)])
    # Its mark: the clock gable over the balcony and porch.
    mark = ['.....#.....',
            '....###....',
            '....#.#....',
            '...#####...',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#######.#',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###.#.#.###']
    # From the street, looking west and a little north.
    return {'o': [outer], 'p': p, 'v': 278, 'g': mark}
