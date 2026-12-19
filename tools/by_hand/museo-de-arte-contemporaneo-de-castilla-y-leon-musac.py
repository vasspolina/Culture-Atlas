"""MUSAC, Museo de Arte Contemporáneo de Castilla y León, Avenida de los Reyes Leoneses 24, León (Mansilla + Tuñón, 2001-2004;
Mies van der Rohe award 2007).

A single-storey cluster of square and rhomboid modules (Bauwelt 20/2005: "Synthese aus Rhombus und Quadrat") with three
inner courts, wrapped round a concave entrance plaza that opens south-west to the avenue; the plaza walls are clad in the
coloured glass taken from a window of León cathedral, the rest in pale green glass. Tall lantern volumes stand above the
roof (Detail: seven towers at twice the height of the basic structure).

Sources: the outline and the inner courts are OpenStreetMap's multipolygon for the museum (relation 8610883, traced from
the ITACyL orthophoto), checked against the PNOA orthophoto, which it fits. The towers' places are read from that orthophoto:
the roofs that show a lit south face and throw a long ground shadow west, the two lanterns behind the entrance (the foyer
"unter den beiden Oberlichttürmen", Bauwelt), the wide coloured block on the plaza's north-west side (two planes meeting at
a bend, as in the Commons photograph "FachadaMusac.jpg") and the narrow coloured tower at the plaza's south-east corner
(Bauwelt's photograph from the avenue); seven tall volumes in all, as Detail counts. Heights are estimates: the coloured block measures about 17.5 m against people at its
foot (six glass bands), the plaza walls and the low wings three bands, about 9 m; Bauwelt's long sections at 1:1000 give the
same ratio, towers about twice the roof. No published height was found. Base 9 m, towers 18 m.

Frame: h.site(0) at the pin, so `along` runs north and `out` east; the points below are metres east and north of the pin.
"""


# OpenStreetMap's outline (way 27383936), metres (east, north) of the pin.
OUTER = [(-36.1, 51.8), (-30.4, 48.5), (-20.2, 46.4), (-8.9, 39.8), (-4.9, 39.0), (-7.1, 28.1), (-2.0, 27.1), (7.8, 21.4),
         (2.2, 11.7), (11.8, 9.7), (22.2, 3.6), (31.5, 1.7), (39.3, -2.8), (37.0, -14.0), (29.4, -9.6), (24.1, -18.8),
         (18.8, -17.7), (16.6, -28.3), (12.4, -27.5), (10.3, -27.0), (6.0, -24.5), (0.8, -33.4), (-0.2, -33.3), (-4.2, -31.0),
         (-6.4, -41.7), (-12.8, -40.3), (-17.8, -39.3), (-23.1, -48.3), (-32.5, -42.9), (-34.6, -53.3), (-44.8, -51.2),
         (-55.6, -44.9), (-65.1, -42.9), (-75.6, -36.8), (-73.2, -25.1), (-62.5, -31.3), (-52.4, -33.4), (-46.7, -23.7),
         (-45.9, -19.8), (-44.8, -14.4), (-55.2, -12.3), (-65.2, -6.5), (-59.4, 3.5), (-68.6, 5.4), (-79.3, 11.6),
         (-85.0, 12.8), (-82.8, 23.3), (-86.7, 24.1), (-91.2, 26.6), (-93.1, 17.2), (-89.0, 14.9), (-95.1, 4.4),
         (-106.0, 10.8), (-116.3, 12.9), (-110.8, 22.2), (-114.9, 24.6), (-112.5, 36.2), (-106.7, 32.9), (-102.1, 31.9),
         (-96.6, 41.5), (-90.8, 40.3), (-86.6, 37.8), (-84.4, 48.3), (-78.2, 44.7), (-73.9, 43.8), (-68.5, 53.1),
         (-62.0, 51.7), (-51.7, 45.8), (-57.3, 36.2), (-48.2, 34.4), (-43.6, 31.6), (-38.4, 40.6)]
# The inner courts (ways 620740421, 620740425, 620740423, 620740424).
COURTS = [[(-69.8, 30.6), (-74.3, 22.8), (-66.2, 18.1), (-56.4, 16.1), (-51.9, 23.9), (-61.6, 25.9)],
          [(-37.5, 27.9), (-39.3, 18.8), (-30.3, 17.0), (-22.1, 12.2), (-20.3, 21.3), (-28.4, 26.0)],
          [(-50.6, 10.1), (-52.5, 0.9), (-48.4, -1.4), (-39.3, -3.3), (-35.2, -5.7), (-33.3, 3.4), (-37.4, 5.8), (-46.5, 7.7)],
          [(-11.0, -6.1), (-12.8, -15.2), (-8.7, -17.6), (0.4, -19.5), (2.3, -10.4), (-6.9, -8.5)]]
# The tall volumes, each one module of the plan.
TOWERS = [
    # the wide coloured block closing the plaza on the north-west, its plaza face bent at (-106, 10.8)
    [(-116.3, 12.9), (-106.0, 10.8), (-95.1, 4.4), (-89.0, 14.9), (-100.3, 20.8), (-110.8, 22.2)],
    # the narrow coloured tower at the plaza's south-east corner, seen from the avenue
    [(-73.2, -25.1), (-65.4, -29.6), (-67.8, -41.3), (-75.6, -36.8)],
    # the two lanterns over the foyer, behind the entrance in the plaza's inner corner
    [(-43.5, -17.0), (-46.0, -29.5), (-37.5, -31.2), (-35.0, -18.7)],
    [(-36.5, -11.5), (-24.5, -13.5), (-26.5, -23.5), (-35.5, -21.5)],
    # three lanterns along the north side: two narrow ends and, between them, one wide tower over a square and a rhomboid
    # module (both throw long shadows and lean far north in the orthophoto, so they are read as one volume)
    [(-86.6, 37.8), (-84.4, 48.3), (-78.2, 44.7), (-80.4, 34.2)],
    [(-73.9, 43.8), (-68.5, 53.1), (-62.0, 51.7), (-51.7, 45.8), (-57.3, 36.2), (-67.4, 42.4)],
    [(-38.4, 40.6), (-36.1, 51.8), (-30.4, 48.5), (-32.7, 37.3)],
]
BASE, TOP = 9.0, 18.0


def _area(pts):
    return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1])) / 2


def draw(h):
    s = h.site(0)

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    # Holes wound against the outline, so the map cuts them out.
    outer = OUTER if _area(OUTER) > 0 else OUTER[::-1]
    holes = [c if _area(c) < 0 else c[::-1] for c in COURTS]
    rings = [ring(outer)] + [ring(c) for c in holes]
    p = [[rings, 0, BASE, 0, 'flat', None, 0]]
    for t in TOWERS:
        p.append(h.part(ring(t), BASE, TOP))
    # The plaza as one sees it from the avenue: the wide block, the low coloured wall with the two lanterns behind it,
    # the narrow tower.
    mark = ['####.....##',
            '####.##..##',
            '####.##..##',
            '####.##..##',
            '####.....##',
            '###########',
            '###########',
            '###########',
            '###########']
    # Seen from the avenue, looking north-east into the plaza.
    return {'o': rings, 'p': p, 'v': 45, 'g': mark}
