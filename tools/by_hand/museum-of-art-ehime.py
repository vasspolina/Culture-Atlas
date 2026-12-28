"""The Museum of Art, Ehime, in the grounds of Matsuyama Castle: white rooms carried above a glass ground floor.

From the museum's own photographs of the north front, of its porch and hall and of the grounds seen from the castle hill,
two satellite pictures and the city's 3D model (Project PLATEAU, 2020), whose measured roofs give plan and heights: the two western
blocks 15 to 15.6 m, the bridge between them 11.2 m, the long hall 15.4 m with its glazed gallery on the north (14.8 m), the
hipped copper roof 17.8 to 19.3 m, the plant rooms at the east end 19.7 m, the older South Building 18.2 m. The white
blocks curve in at the bottom over the glass: that curve, the 5 m of glass below it and the height under the bridge
are estimated from the photographs. The prefectural library that joins the South Building is left out.
`along` runs east (91 degrees), `out` runs south; the ground is drawn flat.
"""


def draw(h):
    s = h.site(91, 33.840555555, 132.762222222)

    def lifted(a0, a1, o0, o1, top):
        """A white block on a set-back glass floor, its foot curved in on three steps."""
        q = [h.part(s.box(a0 + 2.6, a1 - 2.6, o0 + 2.6, o1 - 2.6), 0, 5)]
        for inset, lo, hi in ((1.8, 5, 5.5), (0.9, 5.5, 6.3), (0.3, 6.3, 7.6), (0, 7.6, top)):
            q.append(h.part(s.box(a0 + inset, a1 - inset, o0 + inset, o1 - inset), lo, hi))
        return q

    p = lifted(-64.6, -49.3, -17.6, 19.8, 15.6)
    p += lifted(-41.6, -18.8, -17.7, 1.6, 14.9)
    p += [
        h.part(s.box(-49.3, -38.5, 1.5, 6), 4.5, 11.2),
        h.part(s.box(-41.6, -33, 5.8, 20), 0, 15.2),
        # The hall between, the main hall and its glazed gallery on the north.
        h.part(s.box(-38.5, -8.2, 1.6, 8.6), 0, 15.4),
        h.part(s.box(-21, -8.2, -10.1, 1.6), 0, 15.4),
        h.part(s.box(-8.2, 36, -10.3, 16.9), 0, 15.4),
        h.part(s.box(-8.6, 36.5, -17.4, -10.3), 0, 14.8),
        h.part(s.box(-1.2, 36.5, -11.7, 18.7), 15.4, 19.3, 1.5, 'hipped'),
        h.part(s.box(-1.2, 36.5, 16.9, 18.7), 0, 15.4),
        # Plant rooms at the east end and the low rooms along the south and north-east.
        h.part(s.box(34, 44.2, -10.4, 17), 0, 19.7),
        h.part(s.box(36.5, 43.9, -17.3, -10.4), 0, 6.6),
        h.part(s.box(8, 38.2, 18.7, 23.2), 0, 6.8),
        h.part(s.box(-8, 1, 16.9, 20.3), 0, 7),
        h.part(s.box(-12.5, -1.4, 8.6, 23.1), 0, 4.6),
        # The South Building.
        h.part(s.box(-40.6, 8.3, 32.9, 61.4), 0, 18.3),
        h.part(s.box(-23.5, -8.4, 43.9, 50.2), 18.3, 21.7),
        h.part(s.box(-32, -16.2, 29.8, 32.9), 0, 6.9),
        h.part(s.box(-14.8, -10, 23.2, 32.9), 0, 6.2),
    ]
    o1 = [(-65, -17.8), (-49.2, -17.8), (-49.1, 1.6), (-41.7, 1.5), (-41.8, -17.9), (-18.8, -17.9), (-18.8, -11.8), (-8.6, -11.8), (-8.6, -17.4), (43.9, -17.4),
          (44.4, 17.2), (38.2, 18.7), (38.2, 23.2), (8, 23.2), (8, 18.8), (1, 18.8), (1, 20.3), (-1.4, 20.3), (-1.4, 23.1), (-12.5, 23.1), (-12.5, 8.6), (-33, 8.6),
          (-33, 21), (-41.6, 21), (-41.7, 6), (-49, 6.1), (-48.9, 21), (-64.7, 21)]
    mark = ['.......####',
            '......#####',
            '###.#######',
            '###.#######',
            '###########',
            '###.#######',
            '.#..#..####',
            '.#..#..####']
    return {'o': [s.ring(o1), s.box(-40.8, 8.4, 32.7, 61.5)], 'p': p, 'v': 151, 'g': mark}
