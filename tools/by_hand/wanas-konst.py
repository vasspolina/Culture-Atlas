"""The main barn of Wanas Konst, Vanas estate, Knislinge: the sculpture park's own hall, an 18th-century barn of fieldstone and brick under one
great tiled roof, with a hoist hood jutting from the ridge at its south end. It holds the exhibition rooms, studio, shop and cafe.

The barn is the western of the two that face each other across the avenue: OpenStreetMap names it "Wanas Konsthall" (way 68267996), and the park's
own visitor page puts the car park behind the Main Barn, where the aerial and the park's map have it. The eastern twin, the hotel in the old stables and the
castle are left out, as is the sculpture park.

Plan: OpenStreetMap's outline, squared up on Esri's aerial of 2022 (they agree within about 2 m).
Heights: no open survey reaches the estate. They are scaled from a square-on photograph of the south gable by its 18 m width: eaves 3.3 m, ridge 13.2 m,
right to about half a metre.
Estimated: the hood's reach (2.6 m), and the height of the flat annex on the west side, seen only from above. The red vent housing on the west slope is left out.

`along` runs north-north-east with the avenue (bearing 31), `out` to the east-south-east, from the record's pin among the estate's roads.
"""


def draw(h):
    b = 31
    s = h.site(b, 56.18676, 14.04639)

    def gable(ring, base, top, roof):
        q = h.part(ring, base, top, roof, 'gabled')
        q[5] = b + 90                                     # slopes to both long sides
        return q

    p = [
        gable(s.box(49, 102.5, -47.6, -29.6), 0, 13.2, 9.9),       # the barn
        gable(s.box(46.4, 50.5, -39.8, -37.4), 11.7, 13.3, 1.3),   # the hoist hood
        h.part(s.box(81.5, 95.5, -57.2, -47.6), 0, 3.0),           # flat annex by the terrace
    ]
    o = s.ring([(49, -47.6), (81.5, -47.6), (81.5, -57.2), (95.5, -57.2), (95.5, -47.6), (102.5, -47.6), (102.5, -29.6), (49, -29.6)])
    g = ['.....#.....',
         '....###....',
         '....#.#....',
         '...##.##...',
         '..###.###..',
         '..#######..',
         '.#########.',
         '###########',
         '#.###.###.#',
         '#.###.###.#']
    return {'o': [o], 'p': p, 'v': 0, 'g': g}
