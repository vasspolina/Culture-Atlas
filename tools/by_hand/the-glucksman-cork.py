"""The Glucksman (Lewis Glucksman Gallery), University College Cork, off Western Road (O'Donnell + Tuomey with Arup, 2004).

From three photographs on Wikimedia Commons ("Glucksman2.jpg", the lawn side seen from the south-west; "Glucksman3.jpg",
the entrance bridge; "LewisGlucksmanGalleryUCCCork.jpg", the stone tower over the channel-glass wing), an aerial view, and
OpenStreetMap's way 92914852 with its two parts (4 and 5 levels). A limestone plinth stands in the trees; on it a glazed
entrance level, set back behind slim columns; over that a timber-clad gallery volume with rounded corners, cantilevered
towards the lawn, with a small projecting window box at its north-west end; a lower glass and timber wing to the
south-east; and a stone-clad tower rising above the timber. No heights are published: the plinth (3.8 m), the soffit
(7 m), the timber top (15.6 m), the wing (12.8 m) and the tower (19.5 m) are estimated from the photographs (people for
scale) and the mapped level counts. The outline and the two volumes' rings are OpenStreetMap's, which fit the aerial
view. Positions are in metres east (`e`) and north (`n`) of the pin; the cantilevered south-west face runs from
(2.4, -6.1) to (-8.8, 8.1).
"""
import math


def draw(h):
    s = h.site(0)                     # along = north, out = east
    part = h.part

    def P(pts):
        return s.ring([(n, e) for e, n in pts])

    sw_a, sw_b = (2.4, -6.1), (-8.8, 8.1)
    dx, dy = sw_b[0] - sw_a[0], sw_b[1] - sw_a[1]
    ln = math.hypot(dx, dy)
    ux, uy = dx / ln, dy / ln          # along the south-west face, towards the north-west
    nx, ny = -uy, ux                   # square to it, outwards (south-west): (-0.785, -0.619)

    def on_face(t, off):
        return (sw_a[0] + dx * t + nx * off, sw_a[1] + dy * t + ny * off)

    p = []
    # The plinth: the whole mapped outline, its south-west edge set back under the cantilever.
    a_in, b_in = on_face(0.0, -3.5), on_face(1.0, -3.5)
    p.append(part(P([(15.7, 23.2), (5.4, 23.2), (1.4, 26.4), (-8.0, 13.8), b_in, a_in, (9.1, -4.8), (15.2, -17.1),
                     (34.5, -6.2), (26.3, -1.1), (19.9, 12.6)]), 0, 3.8))
    # The glazed entrance level on the plinth, under the timber.
    p.append(part(P([(5.0, -1.0), (-4.5, 11.5), (2.0, 20.0), (14.0, 20.0), (17.0, 12.0), (10.6, 6.3)]), 3.8, 7.0))
    # Columns along the lawn side, carrying the cantilever.
    for t in (0.2, 0.5, 0.8):
        c = on_face(t, -1.5)
        p.append(part(s.circle(c[1], c[0], 0.45, 12), 0, 7.0))
    # The timber gallery volume with its rounded west corner (OpenStreetMap's 5-level part), lifted on the columns.
    p.append(part(P([(7.8, -5.3), (4.3, -6.2), (2.4, -6.1), (-8.8, 8.1), (-9.3, 10.4), (-9.1, 12.2), (-8.0, 13.8),
                     (1.4, 26.4), (5.4, 23.2), (15.7, 23.2), (19.9, 12.6), (22.3, 7.5), (12.0, 3.3), (10.6, 6.3),
                     (3.9, 3.2), (7.8, -5.3)][:-1]), 7.0, 15.6))
    # The small window box at the north-west end of the lawn face.
    w0, w1 = on_face(0.78, 0.0), on_face(0.98, 0.0)
    w2, w3 = on_face(0.98, 1.4), on_face(0.78, 1.4)
    p.append(part(P([w0, w1, w2, w3]), 9.5, 15.0))
    # The channel-glass and timber wing to the south-east (OpenStreetMap's 4-level part).
    p.append(part(P([(3.9, 3.2), (10.6, 6.3), (12.0, 3.3), (21.2, 7.1), (23.7, 1.9), (7.8, -5.3)]), 0, 12.8))
    # The stone tower, square to the wing, above the timber.
    t = h.site(65.6, *s.at(9.0, 13.0)[::-1])
    p.append(part(t.box(-4.0, 4.0, -4.5, 3.5), 0, 19.5))
    o = P([(15.7, 23.2), (5.4, 23.2), (1.4, 26.4), (-8.0, 13.8), (-9.1, 12.2), (-9.3, 10.4), (-8.8, 8.1), (2.4, -6.1),
           (4.3, -6.2), (9.1, -4.8), (15.2, -17.1), (34.5, -6.2), (26.3, -1.1), (19.9, 12.6)])
    # Its mark: the lawn view, the rounded timber box on columns over the plinth, the tower behind.
    mark = ['.......##..',
            '..#######..',
            '.#########.',
            '.#########.',
            '.#########.',
            '..#######..',
            '...#..#..#.',
            '...#..#..#.',
            '###########',
            '###########']
    # The camera looks north-east across the lawn at the cantilevered south-west face.
    return {'o': [o], 'p': p, 'v': 52, 'g': mark}
