"""Centro Cultural de España, calle Arzobispo Meriño at the corner of Arzobispo Portes, Santo Domingo: a white corner house
with a long lower wing down the street and a yard with a large tree behind it.

Measured: the street walls, from OpenStreetMap; the wings, their roofs and the yard, from Esri World Imagery (OpenStreetMap
gives the yard as part of the building). From a photograph of the corner (El Día, 4 June 2021) and one of the street wall
(Flickr): two tall storeys at the corner under a low gable, the drop to the wing, the old stone doorway and the strip of
bare masonry left in the plaster.
Its south end is hidden by trees in the imagery and is taken from OpenStreetMap.
Estimated: the heights, from the people on the pavement and the storeys; the slope of the wing's roof.
`along` runs with the north wall (bearing 69) from the building's northwest corner, `out` runs south, down the street.
"""


def draw(h):
    s = h.site(69, 18.4703333 + 22.8 / 111320, -69.8842013 - 11.1 / 105590)
    part, ring = h.part, s.ring
    def shed(pts, base, top, roof, down):
        q = part(ring(pts), base, top, roof, 'skillion')
        q[5] = down % 360
        return q
    # The corner house: ridge from west to east, a slope to each side.
    p = [part(ring([(0, 0), (12.9, 0), (11.2, 12.5), (-.2, 13.6)]), 0, 7.2),
         shed([(0, 0), (12.9, 0), (12, 6.4), (-.1, 6.8)], 7.2, 9, 1.8, 339),
         shed([(-.1, 6.8), (12, 6.4), (11.2, 12.5), (-.2, 13.6)], 7.2, 9, 1.8, 159)]
    # The wing along the street, its roof falling to the yard.
    p.append(shed([(3.4, 13.2), (11.2, 12.5), (4.7, 36.9), (-2.6, 37.9)], 0, 6.2, .7, 264))
    # Stone doorway and the strip of bare masonry, a little proud of the wall.
    def wall(o, w, d, z0, z1):
        x = lambda q: 11.2 - (q - 12.5) * 6.5 / 24.4
        p.append(part(ring([(x(o) - .3, o), (x(o) + d, o), (x(o + w) + d, o + w), (x(o + w) - .3, o + w)]), z0, z1))
    wall(15.2, 1.6, .15, 0, 4.4)
    wall(20.6, .6, .35, 0, 3.4)
    wall(22.8, .6, .35, 0, 3.4)
    wall(20.6, 2.8, .35, 2.9, 3.4)
    wall(21, 2, .25, 3.4, 5.6)
    o = ring([(0, 0), (12.9, 0), (11.2, 12.5), (4.7, 36.9), (-2.6, 37.9), (3.4, 13.2), (-.2, 13.6)])
    mark = ['........##.',
            '......####.',
            '....#######',
            '....###.###',
            '#######.###',
            '###########',
            '##.########',
            '##.####.###',
            '##.####.###']
    return {'o': [o], 'p': p, 'v': 235, 'g': mark}
