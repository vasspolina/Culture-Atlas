"""National Museum of Oman, Al Saidiya Street, Old Muscat (Arts Architecture International, David Wright; exhibition
design Jasper Jacob Associates; opened 30 July 2016).

From the architect's photograph of the north front (RIBA Find an Architect, project 29066), its photograph of the
east garden court, and Esri World Imagery of the roofs; the architect's text gives the layout: an axially symmetrical
block facing a ceremonial square on the axis of Al Alam Palace to the north, the entrance a tall iwan between arcaded
ranges, a triple-height central court under a pyramid skylight, a domed double-height octagon to its east, a café wing
over the garden court. Published: 13,700 m2 in all, 4,000 m2 of permanent galleries. Estimated from the photograph
(scaled by the doors) and the imagery: the iwan block about 22 m wide, 25 m deep and 22 m high, the corner towers 13 m
wide and 17.5 m, the arcades 9 m with a set-back storey to 12.8 m, the ranges behind 12 m; the round drum on the west
side and the café wing are read from above only. OpenStreetMap's outline sits some 7 m north-west of the building and
is drawn coarsely, so the outline here is the imagery's. `along` runs with the north front from west to east (bearing
104), `out` runs from the front into the building (south-southwest); the middle of the iwan's front is at 0, 0.
"""


def draw(h):
    s = h.site(104, 23.611866, 58.593704)
    part = h.part
    p = []
    # The north front: corner towers, arcaded ranges with a set-back storey above, and the tall iwan block between.
    for a0, a1 in ((-40, -27), (27, 40)):
        p.append(part(s.box(a0, a1, 1.5, 16), 0, 17.5))
    for a0, a1 in ((-27, -11), (11, 27)):
        p.append(part(s.box(a0, a1, 3, 12), 0, 9.0))
        p.append(part(s.box(a0, a1, 7, 22), 0, 12.8))
    p.append(part(s.box(-11, 11, 0, 25), 0, 22.0))
    # The ranges round the central court, and the court itself, raised, under its pyramid skylight.
    p.append(part(s.box(-36, -11, 16, 52), 0, 12.0))
    p.append(part(s.box(11, 36, 16, 33), 0, 12.0))
    p.append(part(s.box(-13, 13, 25, 50), 0, 15.0))
    p.append(part(s.box(-4.5, 4.5, 33, 42), 15.0, 18.0, 3.0, 'pyramidal'))
    # The round drum on the west side and the domed octagon on the east.
    p.append(part(s.circle(-26.5, 37, 8.0), 0, 13.0))
    p.append(part(s.ring([(12, 33), (36, 33), (36, 48), (12, 48)]), 0, 11.0))
    p.append(part(s.circle(25.5, 39.5, 7.2, 8), 0, 15.0))
    p.append(part(s.circle(25.5, 39.5, 6.6, 8), 15.0, 19.0, 4.0, 'dome'))
    # The back: galleries and stores to the south, stepping down the slope.
    p.append(part(s.ring([(-36, 52), (-13, 50), (13, 50), (30, 48), (30, 62), (14, 75), (-18, 82), (-20, 66), (-34, 66)]), 0, 10.0))
    # The café wing that runs east over the garden court to the road.
    p.append(part(s.ring([(30, 48), (66, 39), (102, 53), (98, 61), (66, 50), (40, 62), (30, 62)]), 0, 5.0))
    o = s.ring([(-40, 1.5), (-27, 1.5), (-27, 3), (-11, 3), (-11, 0), (11, 0), (11, 3), (27, 3), (27, 1.5), (40, 1.5),
                (40, 16), (36, 16), (36, 33), (36, 48), (66, 39), (102, 53), (98, 61), (66, 50), (40, 62), (30, 62),
                (14, 75), (-18, 82), (-20, 66), (-34, 66), (-34, 45), (-34.5, 29), (-36, 16), (-40, 16)])
    # Its mark: the north front, the iwan's pointed arch in the tall middle block between the towers and arcades.
    mark = ['...#####...',
            '...##.##...',
            '##.#...#.##',
            '##.#...#.##',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the ceremonial square to the north: the camera looks south-southwest at the iwan.
    return {'o': [o], 'p': p, 'v': 194, 'g': mark}
