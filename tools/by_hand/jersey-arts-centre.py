"""The Jersey Arts Centre, Phillips Street, St Helier: a plain red-brick block of the early 1980s holding the Benjamin Meaker
Theatre and the Berni Gallery; glazed along the ground at its cut-off corner, a railed roof edge, a set-back top.

Plan: OpenStreetMap's outline (way 206673031, named JAC), 28 by 27 m, which the Esri aerial matches; the cut-off corner and
the set-back top are placed from the aerial.
No height is published. Read from a photograph of the corner with the cafe awning (a concert listing for the centre; the same
brick and green awnings carry the centre's name in Visit Jersey's and the BBC's photographs), against the glazed doors: the
ground storey about 3.2 m, the brick wall about 7.5 m, the set-back top about 9.5 m.
Estimated: the cut-off corner is taken to be the south-east one, where the aerial shows the roof edge cut; the extent of the
set-back top (the white roof in the aerial).
Left out: the awnings, the railings, the roof plant.
`along` runs east, `out` runs south; Phillips Street is on the east side.
"""


def draw(h):
    s = h.site(90)
    o = [(-18.6, -17.7), (9.3, -18.0), (9.6, 5.5), (6.5, 8.7), (-18.0, 9.0)]
    p = [
        h.part(s.ring(o), 0, 7.5),                     # the brick block
        h.part(s.box(-17, 7, -17.3, 4), 7.5, 9.5),     # the set-back top
    ]
    # The brick block over its glazed ground storey.
    mark = ['..#######..',
            '###########',
            '###########',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [s.ring(o)], 'p': p, 'v': 315, 'g': mark}
