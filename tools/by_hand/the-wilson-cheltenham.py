"""The Wilson, Clarence Street, Cheltenham: the town's art gallery and museum, with the extension by Berman Guedes Stretton
that reopened it in October 2013 (the borough council's news page).

Three fronts on the street, left to right: a plain white block with an arched door; the extension, a stone-faced box
standing up behind a tall screen of louvres hung over a glazed ground floor; and a white terrace front of four storeys,
with the shop of the Guild on its ground floor. Behind them flat-roofed galleries run back to the lane.

Measured: the outline (OpenStreetMap way 165991865, which counts the Guild's front as the museum's) and the roof levels
(Environment Agency 1 m lidar, moved about 2 m to fit the outline), above the Clarence Street pavement. Estimated from
a photograph of the street and the architects' picture: the screen, its depth and its foot. The galleries behind are known
only from above. The public library to the north, with its tall stone tower, is another building and is not drawn.

`along` runs from Clarence Street back to the lane (bearing 40), `out` with the street to the south-east.
"""


def draw(h):
    s = h.site(40, 51.901237, -2.077722)
    part, box = h.part, s.box
    p = []

    def block(a0, a1, o0, o1, top, base=0):
        p.append(part(box(a0, a1, o0, o1), base, top))

    # The white block with the arched door, and its parapet.
    block(-13.5, -8, -16.8, -7.6, 13.6)
    p.append([[box(-13.5, -8, -16.8, -7.6), box(-13.1, -8, -16.4, -8)], 13.6, 14.3, 0, '', None, 0])
    # The extension: glazed body, stone box above it, the louvre screen in two leaves on a ledge.
    block(-13.2, -8, -7.6, 3.6, 13.9)
    block(-13, 2, -4, 3.6, 17.5)
    p.append(part(box(-15.1, -13.2, -7.6, 3.6), 3.7, 4.2))
    p.append(part(box(-15.1, -14.7, -7.6, -4.2), 4.2, 14.4))
    p.append(part(box(-15.1, -14.7, -3.9, 3.6), 4.2, 14.4))
    # The terrace front of the Guild.
    block(-14, 2, 3.6, 11.7, 14)
    p.append([[box(-14, 2, 3.6, 11.7), box(-13.6, 1.6, 4, 11.3)], 14, 14.5, 0, '', None, 0])
    # The galleries behind.
    block(-8, -2.4, -16.6, -4, 17.3)
    block(-2.4, 4.6, -18.5, -7.6, 16.8)
    block(-2.4, 4.6, -7.6, -4, 16.2)
    block(2, 7, -4, 11.5, 14.7)
    block(4.6, 11.1, -18.4, -4, 14.3)
    block(7, 11.8, -4, 3.5, 14.3)
    p.append(part(s.ring([(7, 3.5), (11.5, 3.5), (13.2, 11), (7, 11.3)]), 0, 14.2))

    outline = s.ring([(-14.1, 11.8), (-13.8, 3.6), (-15.1, 3.6), (-15.1, -7.6), (-13.6, -7.6), (-13.5, -17.2), (-6.8, -16.7),
                      (-6.6, -18.7), (11, -18.4), (11.1, -5.1), (11.7, -4.8), (12, 3.5), (11.4, 3.6), (13.3, 11), (5.9, 11.4)])
    # The street: the block with the arch, the louvres with the box above, the terrace windows.
    mark = ['....###....',
            '....###....',
            '###########',
            '#.#.....#.#',
            '#######.###',
            '###.....#.#',
            '#.#####.###',
            '###.....#.#',
            '#.#########',
            '#.#.....#.#',
            '#.#.....###']
    # From Clarence Street, from the Guild's end.
    return {'o': [outline], 'p': p, 'v': 15, 'g': mark}
