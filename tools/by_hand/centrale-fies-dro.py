"""Centrale Fies, the Fies hydroelectric power station at Localita Fies 1, Dro, on the left bank of the Sarca (built in
the early twentieth century, under Habsburg rule; Il Post gives about 1911; architect not named in the sources found;
still partly generating; converted from 1999 into a centre for performance, the works designed by Sergio Dellanna,
project 2011).

The station is a castle in neo-medieval dress on its long west front, along the gravel drive: at the north end a
square tower with a corbelled, crenellated crown, a two-storey annex with a tiled hipped roof at its foot, then the
crenellated block with four tall round-arched windows over a stone plinth; then a lower classical entrance pavilion,
a long two-storey wing with round-arched windows over tall doors, and at the south end a pavilion with two great
arches and a pediment with an oculus, where the penstock comes down the slope from the east. Behind the crenellated
block stands a tall hall with roof lights; behind the long wing a gravel court, closed on the south by a three-storey
block with a stair tower and a concrete canopy, and on the east by a long low hall with a tiled gabled roof.

Sources: photographs of the Trentino Film Commission location page (the west front from the north-west, square on,
along the drive both ways, the south pavilion square on, the court from the east and from the north, the penstock),
Divisare's page on the conversion (the front from across the Sarca, interiors), and Esri World Imagery (the roofs:
the west block, the hall behind it, the court and canopy, the brown roofs of the long wing and south pavilion, the
orange roof of the east hall, the shadow of the tower on the north). OpenStreetMap ("Centrale di Fies") maps the
north, east and south edges and the court well but leaves out the west ten metres of the front (the crenellated
block, the long wing), which the aerial shows; positions here follow the aerial, checked against the mapped edges.
No dimensions are published. Estimated from the photographs: the crenellated block 16.5 m to the merlons, the tower
23 m, the annex 9.5 m, the entrance pavilion 12 m, the long wing 11.5 m, the south pavilion 11 m to the cornice and
14.5 m to the pediment, the court block 13.5 m and its stair tower 18.5 m, the east hall 9 m. The height of the hall
behind the crenellated block (15.5 m) is read from its shadow, the same length as the block's.

`along` runs south-south-east (bearing 170) down the west front from the north end; `out` runs west-south-west,
towards the drive and the Sarca, so the front is at out = 14.5 to 15 and the east side at out = -25 to -37. The origin
is at the north-east corner of the tower. The pin stands about 140 m to the west, on the road by the bridge.
"""


def draw(h):
    s = h.site(170, 45.98672, 10.92873)
    part = h.part
    box = s.box
    outline = s.ring([
        (-5.5, 11), (3.5, 11), (3.5, 14.5), (35, 14.5), (35, 15), (42, 15), (42, 14.5), (79, 14.5), (79, 15),
        (93.5, 15), (93.5, -26), (81.5, -26), (81.5, -37), (64, -37), (64, -34), (53, -34), (53, -25), (66, -25),
        (66, -4), (44, -4), (44, -25), (-2, -25), (-2, -4), (-5, -4), (-5, 4.5), (-5.5, 4.5)])
    p = [
        # The tower at the north end, with its corbelled crenellated crown, and the annex at its foot.
        part(box(-5, 3.5, -4, 4.5), 0, 20),
        part(box(-5.4, 3.9, -4.4, 4.9), 19, 23),
        part(box(-5.5, 3.5, 4.5, 11), 0, 9.5, 2, 'hipped'),
        # The crenellated block, its crown of corbels and merlons a little proud of the wall.
        part(box(3.5, 35, -4, 14.5), 0, 14.5),
        part(box(3.1, 35, -4, 14.9), 14, 16.5),
        # The tall hall behind it, with roof lights.
        part(box(-2, 44, -25, -4), 0, 15.5, 2.5, 'gabled'),
        # The entrance pavilion and the long two-storey wing.
        part(box(35, 42, -4, 15), 0, 12),
        part(box(42, 79, -4, 14.5), 0, 11.5, 2, 'hipped'),
        # The court: the three-storey block on its south side, its stair tower, the concrete canopy.
        part(box(66, 79, -21, -4), 0, 13.5, 1.5, 'hipped'),
        part(box(66, 71, -9, -4), 0, 18.5),
        part(box(56, 66, -24, -12), 3.6, 4.2),
        # The south pavilion, its pediment to the west.
        part(box(79, 93.5, -26, 15), 0, 14.5, 3.5, 'gabled'),
        # The long low hall on the east side of the court, and its shorter north end.
        part(box(64, 81.5, -37, -26), 0, 9, 3, 'gabled'),
        part(box(53, 64, -34, -25), 0, 7, 2.5, 'gabled'),
    ]
    g = [
        '#.#........',
        '###........',
        '###.#.#.#..',
        '#########..',
        '#########.#',
        '###########',
        '#.#.#.#.###',
        '###########',
    ]
    return {'o': [outline], 'p': p, 'v': 80, 'g': g}
