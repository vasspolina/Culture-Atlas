"""Museo Gurvich, Peatonal Sarandi 522-524, Ciudad Vieja, Montevideo (Fernando Giordano and Rafael Lorente's rebuilding).

A narrow old house in a row, facing the side of the cathedral: shop front, two tall grey storeys with one balcony on
each, and on its roof a two-storey white gallery set back behind a terrace, which an empty steel frame closes on the
street line. At the back a light patio, and beside it the lift.

Measured: heights and widths from the architects' plans, section and elevation (Metalocus): front 7.5 m wide, 24.7 m
deep, parapet 14.4 m, frame 18.8 m, roofs 18.7 to 19.1 m, patio slab 8 m. Placed on Uruguay's national orthophoto
(IDEuy, 0.06 m a pixel), where its pair of metal roofs with the gap between them shows.
Estimated: the walls round the patio, which only the section shows. The houses either side are left out.
Seen: the front twice, the drawings, the orthophoto. The back was not seen.

`along` runs up Sarandi to the east-north-east from the house's west corner; `out` runs back from the street.
"""


def draw(h):
    lat, lon = h.pin
    s = h.site(68.4, lat + 4.2 / 111320, lon - 17.1 / 91290)
    part, box = h.part, s.box
    p = []
    # The old house: wall, terrace floor, parapet, cornice.
    p.append(part(box(0, 7.4, 0, 19.4), 0, 13.5))
    p.append(part(box(0, 7.4, 0, .35), 13.5, 14.4))
    p.append(part(box(-.1, 7.5, -.7, 0), 13.3, 13.6))
    # Balconies with their rails, window sills, and the lintel over the shop.
    for z in (4.75, 10):
        p.append(part(box(3.6, 5.5, -.7, 0), z, z + .2))
        p.append(part(box(3.6, 5.5, -.7, -.6), z + .2, z + 1.2))
    for z in (5.8, 11):
        p.append(part(box(.8, 2.2, -.25, 0), z, z + .15))
    p.append(part(box(0, 7.4, -.15, 0), 4.7, 4.9))
    # The empty steel frame over the street wall.
    for a0, a1 in ((0, .3), (7.1, 7.4)):
        p.append(part(box(a0, a1, 0, .3), 14.4, 18.8))
        p.append(part(box(a0, a1, .3, 2), 18.5, 18.8))
    p.append(part(box(.3, 7.1, 0, .3), 18.5, 18.8))
    # The gallery on the roof: two halls under lifted metal roofs, a lower stretch between them.
    p.append(part(box(0, 7.4, 2, 9.2), 13.5, 18.7))
    p.append(part(box(0, 7.4, 9.2, 12.6), 13.5, 18.3))
    p.append(part(box(0, 7.4, 12.6, 19.4), 13.5, 18.7))
    p.append(part(box(.2, 7.2, 1.8, 5.5), 18.7, 19.1))
    p.append(part(box(.2, 7.2, 5.5, 9.3), 18.7, 18.95))
    p.append(part(box(.2, 7.2, 12.5, 16), 18.7, 18.95))
    p.append(part(box(.2, 7.2, 16, 19.6), 18.7, 19.1))
    # The back: lift and stair on the west side, the patio over the workshop, its walls.
    p.append(part(box(0, 2, 19.4, 24.7), 0, 18.4))
    p.append(part(box(2, 7.2, 19.4, 22.6), 0, 8))
    p.append(part(box(2, 7.2, 22.6, 24.4), 0, 4.1))
    p.append(part(box(6.9, 7.2, 19.4, 24.7), 4.1, 17.4))
    p.append(part(box(2, 6.9, 24.4, 24.7), 4.1, 17.4))
    # The front: open frame, two storeys of windows, shop.
    mark = ['#########',
            '#.......#',
            '#.#####.#',
            '#########',
            '##..##.##',
            '##..##.##',
            '#########',
            '##..##.##',
            '##..##.##',
            '#########',
            '#.....#.#']
    return {'o': [box(0, 7.4, 0, 24.7)], 'p': p, 'v': 172, 'g': mark}
