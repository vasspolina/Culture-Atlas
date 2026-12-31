"""La Nueva Fábrica, Callejón Contreras, Santa Ana, Antigua Guatemala: the gallery, two sheds side by side in a former textile works.

Which shed: OpenStreetMap does not map the works. The gallery's own photograph of its yard shows a long white wall under a
pale corrugated roof whose ridge runs along it, a porch in the middle, and a red-tiled roof just past its right-hand end. Another
photograph of the same porch has the volcano to the left, so the wall faces east. On Esri World Imagery only the white pair of
sheds beside the lane fits that; the close rows of rooflights along its two ridges are those of the gallery's photographs of the
room, where a line of columns stands under the valley between the roofs.
The plan (21 by 25 m) is measured on that imagery, moved about 2 m to agree with OpenStreetMap's neighbouring houses.
No height is published. They are worked out in perspective on the yard photograph from the door, taken as 2.2 m: the wall
5.3 m, the ridge about 7.3 m, the porch 3.2 m. The west ridge is taken to be as high as the east one.
Left out: the other sheds of the works to the west and south, the bus canopy, the ladder tower.
`along` runs from west to the east front, `out` runs south.
"""


def draw(h):
    s = h.site(85, 14.5477804, -90.7263968)
    p = []

    def box(a0, a1, o0, o1, z0, z1, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), z0, z1, roof, shape))

    a0, valley, a1, o0, o1 = -6.1, 4.1, 14.9, -16.5, 8.5
    mid = (o0 + o1) / 2
    box(a0, valley, o0, o1, 0, 7.3, 2.0, 'gabled')
    box(valley, a1, o0, o1, 0, 7.3, 2.0, 'gabled')
    # The porch in the middle of the front.
    box(a1, a1 + 2.8, mid - 2.6, mid + 2.6, 2.9, 3.2)
    for o in (mid - 2.2, mid + 2.2):
        box(a1 + 2.4, a1 + 2.65, o - 0.13, o + 0.13, 0, 2.9)
    # The two roofs from their gable end, and the porch at the side.
    mark = ['..#.....#..',
            '.###...###.',
            '##.##.##.##',
            '#...###...#',
            '#....#....#',
            '#....#....#',
            '###########']
    return {'o': [s.box(a0, a1, o0, o1)], 'p': p, 'v': 300, 'g': mark}
