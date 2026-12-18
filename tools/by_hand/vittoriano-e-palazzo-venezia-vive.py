"""Vittoriano (Monumento nazionale a Vittorio Emanuele II, Altare della Patria), Piazza Venezia, Rome (Giuseppe Sacconi,
1885 to 1935; inaugurated 1911). The record covers the institute VIVE, which runs both the Vittoriano and Palazzo
Venezia; its pin lies just behind the Vittoriano, about 13 m beyond the rear wall, and 250 m from Palazzo Venezia, so
the Vittoriano is the building drawn here.

OpenStreetMap maps it in detail (relation 1849830 and some hundred building parts, with mapper heights); that mapping
is the base, simplified to the main volumes and checked against the view from Piazza Venezia (Wikimedia Commons,
"Vittoriano Altare della Patria 2013-09-16.jpg"). Published (Wikipedia): 135 m wide, 130 m deep, 70 m high, 81 m with
the quadrigae. From OpenStreetMap's parts, consistent with those figures and the photograph: the podium to 25 m and the
portico terrace to 35 m; the sixteen columns of the curved portico, 35 to 52 m, under an attic to 60 m; the two
propylaea, each a porch of two columns in antis under a pediment (55 to 60 m) and a hall with a column row on its outer
side, under an attic to 62 m and a stepped plinth to 70 m; the stepped terraces in front (6 to 20 m), the Altare della
Patria block (20 m) and the equestrian statue on it (to 42 m). Estimated: the quadrigae as a block with a pointed top
from 70 to the published 81 m; the plinths drawn as one mansard each; the statue's outline. Left out: the small
pedestal statues, the rostral columns, the halls' rear column rows.

The model is symmetric about the statue's axis except for the podium at the back, which follows the mapped outline.
`along` runs west-south-west along the front, from the east propylaeum to the west one (left to right seen from the
piazza); `out` runs north-north-west, towards Piazza Venezia. The statue stands at along = 0, out = 0; the portico's
back wall is at out = -50 to -58, the foot of the stairs at out = 70.
"""

# The ground the monument covers (OpenStreetMap relation 1849830), in metres in the frame below.
OUTLINE = [
    (-62.1, -90.2), (-50.6, -89.5), (-43.9, -89.1), (-38.7, -88.9), (-35.3, -88.7), (-35.7, -84.0), (-37.2, -69.7),
    (-37.4, -67.9), (-14.5, -67.8), (-3.8, -66.8), (-1.6, -66.6), (2.6, -66.1), (3.4, -67.0), (43.2, -64.4),
    (44.0, -70.6), (47.3, -69.6), (49.2, -69.1), (49.8, -75.9), (70.2, -71.4), (70.6, -69.5), (70.5, -65.7),
    (69.9, -31.1), (64.4, -31.1), (64.3, -24.4), (64.0, -7.1), (57.3, -7.3), (57.2, -3.1), (55.9, -3.0),
    (55.8, 6.5), (55.7, 11.4), (55.6, 17.2), (55.4, 34.3), (53.2, 34.3), (44.3, 34.2), (35.7, 34.1), (32.6, 34.0),
    (30.7, 36.4), (27.6, 38.9), (23.1, 41.4), (20.5, 42.2), (17.9, 42.6), (17.8, 48.7), (17.7, 55.5), (17.6, 60.5),
    (17.6, 66.8), (17.6, 67.8), (21.5, 67.9), (21.4, 73.1), (17.5, 73.0), (17.5, 71.0), (12.3, 70.9), (-15.1, 70.3),
    (-20.8, 70.2), (-20.8, 72.2), (-24.3, 72.2), (-24.2, 70.0), (-24.3, 67.8), (-20.8, 67.9), (-20.7, 65.9),
    (-20.5, 59.7), (-20.5, 53.9), (-20.4, 47.7), (-20.3, 42.0), (-22.8, 41.5), (-25.5, 40.8), (-28.3, 39.4),
    (-30.9, 37.3), (-32.8, 35.1), (-34.2, 33.2), (-38.7, 33.1), (-46.1, 33.0), (-54.6, 32.9), (-57.6, 32.8),
    (-57.3, 14.1), (-57.2, 4.5), (-57.2, -1.9), (-57.1, -11.2), (-63.1, -11.4), (-63.0, -24.6), (-63.0, -26.2),
    (-62.6, -36.9), (-65.7, -37.0), (-75.1, -37.3), (-75.1, -60.4), (-72.4, -60.4), (-72.1, -88.2), (-69.2, -88.1),
    (-62.1, -87.9),
]


