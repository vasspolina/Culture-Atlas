"""Wellcome Collection, London: the Wellcome Building, 183 Euston Road (Septimus Warwick, 1931 to 1932).

A five-storey Portland stone block with basement and attic (London Picture Archive; Camden conservation area appraisal
for architect and dates): a rusticated ground storey, three storeys behind a giant Ionic order with a pediment over the
four free-standing columns at the centre of the Euston Road front, a balustraded parapet, a set-back attic storey and,
added later, a mansard storey with dormers. OpenStreetMap (way 5090292, "The Wellcome Building", 7 levels and a roof
level) outlines it well, a clean 58.5 by 33.2 m block, but stands it at one height of 22.4 m, so the outline is kept
and the heights come from the photographs: the north-east views of 1932 (Wellcome Collection L0017399 and M0011344),
the night view of the Euston Road front on Wikimedia Commons (The_Wellcome_Building.jpg), and Esri aerial imagery, which
shows the mansard ringing a flat roof with a glazed rooflight over the central stair.

Published: the plan (OpenStreetMap), the storey count. Estimated from the photographs, scaled from the 58.5 m front:
ground storey 5.6 m, top of the columns 17.5 m, cornice 20.2 m, parapet 21.5 m, pediment 23.4 m, attic 24.8 m,
mansard 27.6 m, and the setbacks of the attic (1.2 m) and the mansard.

`along` runs east-north-east along Euston Road from the building's north-west corner to the corner of Gordon Street;
`out` runs south-south-east into the block, towards Gower Place.
"""


def draw(h):
    s = h.site(61.7, 51.525902, -0.134345)
    part = h.part
    outline = s.ring([(0, 0), (58.4, 0), (59.0, 32.9), (-0.2, 33.3)])
    p = []
    # Rusticated ground storey on the whole plan.
    p.append(part(outline, 0, 5.6))
    # The three storeys of the giant order, with the recess behind the four columns at the centre of the front.
    p.append(part(s.ring([(0, 0), (23.5, 0), (23.5, 1.6), (35.0, 1.6), (35.0, 0), (58.4, 0), (59.0, 32.9), (-0.2, 33.3)]),
                  5.6, 17.5))
    for a in (24.9, 27.8, 30.7, 33.6):
        p.append(part(s.circle(a, 0.7, 0.55, 16), 5.6, 17.5))
    # Entablature over the whole, and the cornice standing out from it.
    p.append(part(outline, 17.5, 19.4))
    p.append(part(s.ring([(-0.4, -0.4), (58.8, -0.4), (59.4, 33.3), (-0.6, 33.7)]), 19.4, 20.2))
    # Balustraded parapet round the edge of the roof.
    for ring in (s.ring([(0, 0), (58.4, 0), (58.4, 0.5), (0, 0.5)]),
                 s.ring([(58.4, 0), (59.0, 32.9), (58.5, 32.9), (57.9, 0)]),
                 s.ring([(-0.2, 33.3), (59.0, 32.9), (59.0, 32.4), (-0.2, 32.8)]),
                 s.ring([(0, 0), (0.5, 0), (0.3, 33.3), (-0.2, 33.3)])):
        p.append(part(ring, 20.2, 21.5))
    # The pediment over the central columns, its gable to Euston Road, on a raised block carrying the inscription.
    p.append([[s.box(22.8, 35.7, 0, 2.2)], 20.2, 23.4, 1.6, 'gabled', None, 1])
    # Attic storey, set back behind the parapet; the later mansard storey on it.
    p.append(part(s.ring([(1.2, 1.2), (57.2, 1.2), (57.8, 31.7), (1.0, 32.1)]), 20.2, 24.8))
    p.append(part(s.ring([(1.6, 1.6), (56.8, 1.6), (57.4, 31.3), (1.4, 31.7)]), 24.8, 27.6, 2.8, 'mansard'))
    # Glazed rooflight over the central stair, and the plant room beside it (aerial view).
    p.append(part(s.box(24.0, 32.0, 13.0, 20.0), 27.6, 28.8, 1.2, 'hipped'))
    p.append(part(s.box(14.0, 20.0, 18.0, 24.0), 27.6, 29.4))
    # Its mark: the Euston Road front, pediment over the columns, attic and mansard above.
    mark = ['.....#.....',
            '.##.###.##.',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.##.#.##.#',
            '###########']
    # Seen from across Euston Road, looking south-south-east at the front.
    return {'o': [outline], 'p': p, 'v': 152, 'g': mark}
