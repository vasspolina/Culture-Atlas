"""Nkyinkyim Museum, Nuhalenya-Ada: the museum's house, at the edge of the field where its sculptures stand.

A single-storey rendered house under red metal roofs, its porch gable to the south and a long wing to the east, with
flat pale-roofed wings joined on behind it round a yard. Most of the museum is outdoors: heads and figures set in the
ground and round a pond, which are not drawn.
Seen: the south side (Flickr, among one visitor's pictures of the museum), the porch corner (ghanaculture.gov.gh, on an
official visit) with the same wire animal on the wall, and Esri World Imagery from above, where the cross of red roofs
matches both.
Measured: the plan, on the imagery, to about a metre. OpenStreetMap has the grounds but no building.
Estimated: heights: eaves 3.2 m and ridges 5 m, from the man standing before it; the flat wings behind, 3.5 m, are a guess.
Left out: the sheds and shelters among the trees, whose use and height nothing seen gives.
`along` runs north along the porch wing, `out` to the east.
"""


def draw(h):
    s = h.site(8, 5.91347, 0.47475)
    p = []

    def box(a0, a1, o0, o1, z0, z1, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), z0, z1, roof, shape))

    box(-8.4, 12.8, -9.4, -3.8, 0, 3.2)                 # the porch wing, and its roof running out over the porch
    box(-11.5, 12.8, -9.8, -3.4, 3.2, 5, 1.7, 'gabled')
    box(-7.3, -1, -3.8, 8.9, 0, 3.2)                    # the east wing
    box(-7.7, -.6, -6.6, 9.3, 3.2, 5, 1.7, 'gabled')
    box(-7.1, -.8, -14.6, -9.4, 0, 3.2)                 # the short west wing
    box(-7.5, -.4, -15, -6.6, 3.2, 5, 1.7, 'gabled')
    # The porch: floor, steps, posts.
    box(-11.2, -8.4, -9.4, -3.8, 0, .45)
    box(-11.9, -11.2, -8, -5.2, 0, .22)
    for o in (-9.4, -7.8, -5.7, -4.1):
        box(-11.2, -10.9, o, o + .3, .45, 3.2)
    # The flat wings behind.
    box(12.8, 18.4, -10.3, -4.3, 0, 3.5)
    box(18.4, 38.4, -9, -2.2, 0, 3.5)
    box(13.4, 18.9, -4.3, 7.9, 0, 3.5)
    outline = s.ring([(-11.5, -9.8), (-7.5, -9.8), (-7.5, -15), (-.4, -15), (-.4, -9.8), (12.8, -10.3), (18.4, -10.3), (38.4, -9), (38.4, -2.2),
                      (18.9, -2.2), (18.9, 7.9), (13.4, 7.9), (13.4, -3.4), (-.6, -3.4), (-.6, 9.3), (-7.7, 9.3), (-7.7, -3.4), (-11.5, -3.4)])
    # One of the heads the museum is known for, set in the ground.
    mark = ['...#####...',
            '..#######..',
            '.#########.',
            '.#..###..#.',
            '.####.####.',
            '.####.####.',
            '..###.###..',
            '..##...##..',
            '...#####...',
            '....###....',
            '.#########.']
    return {'o': [outline], 'p': p, 'v': 345, 'g': mark}
