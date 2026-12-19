"""Malmö Konstmuseum in Malmöhus, Slottsholmen, Malmö: the castle (main house of the 1530s, gate tower, the two round
cannon towers of 1537-40) and the museum buildings of 1937 in the old courtyard (C. A. Stoltz, competition of 1931).

The record's pin (55.6027, 12.99227) came from a name lookup that found the former Casino Cosmopol in Kungsparken,
renamed "Malmö Konstmuseum" in OpenStreetMap in 2026: the restaurant pavilion where the museum runs its temporary
programme and plans to move by about 2030. The record's address, Malmöhusvägen 6, and its collection are at the
castle, about 400 m to the west-northwest, and that is what is drawn here, where it stands.

Sources: OpenStreetMap's multipolygon "Malmöhus slott" (relation 282978, one height of 8 m), its two inner courts,
the east tower and the curtain wall to it (ways 41181258, 953051819); on Wikimedia Commons, the aerial views from the
north ("Malmöhus slott från luften.jpg") and from the south ("Malmöhus 2–flygbild 06 september 2014.jpg") and
"Malmöhus slott 2022.jpg" from the northeast. Wikipedia gives dates but no dimensions. Plan sizes come from the
mapped outline: museum wing 92 by 20 m, main house 55 by 11 m, towers about 21 and 23 m across. Every height is an
estimate from the photographs, scaled by the towers' mapped width: tower walls 9 m, museum wing 13.5 m to the eaves,
main house 14.5 m to the eaves and 19.5 m to the ridge, gate tower 20 m to its stepped gable.

`along` runs east-northeast (bearing 69) along the castle's front, from the west end of the museum wing (0) to its
east end (92); `out` runs south-southeast, from the north front of the main house (0) to the museum wing's back (66).
The towers stand north of the front, at out -14 and -18.
"""


