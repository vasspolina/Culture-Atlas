"""Centre Pompidou, place Georges-Pompidou, Paris (Renzo Piano and Richard Rogers, engineers Ove Arup, 1977).

OpenStreetMap maps it as one outline tagged 42 m, with no parts, so it stood as a plain block. The outline is right
(166 m by 60 m, the published size) and is kept. Published, from the building's Wikipedia articles: 166 m long, 60 m
wide over the frame, about 45 m wide for the floors, 42 m high on the rue Beaubourg side, storeys of 7 m. From the
engineers' account of the frame: thirteen bays of 12.8 m, columns 48 m apart, a 6 m zone outside them on each long
side. Estimated here: the size of the escalator tube and where its flights and landings fall, the sizes and places
of the ducts on the street side, and the plant on the roof. No photograph could be fetched while this was drawn, so
the escalator's course (from the foot near the north end, where the mapped outline steps out, up to the south end)
is from memory of the view across the piazza. `along` runs north-north-east down the long side from the place
Igor-Stravinsky corner; `out` runs east-south-east, from the piazza face (out = 0) to the rue du Renard (out = 61).
"""


def draw(h):
    s = h.site(20.2, 48.859915, 2.351657)
    part = h.part
    a0, bay = 0.5, 12.8                      # the first frame, and the bays between frames
    a1 = a0 + 13 * bay
    lines = [a0 + bay * i for i in range(14)]
    p = []
    # The glazed box of floors, between the two rows of columns.
    p.append(part(s.box(a0, a1, 7.6, 52.4), 0, 42.0))
    # The piazza side: a column at each frame, and the open galleries that run the length of each floor.
    for a in lines:
        p.append(part(s.box(a - 0.5, a + 0.5, 6.0, 7.6), 0, 42.0))
    for z in (7, 14, 21, 28):
        p.append(part(s.box(a0, a1, 2.0, 7.6), z - 0.5, z))
    # The top gallery: a glazed tube along the whole face under the roof, where the escalator arrives.
    p.append(part(s.box(a0, a1, 0.5, 7.6), 34.5, 38.0))
    # The escalator: a tube hung outside the galleries, climbing south from its foot near the north end,
    # one flight to a storey with a level landing between flights. Each flight is three stepped lengths.
    a, z = 143.0, 4.0
    for floor in range(5):
        if floor == 4:
            z -= 0.5
        for i in range(3):
            p.append(part(s.box(a - 5.4, a, -1.5, 2.0), z + 7.0 * i / 3, z + 7.0 * i / 3 + 4.4))
            a -= 5.4
        z += 7.0
        if floor < 4:
            p.append(part(s.box(a - 6.6, a, -1.5, 2.0), z - 0.4, z + 3.0))
            a -= 6.6
    # The street side: the service ducts standing in the outer zone, one cluster to a bay, rising past the roof,
    # and the walkways that tie them back at three levels.
    for i, a in enumerate(lines[:-1]):
        tall = 46.5 if i % 3 == 1 else 43.5
        p.append(part(s.box(a + 2.5, a + 10.3, 54.0, 60.5), 0, tall))
    for z in (14, 28, 42):
        p.append(part(s.box(a0, a1, 52.4, 59.0), z - 0.6, z))
    # On the roof: the cooling towers and plant rooms along the street side.
    p.append(part(s.box(20, 52, 36, 50), 42.0, 46.5))
    p.append(part(s.box(70, 96, 36, 50), 42.0, 45.5))
    p.append(part(s.box(114, 146, 36, 50), 42.0, 46.5))
    # Its mark: the piazza face, floor lines and the escalator climbing across them from lower left to upper right.
    mark = ['###########',
            '#.......###',
            '########..#',
            '#....###..#',
            '######....#',
            '#..###....#',
            '####......#',
            '###.......#',
            '###########']
    # Seen from the piazza: the camera looks east-south-east at the escalator face.
    return {'o': h.mapped['o'], 'p': p, 'v': 110, 'g': mark}
