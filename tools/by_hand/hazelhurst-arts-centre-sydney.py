"""Hazelhurst Arts Centre, Kingsway, Gymea: the gallery and studios opened in January 2000 in the garden of the Broadhursts' house.

A spread of single-slope red tiled roofs, each rising to a high wall of louvres with a lean-to under it, round a long flat-roofed
gallery. Architects as Wikipedia gives them: Michael Bennet of Jackson Teece Chesterman Willis with Esther and Trevor Hayter.
Plan: OpenStreetMap's outline; ridges, valleys, the flat gallery roof, the plant yard and the cafe's glass room are off the aerial
(Esri, six dates). Heights are estimated from two photographs from the lawn, against the doors and windows: louvre wall 8.2 m,
lean-to 3.4 to 4.6 m, the east studios 2.8 m at the eaves and 7.2 m at the top, gallery 6.6 m. A guess: the two west wings, seen only from
above and drawn like the north one. Left out: cafe umbrellas, roof plant and gutters, and the house itself, which stands apart to the north.
`along` runs almost east (bearing 98.7) with the gallery, `out` runs almost south, from 34.0331 S, 151.0823 E.
"""

EAST, SOUTH, WEST, NORTH = 98.7, 188.7, 278.7, 8.7      # the way a slope falls


def draw(h):
    s = h.site(98.7, -34.0331, 151.0823)
    p = []

    def slope(a0, a1, o0, o1, low, high, fall):
        q = h.part(s.box(a0, a1, o0, o1), 0, high, round(high - low, 2), 'skillion')
        q[5] = fall
        p.append(q)

    # The north wing: the louvre wall with its lean-to, the roof falling away behind it
    slope(-29.5, -6.1, -19.4, -12.1, 4.4, 8.2, SOUTH)
    slope(-29.5, -9, -23, -19.4, 3.4, 4.6, NORTH)
    # The spine from north to south
    slope(-21.5, -13, -19.4, 24.9, 3.6, 7, WEST)
    slope(-13, -6.1, -15, -0.6, 3.8, 7, EAST)
    # The two wings on the west
    slope(-34.4, -21.5, -1.2, 6.9, 3.4, 6.6, SOUTH)
    slope(-34.4, -21.5, -4.5, -1.2, 3.2, 4.3, NORTH)
    slope(-27.6, -21.5, 17.6, 24.9, 3.4, 6.6, SOUTH)
    slope(-27.6, -21.5, 14.5, 17.6, 3.2, 4.3, NORTH)
    # The studios, their roof rising towards the gallery
    slope(6.4, 26.3, -0.4, 9.8, 2.8, 7.2, NORTH)
    slope(-2.6, 6.4, -0.5, 9.8, 2.8, 6.2, NORTH)
    slope(26.3, 46.3, 3.2, 9.8, 3.6, 6.8, NORTH)
    # The gallery, the plant yard, the cafe's glass room
    p += [h.part(s.ring([(-13, 9.8), (46.4, 9.8), (46.6, 26.6), (-13, 25.2)]), 0, 6.6), h.part(s.box(-13, -2.6, -0.6, 9.8), 0, 4),
          h.part(s.box(-6.1, 14, -6, -0.5), 0, 3)]

    o = [(-29.5, -23), (-6.1, -23), (-6.1, -6), (14, -6), (14, -0.4), (26.3, -0.4), (26.3, 3.2), (46.3, 3.2), (46.6, 26.6), (-27.6, 24.9), (-27.6, 14.5),
         (-21.5, 14.5), (-21.5, 6.9), (-34.4, 6.9), (-34.4, -4.5), (-21.5, -4.5), (-21.5, -12.1), (-29.5, -12.1)]
    # From the lawn: the studios' long roof on the left, the high louvre wall on the right.
    mark = ['......#....',
            '......####.',
            '......#####',
            '.####.##.#.',
            '#########.#',
            '######.####',
            '#.#.##.####',
            '#.#.##.#.##',
            '###########']
    return {'o': [s.ring(o)], 'p': p, 'v': 225, 'g': mark}
