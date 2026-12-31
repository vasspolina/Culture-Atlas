"""Centro Cultural Banreservas, calle Isabel la Católica 202, Santo Domingo: a colonial house with two floors, said to be one
of the three houses of Francisco de Garay, of 1506 (El Caribe); a cultural centre since January 2013.

The plan is OpenStreetMap's, which gives this house the number 202: 15.8 m of front, an L round two sides of a patio. The
photographs of the whole front (one in the newspaper Hoy; one with the centre's name on the wall) carry the same number over the
carriage door at the right-hand, north end. They show a plain flat-topped wall in two parts with a seam between them,
44 parts in 100 from the north end; Esri World Imagery shows the same seam on the flat roof, 6.5 m from that end.
The height is read off the photograph taken square to the front, against its mapped width: 8.2 m to the top of the wall. The roof
behind it is taken as 0.6 m lower. The tiled gallery on the patio is seen from above only, its height an estimate.
`along` runs south with the street (bearing 175) from the northeast corner, `out` runs west, into the block.
"""


def draw(h):
    s = h.site(175, 18.4758988 + 4.5 / 111320, -69.8840706 + 4.7 / 105590)
    part, box = h.part, s.box
    o = s.ring([(0, 0), (15.8, 0), (14.1, 18.8), (7.2, 18.4), (7.2, 10.3), (0, 10)])
    p = [part(o, 0, 7.6),
         part(box(0, 15.8, 0, .5), 7.6, 8.2),            # the top of the street wall
         part(box(6.4, 6.8, .5, 10), 7.6, 8.0),          # the wall between the two parts, across the roof
         part(box(0.3, 7.2, 10.0, 11.8), 3.7, 4.2)]      # the tiled gallery on the patio
    mark = ['###########',
            '#.........#',
            '#.#.#.#.#.#',
            '#.........#',
            '#.#..#.##.#',
            '#.#....##.#',
            '###########']
    return {'o': [o], 'p': p, 'v': 250, 'g': mark}
