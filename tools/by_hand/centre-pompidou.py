"""Centre Pompidou, place Georges-Pompidou, Paris (Renzo Piano and Richard Rogers, engineers Ove Arup, 1977).

Drawn as it stood before the renovation works: the building closed in 2025 and is to reopen in 2030, and nothing of
the works or the new project is shown.

OpenStreetMap maps it as one outline tagged 42 m, with no parts, so it stood as a plain block. The outline is right
(166 m by 60 m, the published size) and is kept. Published: 166 m by 60 m, floors 166 m by 45 m, 42 m high on the
rue du Renard side and 45.5 m from the sunken piazza, storeys of 7 m, thirteen bays of 12.8 m, columns 48 m apart.
Heights here are above the rue du Renard; the piazza lies about 3 m lower and that drop is not drawn.

Measured: France's lidar survey (IGN LiDAR HD, surface model, about 0.4 m taken off for the street's own level) gives
the top of every landing and flight of the escalator, the depth and extent of the terraces, the roof plant, the
cooling towers and the lift motor rooms. IGN aerial photographs of 2021 and 2024 show the same things in plan.
The architects' west, east and south elevations (1:200, 1972-73), their roof plan (1973) and the as-built model, all
published by the Fondazione Renzo Piano, agree with it: the escalator starts at the north end, one bay in from the
corner, and climbs south in five flights, each one bay long and one storey high, with a level landing one bay long
between flights; it ends in a last landing at the top gallery, one bay short of the south corner. Photographs of the
piazza side (Fondazione Renzo Piano, 1991), of the south end from Notre-Dame and of the street side from the east
show the glazed gallery tubes inside the outer frame, the white tie rods, the blue ducts turning down over the street
and the red lift motor rooms.

Top floors: the terraces of the fifth floor (28 m) lie at both ends and in the middle of the piazza side, those of the
sixth (35 m) in two bays near the south end, beside the restaurant, and behind the middle terrace. The white roof
trusses cross over them.

Simplified or estimated: ducts are one block to a bay, the lift towers and their frames are solid blocks, the round
tubes are square in section, and the bracing, the fire stairs, the glass lifts on the piazza face and the parasols
and small plant on the terraces are left out. The length of the gallery tubes is from the 1972 elevation; the depth of
the trusses, the undersides of the roof plant and of the motor rooms are judged by eye.

`along` runs north-north-east down the long side from the place Igor-Stravinsky corner; `out` runs east-south-east,
from the piazza face (out = 0) to the rue du Renard (out = 61).
"""