def draw(h):
    s = h.site(69, 55.604937, 12.986611)
    part = h.part
    box = s.box
    p = []
    # The museum wing of 1937 along the south side, top-lit under a copper roof, with a taller block at its east end.
    p.append(part(box(0, 79, 46, 66), 0, 13.5))
    p.append(part(box(3, 76, 51, 61), 13.5, 15.5, 2.0, 'gabled'))
    p.append(part(box(79, 92, 46, 66), 0, 15.5))
    # Its east wing, running north to the main house, under a hipped copper roof.
    p.append(part(box(81, 93.5, 11, 46), 0, 17.0, 3.0, 'hipped'))
    # The block south of the west court, with a taller square block in it.
    p.append(part(box(0, 26, 22.5, 46), 0, 11.0))
    p.append(part(box(6, 17, 26, 40), 0, 14.0))
    # The main house of the 1530s on the north front: a saddle roof, and a row of stepped dormer gables on each side.
    p.append(part(box(26, 81, 0, 11), 0, 19.5, 5.0, 'gabled'))
    for a in (31, 38, 45, 52, 59, 66, 73):
        p.append(part(box(a - 1.5, a + 1.5, -0.4, 3.5), 12.5, 18.5, 2.5, 'gabled'))
        p.append(part(box(a - 1.5, a + 1.5, 7.5, 11.4), 12.5, 18.5, 2.5, 'gabled'))
    # The gate tower west of it, its stepped gable to the bridge, and the low piece between them.
    p.append(part(box(8, 19, -3.5, 11), 0, 20.0, 5.0, 'gabled'))
    p.append(part(box(19, 26, 0, 6), 0, 9.0))
    # The low west ranges round the west court, and the entrance building that projects west.
    p.append(part(box(-11, 8, 0, 6), 0, 9.0, 2.0, 'hipped'))
    p.append(part(box(-9, 1, 6, 24), 0, 9.0, 2.0, 'hipped'))
    p.append(part(box(-19, 1, 24, 32), 0, 7.0))
    # The wall from the west range to the west tower.
    p.append(part(s.ring([(-11.2, 0.4), (-22.5, -11.8), (-24.3, -7.9), (-20.1, -3.7), (-12.5, 3.8)]), 0, 7.0))
    # The curtain wall from the main house to the east tower (as mapped).
    wall = [[12.9884114, 55.6054419], [12.988161, 55.6052627], [12.9878325, 55.6051969], [12.9878164, 55.6051919],
            [12.9878291, 55.6051585], [12.9878578, 55.6051643], [12.9881879, 55.6052339], [12.9884591, 55.6054258],
            [12.9884114, 55.6054419]]
    p.append(part(wall, 0, 8.0))
    # The two round cannon towers: a plastered drum, a low conical roof, and a smaller drum on it with its own cap.
    for a, o, r in ((-32.7, -14.2, 10.4), (136.1, -17.8, 11.6)):
        p.append(part(s.circle(a, o, r), 0, 10.2, 1.2, 'cone'))
        p.append(part(s.circle(a, o, r * 0.68), 9.6, 11.2, 0.5, 'cone'))
    # The ground: the mapped castle outline, its two courts, the east tower and the curtain wall.
    outer = [[12.9869855, 55.6043909], [12.9870677, 55.6044084], [12.9870876, 55.6043786], [12.9875479, 55.604489],
             [12.9875349, 55.6045092], [12.9881641, 55.6046463], [12.9881739, 55.6046343], [12.9883508, 55.6046752],
             [12.9880753, 55.6051475], [12.9878662, 55.6051272], [12.9878413, 55.6051249], [12.9878291, 55.6051585],
             [12.9878164, 55.6051919], [12.9868514, 55.604982], [12.9868279, 55.6050172], [12.9867793, 55.605008],
             [12.9867228, 55.6049961], [12.9867436, 55.6049631], [12.9865997, 55.6049316], [12.9864616, 55.6049009],
             [12.9864472, 55.6048977], [12.9862108, 55.6049631], [12.9861995, 55.604987], [12.9861818, 55.605005],
             [12.9861406, 55.6050282], [12.9860871, 55.6050422], [12.9860212, 55.6050442], [12.9859552, 55.6050304],
             [12.9859127, 55.6050085], [12.9858927, 55.6049898], [12.9858782, 55.604958], [12.9858879, 55.6049183],
             [12.9859182, 55.6048891], [12.9859656, 55.6048675], [12.986038, 55.6048563], [12.9861057, 55.6048627],
             [12.9861497, 55.604877], [12.9861855, 55.6048994], [12.9862057, 55.6049245], [12.9862921, 55.6049033],
             [12.9864475, 55.6048652], [12.9864746, 55.604871], [12.9864969, 55.6048758], [12.9866102, 55.6047074],
             [12.9864675, 55.6046768], [12.986514, 55.6046076], [12.986799, 55.6046686], [12.9869855, 55.6043909]]
    court_e = [[12.9870556, 55.6049216], [12.9871183, 55.6048337], [12.9872593, 55.6046363], [12.9880688, 55.6048044],
               [12.9878889, 55.6051081], [12.9878689, 55.6051069], [12.9878502, 55.6051056], [12.9878526, 55.6050961],
               [12.9875166, 55.6050234], [12.9875366, 55.6049913], [12.987455, 55.6049732], [12.987432, 55.605007],
               [12.9870556, 55.6049216]]
    court_w = [[12.9866592, 55.6048872], [12.9867849, 55.6049135], [12.986774, 55.6049302], [12.9868628, 55.6049497],
               [12.9868737, 55.604935], [12.987029, 55.6049674], [12.9870556, 55.6049216], [12.9871183, 55.6048337],
               [12.9869386, 55.6047934], [12.986754, 55.6047517], [12.9866592, 55.6048872]]
    east_tower = s.circle(136.1, -17.8, 11.6)
    # Its mark: the north front, the gate tower's gable and the dormers over the main house, a round tower at each end.
    mark = ['.......#...',
            '..#.#.###..',
            '..#######..',
            '.#########.',
            '###########',
            '###########',
            '###########']
    # Seen from Malmöhusvägen and the bridge on the north: the camera looks south-southeast at the front.
    return {'o': [outer, court_e, court_w, east_tower, wall], 'p': p, 'v': 159, 'g': mark}
