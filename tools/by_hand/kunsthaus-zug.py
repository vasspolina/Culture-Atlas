"""Kunsthaus Zug, Dorfstrasse 27, Zug: a 16th-century town house at the edge of the old town with two later gallery
wings (myswitzerland.com, which names Franz Fueeg as the architect of the conversion), round a court behind a wall.

Measured: every height, and the plan of the roofs, from swisstopo's open lidar surface less its terrain model (2024,
0.5 m). Level 0 is the paved court before the front (438.5 m above sea); Dorfstrasse outside the wall is 0.8 to 1.3 m
lower and the garden behind the house 4 m higher, so the back shows one storey less than is drawn. The roof edges agree
with swisstopo's aerial. The OpenStreetMap outline of the house (way 398278401) lies about 2 m too far to the
north-west and is not used; the wings' outlines (398278402, 398278400) fit at the street and are cut back at the garden
end, where they run into the town wall.
Estimated: the roof overhang (0.5 m, taken off the lidar's roof edges to get the walls).
Photographs: the front from Dorfstrasse, an aerial from the north, the garden side. Left out: the crenellated court wall
and its gate, the garden pavilion, the chimneys, the skylights, and the planned extension, which is not built.

`along` runs north-east (bearing 35.8) with the front, `out` runs south-east, away from the lake, from the pin.
"""


def draw(h):
    s = h.site(35.8, 47.164907, 8.517413)
    p = [
        h.part(s.box(-8.9, 8.3, -5.6, 6.2), 0, 18.7, 5.3, 'half-hipped'),    # the house, four storeys
        h.part(s.box(-6.7, 0.4, 1.0, 11.3), 0, 17.9, 3.2, 'half-hipped'),    # its rear wing, eaves a metre higher
        h.part(s.box(-2.2, 0.4, -5.5, -1.6), 13.0, 16.0, 1.6, 'gabled'),     # dormer over the front
        h.part(s.box(8.3, 10.4, 0.4, 5.6), 0, 8.9),                          # low stair block, north-east side
    ]
    front = [(18.6, -13.4), (27.6, -12.6), (24.3, 3.0), (16.9, 2.2)]
    back = [(14.8, 1.8), (24.3, 3.0), (19.4, 19.0), (9.0, 18.6)]
    north = [(-30.4, -3.8), (-22.0, -8.6), (-18.8, 14.0), (-26.9, 14.9)]
    # the wing on the street corner: two roofs that meet at a gable, hipped at the far ends
    p.append(h.part(s.ring(front), 0, 9.2, 2.4, 'hipped'))
    p.append(h.part(s.ring([(17.7, -5.6), (26.0, -4.8), (24.3, 3.0), (16.9, 2.2)]), 0, 9.2, 2.4, 'gabled'))
    p.append(h.part(s.ring(back), 0, 10.5, 2.8, 'hipped'))
    p.append(h.part(s.ring([(14.8, 1.8), (24.3, 3.0), (21.8, 11.0), (11.9, 10.2)]), 0, 10.5, 2.8, 'gabled'))
    p.append(h.part(s.ring(north), 0, 6.5, 2.2, 'hipped'))                   # the lower wing to the south-west
    house = s.ring([(-8.9, -5.6), (8.3, -5.6), (8.3, 0.4), (10.4, 0.4), (10.4, 5.6), (8.3, 5.6), (8.3, 6.2), (0.4, 6.2),
                    (0.4, 11.3), (-6.7, 11.3), (-6.7, 6.2), (-8.9, 6.2)])
    o = [house, s.ring(front), s.ring(back), s.ring(north)]
    g = ['..#######..',
         '.#########.',
         '###########',
         '.#########.',
         '.#.#.#.#.#.',
         '.#########.',
         '.#.#.#.#.#.',
         '.#########.',
         '.#.#.#.#.#.',
         '.#########.',
         '.####.####.']
    return {'o': o, 'p': p, 'v': 126, 'g': g}
