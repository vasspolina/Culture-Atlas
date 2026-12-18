"""Iziko South African National Gallery, Government Avenue, Company's Garden, Cape Town (foundations 1914, opened
3 November 1930, enlarged 1937; Public Works Department; sources differ on the architects).

There was no mapped file for this record. The outline is OpenStreetMap's multipolygon "South African National Gallery"
(relation 2729449: one outer ring and a small inner court), written out below in metres. Its massing comes from the
garden view in the Wikipedia article (Wikimedia Commons, "South_Africa_National_Gallery.jpg"), the view of the rear
from the street ("South_African_National_Gallery_(rear).jpg") and Esri World Imagery seen straight down: a single storey
of top-lit galleries on a raised terrace, white with balustraded parapets. To the garden: a taller entrance block with
two columns between piers and an attic panel; on each side a colonnaded range; at the two ends small pavilions under
hipped red-tiled roofs. Behind the entrance a square of red hipped roofs round a small open court; beside and behind
it the galleries under long white skylit roofs; at the back on the west a second hipped-roof pavilion.
No heights are published. All heights are estimates from the garden photograph, scaled by the facade's mapped width
(61 m): cornice about 8.5 m, parapet 9.5 m, entrance block 10.5 m with its attic to 11.5 m, hipped roofs over the court
to about 11 m, end pavilions with eaves at 6.8 m and roofs to 9.5 m. The terrace in front is left out.
`along` runs north-east along the garden front (from the Holocaust Centre's side towards Gallery Lane); `out` runs
south-east, from the garden into the building, towards Devil's Peak. The garden front is at out = 6.2 to 7.6, the
building from along = -18.2 to 42.7; its axis is along = 12.3.
"""

# OpenStreetMap's outline (relation 2729449), as (along, out) in metres from the frame below.
OUTER = [(42.7, 22.4), (36.4, 22.4), (36.4, 22.1), (34.5, 22.1), (34.6, 41.5), (32.2, 41.6), (32.2, 43.9), (38.3, 43.8),
         (38.3, 43.2), (35.4, 43.2), (35.3, 40.6), (42.7, 40.5), (42.8, 55.9), (32.3, 56.0), (32.4, 77.1), (31.2, 77.1),
         (31.2, 76.2), (25.6, 76.3), (25.6, 77.2), (24.1, 77.2), (24.0, 70.0), (1.1, 70.2), (1.1, 77.4), (-0.4, 77.4),
         (-0.5, 76.6), (-6.0, 76.6), (-6.0, 77.5), (-7.3, 77.5), (-7.3, 69.3), (-12.6, 69.3), (-12.6, 68.4), (-13.9, 68.4),
         (-13.9, 69.3), (-17.8, 69.4), (-17.9, 59.3), (-7.4, 59.2), (-7.4, 56.4), (-18.0, 56.5), (-18.0, 40.9),
         (-11.9, 40.8), (-11.9, 41.3), (-9.8, 41.3), (-9.9, 22.5), (-11.9, 22.6), (-11.9, 22.9), (-18.1, 23.0),
         (-18.2, 7.6), (-11.9, 7.6), (-11.9, 13.8), (-8.0, 13.8), (-8.0, 12.6), (0.7, 12.5), (0.7, 13.7), (5.5, 13.6),
         (5.5, 6.4), (19.2, 6.2), (19.2, 13.5), (23.7, 13.4), (23.7, 12.2), (32.4, 12.1), (32.4, 13.4), (36.3, 13.3),
         (36.3, 7.1), (42.6, 7.0)]
COURT = [(16.5, 27.3), (8.1, 27.4), (8.2, 36.2), (16.5, 36.1)]


def draw(h):
    s = h.site(42.0, -33.929, 18.417)
    part = h.part
    p = []

    def block(a0, a1, o0, o1, top, roof=0, shape='', base=0):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The garden front: the colonnaded range between the end pavilions, to its parapet.
    block(-11.9, 36.3, 12.5, 22.5, 9.5)
    block(-11.9, -8.0, 12.5, 13.8, 9.5)
    block(32.4, 36.3, 12.5, 13.4, 9.5)
    # The entrance block: two piers, the recessed entrance between them with its two columns, the entablature over
    # them, and the attic panel on top.
    block(5.5, 8.8, 6.2, 14.0, 10.5)
    block(15.9, 19.2, 6.2, 14.0, 10.5)
    block(8.8, 15.9, 9.4, 14.0, 10.5)
    block(8.8, 15.9, 6.2, 9.4, 10.5, base=7.6)
    for a in (10.6, 14.1):
        p.append(part(s.circle(a, 7.0, 0.45, 12), 0, 7.6))
    block(9.0, 15.7, 6.4, 8.4, 11.5, base=10.5)
    # The end pavilions, under hipped red-tiled roofs.
    block(-18.2, -11.9, 7.6, 23.0, 9.5, 2.7, 'hipped')
    block(36.3, 42.7, 7.0, 22.4, 9.5, 2.7, 'hipped')
    # The red hipped roofs round the small open court behind the entrance.
    block(0.0, 24.6, 14.0, 27.3, 11.2, 2.6, 'hipped')
    block(0.0, 24.6, 36.2, 44.0, 11.2, 2.6, 'hipped')
    block(0.0, 8.1, 25.0, 38.5, 11.2, 2.6, 'hipped')
    block(16.5, 24.6, 25.0, 38.5, 11.2, 2.6, 'hipped')
    # The top-lit galleries beside the court, each with a long glazed lantern on its flat roof.
    for a0, a1 in ((-9.9, 0.0), (24.6, 34.5)):
        block(a0, a1, 22.4, 44.0, 9.0)
        block(a0 + 2.4, a1 - 2.4, 24.0, 42.5, 10.3, 1.3, 'gabled', 9.0)
    # The galleries behind: two long wings to the back street and the rooms between them, all skylit.
    for a0, a1 in ((-7.3, 1.1), (24.0, 32.4)):
        block(a0, a1, 44.0, 77.3, 9.0)
        block(a0 + 2.0, a1 - 2.0, 45.5, 75.8, 10.3, 1.3, 'gabled', 9.0)
    block(1.1, 24.0, 44.0, 70.1, 9.0)
    for o0 in (45.5, 53.5, 61.5):
        block(2.6, 22.5, o0, o0 + 6.5, 10.3, 1.3, 'gabled', 9.0)
    # The back corners: the west pavilion under a hipped roof and the low block behind it; the flat block on the east.
    block(-18.0, -7.3, 40.9, 56.5, 9.0, 2.5, 'hipped')
    block(-17.9, -7.3, 59.3, 69.4, 5.0)
    block(32.3, 42.8, 40.5, 56.0, 7.0)
    block(32.2, 38.3, 41.6, 43.9, 7.0)

    o = [s.ring(OUTER), s.ring(COURT)]
    # Its mark: the garden front, the attic over the entrance, the hipped pavilions at the ends, the terrace balustrade.
    mark = ['....###....',
            '.#..###..#.',
            '###.###.###',
            '###########',
            '#.##.#.##.#',
            '###.#.#.###',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Company's Garden, as in the photograph: the camera looks south-east, towards Devil's Peak.
    return {'o': o, 'p': p, 'v': 132, 'g': mark}