def draw(h):
    s = h.site(20.2, 48.859915, 2.351657)
    p = []

    def box(a0, a1, o0, o1, z0, z1):
        p.append(h.part(s.box(a0, a1, o0, o1), z0, z1))

    line = [0.5 + 12.8 * i for i in range(14)]          # the frames, from the south end
    a0, a1 = line[0], line[13]
    # The glazed box of floors, between the two rows of columns: whole up to the fifth floor's deck.
    box(a0, a1, 7.6, 52.4, 0, 28.0)
    # Fifth and sixth floors: whole on the street half, cut back into terraces on the piazza half.
    box(a0, a1, 27.5, 52.4, 28.0, 42.0)
    box(line[1], 55.5, 7.6, 27.5, 28.0, 35.0)           # the two southern bays of its roof are the restaurant's terrace
    box(55.5, line[7], 21.0, 27.5, 28.0, 35.0)          # behind the middle terrace
    box(line[3], line[4], 7.6, 27.5, 35.0, 42.0)
    box(line[7], line[12], 7.6, 27.5, 28.0, 42.0)
    # The roof trusses, crossing the terraces; at the two ends also the trusses of the floor below.
    for i in (0, 1, 2, 5, 6, 13):
        a = min(max(line[i], a0 + 0.4), a1 - 0.4)
        box(a - 0.4, a + 0.4, 7.6, 27.5, 39.5, 42.0)
    for a in (a0 + 0.4, a1 - 0.4):
        box(a - 0.4, a + 0.4, 7.6, 27.5, 32.5, 35.0)
    # The piazza side: a column at each frame, and 6 m outside it the thin tie rods and the rails at each floor.
    for a in line:
        box(a - 0.45, a + 0.45, 6.1, 7.0, 0, 42.0)
        box(a - 0.2, a + 0.2, 0.3, 0.7, 0, 42.0)
    for z in (7, 14, 21, 28, 35, 42):
        box(a0, a1, 0.3, 0.7, z - 0.4, z)
    # The glazed galleries between the rods and the columns, on the second, fourth and sixth floors' decks.
    for i, j, z in ((1, 12, 14.0), (2, 10, 28.0), (1, 11, 35.0)):
        box(line[i], line[j], 1.0, 4.4, z - 0.4, z + 3.0)
    # The escalator, hung outside the rods: from the north end up to the south, landing and flight by turns.
    for k in range(6):
        north = line[12 - 2 * k]
        z = 7.0 * k
        box(north - 12.8, north, -4.9, -0.6, max(z - 0.4, 0), z + 3.0)
        if k < 5:
            for i in range(4):
                a = north - 12.8 - 3.2 * i
                box(a - 3.2, a, -4.9, -0.6, z + 1.75 * i, z + 1.75 * i + 4.4)
    # The motor room of the piazza lifts, standing on its frame above the roof.
    box(132.0, 138.0, 3.6, 7.2, 42.0, 45.8)
    box(130.0, 139.7, 2.4, 8.4, 45.8, 48.8)
    # On the roof: the air handling units, the paired exhaust funnels that point at the piazza, the cross ducts.
    for b0, b1 in ((2.5, 23.5), (29.0, 49.0), (53.5, 73.7), (80.2, 113.0), (120.5, 138.7), (144.4, 164.4)):
        box(b0, b1, 27.5, 52.4, 42.0, 46.4)
    for a in (13.5, 38.8, 64.5, 90.2, 128.5, 154.4):
        for b in (a - 2.0, a + 2.0):
            box(b - 1.5, b + 1.5, 24.2, 37.0, 46.4, 49.4)
    box(103.2, 106.4, 24.2, 37.0, 46.4, 49.4)
    for b0, b1 in ((11.0, 37.0), (43.0, 70.0), (86.0, 108.0), (125.0, 158.0)):
        box(b0, b1, 43.8, 47.0, 46.4, 48.3)
    # The four cooling towers.
    for a in (39.6, 52.1, 64.6, 77.1):
        for r, z0, z1 in ((4.7, 45.8, 50.6), (3.6, 50.6, 52.4), (2.5, 52.4, 53.9)):
            p.append(h.part(s.circle(a, 54.9, r, 20), z0, z1))
    # The street side: the ducts run out from the roof and turn down to the ground, a cluster to a bay,
    # with service decks between them and the floors.
    for a in line[:-1]:
        box(a + 1.2, a + 11.6, 52.4, 57.0, 43.6, 46.0)
        box(a + 1.2, a + 11.6, 57.0, 60.5, 0, 46.0)
    for z in (7, 14, 21, 28, 35, 42):
        box(a0, a1, 52.4, 57.0, z - 0.5, z)
    # The two goods and staff lift towers outside the frame, with their motor rooms; green water pipes beside one.
    box(28.0, 34.5, 60.5, 65.2, 0, 47.3)
    box(35.2, 58.0, 60.5, 65.2, 0, 41.5)
    box(58.0, 62.5, 60.5, 63.8, 0, 30.9)
    box(123.5, 153.0, 60.5, 64.4, 0, 41.5)
    for b0, b1, z in ((35.2, 37.4, 49.5), (41.4, 44.6, 49.5), (44.6, 51.0, 50.4),
                      (131.2, 137.0, 50.4), (137.0, 139.6, 49.5), (143.6, 147.0, 49.5)):
        box(b0, b1, 59.6, 66.2, 41.5, z)
    # The white air intakes on the pavement at the two corners.
    for a in (5.0, 8.1, 11.2, 158.4, 161.4, 164.4):
        p.append(h.part(s.circle(a, 64.6, 1.4, 12), 0, 10.0))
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
