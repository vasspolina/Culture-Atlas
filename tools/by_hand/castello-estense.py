"""Castello Estense, Ferrara (Bartolino da Novara, from 1385; upper storeys, balconies and tower tops Girolamo da Carpi, after 1554).

Plan and most heights: OpenStreetMap maps the castle in parts, with heights: towers 34 m to their galleries, 44 m to the
roofs of their upper storeys and 48 m to the lanterns, ranges 28 m, the covered way 20 m. Photographs on Wikimedia
Commons agree with those proportions ("Ferrara Castello Estense Esterno Lato Sud 6.jpg", a square view of one long side
with its ravelin; "Castello ferrara.jpg", the corner on Piazza Savonarola). From them, and from the straight-down aerial
(Esri World Imagery), come what the map does not say: the towers' galleries carried out over narrower shafts, the small
towers beside the two ravelins (about 30 m, estimated) and which roofs are pitched. The roofs' own heights are estimated. The moat
and its walls are not drawn. `along` runs north-north-east with the covered way, bearing 31; `out` runs east-south-east.
"""


def draw(h):
    s = h.site(31, 44.837628, 11.619426)
    part = h.part
    p = []
    # The four ranges round the court.
    p.append(part(s.box(-12.0, 25.0, -22.5, -12.0), 0, 28.0, 3.0, 'gabled'))
    p.append(part(s.box(-22.1, -11.7, -14.0, 29.3), 0, 28.0, 3.0, 'gabled'))
    p.append(part(s.box(-11.6, 31.5, 17.8, 29.9), 0, 28.0, 3.0, 'gabled'))
    p.append(part(s.box(19.7, 31.5, -12.1, 29.9), 0, 28.0, 3.0, 'gabled'))
    # The four towers: shaft, gallery on corbels, upper storey, lantern.
    for a0, a1, o0, o1 in ((-25.2, -11.9, -25.2, -11.9),     # San Paolo, west
                           (22.0, 35.4, -25.4, -12.1),       # Santa Caterina, north
                           (22.6, 36.6, 30.0, 43.8),         # Leoni, east
                           (-24.9, -11.4, 29.3, 42.7)):      # Marchesana, south
        a, o = (a0 + a1) / 2, (o0 + o1) / 2
        p.append(part(s.box(a0 + 0.8, a1 - 0.8, o0 + 0.8, o1 - 0.8), 0, 31.0))
        p.append(part(s.box(a0, a1, o0, o1), 31.0, 34.0))
        p.append(part(s.box(a - 5.6, a + 5.6, o - 5.6, o + 5.6), 34.0, 44.0, 2.5, 'pyramidal'))
        p.append(part(s.box(a - 1.9, a + 1.9, o - 1.9, o + 1.9), 42.0, 48.0, 1.0, 'pyramidal'))
    # The two small towers on the west and north-west walls, each behind its drawbridge.
    for a0, a1, o0, o1 in ((-31.5, -22.0, -14.9, -5.0), (17.2, 25.2, -30.5, -22.5)):
        p.append(part(s.box(a0 + 0.5, a1 - 0.5, o0 + 0.5, o1 - 0.5), 0, 24.0))
        p.append(part(s.box(a0, a1, o0, o1), 24.0, 25.6))
        p.append(part(s.box(a0 + 0.9, a1 - 0.9, o0 + 0.9, o1 - 0.9), 25.6, 30.0, 1.4, 'pyramidal'))
    # Their ravelins in the moat, with the passages across.
    p.append(part(s.box(-44.3, -37.8, -15.0, -3.9), 0, 16.0, 1.5, 'hipped'))
    p.append(part(s.box(15.8, 25.0, -45.2, -36.3), 0, 14.0, 1.5, 'hipped'))
    p.append(part(s.box(-37.9, -31.5, -11.8, -8.4), 4.0, 4.6))
    p.append(part(s.box(18.6, 22.3, -36.4, -30.5), 4.0, 4.6))
    # The north-east ravelin, joined to the castle by a block on an arch.
    p.append(part(s.box(45.9, 59.8, -16.4, -4.1), 0, 17.0))
    p.append(part(s.box(31.4, 46.0, -15.3, -4.0), 4.0, 17.5, 2.5, 'gabled'))
    # The hanging garden and the low rooms round the Lions' tower.
    p.append(part(s.box(5.7, 17.6, 39.2, 52.0), 0, 15.0))
    p.append(part(s.box(17.6, 25.4, 43.8, 53.5), 0, 19.0, 2.0, 'hipped'))
    p.append(part(s.box(25.4, 39.0, 43.7, 46.7), 0, 19.0, 1.5, 'skillion'))
    p.append(part(s.box(31.6, 39.3, 24.8, 31.0), 0, 20.0, 2.0, 'hipped'))
    p.append(part(s.box(-11.5, 22.5, 29.9, 39.3), 0, 14.0))
    # The block over the south gate's arch, and the covered way that runs on to the old ducal palace.
    p.append(part(s.box(-43.5, -22.0, 23.2, 32.5), 14.0, 28.0, 3.0, 'gabled'))
    p.append(part(s.box(-30.0, -22.0, 23.1, 32.4), 0, 14.0))
    p.append(part(s.box(-37.4, -30.0, 23.2, 32.5), 7.0, 14.0))
    p.append(part(s.box(-43.5, -37.4, 23.2, 32.5), 0, 14.0))
    p.append(part(s.box(-48.4, -43.5, 23.2, 30.5), 7.0, 16.0, 2.0, 'gabled'))
    p.append(part(s.box(-81.6, -48.4, 20.6, 30.5), 0, 20.0, 3.0, 'gabled'))
    ring = [(17.7, -36.4), (15.8, -36.4), (15.8, -45.1), (24.9, -45.2), (25.0, -36.3), (23.1, -36.3),
             (23.1, -30.5), (25.2, -30.5), (25.2, -25.3), (35.4, -25.4), (35.5, -15.2), (46.0, -15.3),
             (46.0, -16.3), (59.7, -16.4), (59.8, -4.1), (31.4, -3.9), (31.6, 24.8), (39.3, 24.8), (39.3, 31.0),
             (37.7, 31.0), (37.8, 41.2), (38.9, 41.2), (39.0, 46.6), (25.4, 46.7), (25.4, 53.4), (17.6, 53.5),
             (17.6, 52.0), (5.8, 52.1), (5.7, 39.2), (-11.5, 39.3), (-11.4, 42.7), (-24.9, 42.8), (-25.0, 32.4),
             (-43.5, 32.6), (-43.5, 30.4), (-81.6, 30.5), (-81.4, 20.6), (-48.4, 20.5), (-48.4, 23.2),
             (-22.0, 23.1), (-22.2, -5.1), (-31.5, -5.0), (-31.5, -7.4), (-37.9, -7.4), (-37.8, -4.0),
             (-44.2, -3.9), (-44.3, -14.9), (-37.9, -15.0), (-37.8, -12.7), (-31.5, -12.8), (-31.6, -14.9),
             (-25.3, -15.0), (-25.3, -25.2), (-12.0, -25.3), (-12.0, -22.4), (17.2, -22.6), (17.1, -30.5),
             (17.7, -30.5)]
    o = [s.ring(ring), s.ring([(19.7, -12.0), (19.8, 17.7), (-11.7, 17.9), (-11.8, -11.9)])]
    # Its mark: two of the towers with their galleries and lanterns, and the long range between them.
    mark = ['.#.......#.',
            '###.....###',
            '###.....###',
            '###.....###',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '####.#.####',
            '###########']
    # Seen from the south, as from Piazza Savonarola: the Marchesana tower first, the covered way to its left.
    return {'o': o, 'p': p, 'v': 325, 'g': mark}