def draw(h):
    s = h.site(252, 41.894765, 12.482987)
    part = h.part
    p = []

    def mirror(pts):
        return [(-a, o) for a, o in reversed(pts)]

    def both(pts, base, top, roof=0, shape='', across=0):
        for q in (pts, mirror(pts)):
            p.append([[s.ring(q)], base, top, roof, shape, None, across])

    def column(a, o, r, base, top):
        p.append(part(s.circle(a, o, r, 8), base, top))

    # The podium, to 25 m: the outline behind the front terraces.
    front = [(33.7, -3.3), (33.7, -8.4), (16.9, -8.7), (-16.7, -9.6), (-35.9, -10.2), (-36.2, -2.1)]
    podium = OUTLINE[:28] + front + OUTLINE[75:]
    p.append(part(s.ring(podium), 0, 25.0))
    # The terraces in front, stepping down to the piazza on each side of the stairs.
    both([(16.5, -8.8), (33.7, -8.4), (33.7, 6.5), (16.3, 8.2)], 0, 18.0)
    both([(33.7, -3.1), (56.0, -3.0), (55.7, 17.2), (36.3, 17.2), (36.5, 6.5), (33.5, 6.5)], 0, 15.0)
    both([(36.3, 17.2), (55.7, 17.2), (55.4, 34.2), (35.9, 34.2)], 0, 8.0)
    # The landing at the head of the stairs, and the stairs.
    landing = [(0, 16.6), (5.0, 15.8), (8.0, 14.7), (11.1, 13.2), (13.7, 10.5), (16.3, 10.5), (16.3, 8.2), (36.5, 6.5),
               (36.3, 17.2), (35.9, 34.2), (32.6, 34.0), (30.7, 36.4), (27.6, 38.9), (23.1, 41.4), (20.5, 42.2),
               (18.0, 42.5)]
    p.append(part(s.ring(landing[1:] + mirror(landing[1:])), 0, 6.0))
    p.append(part(s.box(-19.5, 19.5, 42.0, 70.5), 0, 3.0))
    # The Altare della Patria, with the equestrian statue of Victor Emmanuel II on its pedestal.
    altar = [(0, 16.6), (5.0, 15.8), (8.0, 14.7), (11.1, 13.2), (13.7, 10.5), (16.3, 10.5), (16.3, 8.2), (16.8, -9.2)]
    p.append(part(s.ring(altar[1:] + mirror(altar[1:])), 0, 20.0))
    p.append(part(s.box(-4.3, 4.3, -5.5, 9.0), 20.0, 31.0))
    p.append(part(s.box(-2.8, 2.8, -4.5, 8.0), 31.0, 42.0))

    # The terrace of the portico and the floors of the propylaea, 25 to 35 m: one slab with the portico's curved front.
    curve = [(4.0, -44.5), (12.7, -43.8), (20.4, -42.6), (28.0, -40.8), (35.1, -38.5), (37.1, -36.0), (37.1, -27.5),
             (54.9, -27.5), (54.9, -35.1), (58.2, -35.1), (58.2, -58.5), (28.0, -56.5), (16.8, -57.0), (5.0, -57.8)]
    deck = [(0, -44.8)] + curve + [(0, -58.2)] + mirror(curve)
    p.append(part(s.ring(deck), 25.0, 35.0))
    # Under each porch, the block that steps down in front of it (to 30 m).
    both([(36.7, -27.5), (54.9, -27.5), (54.5, -18.8), (36.6, -19.0)], 25.0, 30.0)

    # The portico: sixteen columns on a slight curve, its back wall, and the attic over them.
    for i in range(8):
        a = 2.1 + 4.2 * i
        column(a, -48.0 + 0.0045 * a * a, 1.4, 35.0, 52.0)
        column(-a, -48.0 + 0.0045 * a * a, 1.4, 35.0, 52.0)
    wall = [(34.8, -57.0), (34.9, -48.8), (31.0, -49.6), (15.3, -51.8), (0, -52.3)]
    p.append(part(s.ring(wall + mirror(wall)[1:] + [(0, -58.2)]), 35.0, 52.0))
    p.append(part(s.ring(deck), 52.0, 60.0))

    # The propylaea, one each side.
    # Inner wall (with the inner anta of the porch) and outer anta; the porch's two columns in antis; the corner pier
    # and the four columns of the hall's outer side.
    both([(35.0, -58.4), (39.3, -58.4), (39.3, -36.0), (39.0, -36.0), (39.0, -27.5), (37.1, -27.5), (37.1, -36.0),
          (35.0, -36.0)], 35.0, 55.0)
    both([(53.0, -35.1), (54.9, -35.1), (54.9, -27.5), (53.0, -27.5)], 35.0, 55.0)
    for a in (42.6, 49.4):
        column(a, -28.8, 1.1, 35.0, 55.0)
        column(-a, -28.8, 1.1, 35.0, 55.0)
    both([(53.3, -58.5), (58.2, -58.5), (58.2, -53.4), (53.3, -53.4)], 35.0, 55.0)
    for o in (-37.6, -41.8, -46.0, -50.4):
        column(55.6, o, 1.25, 35.0, 55.0)
        column(-55.6, o, 1.25, 35.0, 55.0)
    # The pediment over the porch, its ridge running out to the piazza; the attic over the hall.
    both([(37.1, -35.9), (54.9, -35.1), (54.9, -27.5), (37.1, -27.5)], 55.0, 60.0, 5.0, 'gabled', 1)
    both([(35.0, -58.5), (58.2, -58.5), (58.2, -35.1), (35.0, -35.6)], 55.0, 62.0)
    # The stepped plinth (62 to 70 m) and the bronze quadriga with its Victory (to 81 m).
    both([(36.6, -57.0), (55.8, -57.0), (55.8, -37.5), (36.6, -37.5)], 62.0, 70.0, 8.0, 'mansard')
    both([(43.0, -51.0), (50.5, -51.0), (50.5, -44.0), (43.0, -44.0)], 70.0, 81.0, 5.0, 'pyramidal')

    mark = ['.#.......#.',
            '###.....###',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '...#####...',
            '..#######..']
    # Seen from Piazza Venezia, looking south-south-east at the front.
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 162, 'g': mark}
