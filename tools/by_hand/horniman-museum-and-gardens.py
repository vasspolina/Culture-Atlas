"""Horniman Museum, 100 London Road, Forest Hill (Charles Harrison Townsend, 1898-1901; library and lecture hall by
Townsend, 1911-12; Centenary extension by Allies and Morrison, 2002).

From OpenStreetMap's outlines of the museum, its clock tower and the old library (ways 210442848, 1188978201, 5095248),
Esri aerial imagery, the drone view from the south-east and the views along the London Road front on Wikimedia Commons
("An aerial view of the Horniman museum.jpg", "Front of the Horniman Museum.jpg", "Horniman Museum - 2026-07-04.jpg"),
the Grade II* listing summary (a wide segmental gable that expresses the glazed barrel roof behind it, a tall clock
tower) and Allies and Morrison's description of their extension (a long vaulted metal roof that makes a third gable to
the street). Read west to east along London Road: the flat-roofed 1912 library; the 2002 vault, 15 m wide and 53 m long,
running up to the gardens; Townsend's lower middle wing, two square stone blocks either side of a slate roof; the
South Hall behind the mosaic gable (the mosaic is 9.8 m by 3.0 m, published) with a flat-roofed range along its east
side; the clock tower at the south-east corner; and behind the South Hall, up the slope, the North Hall with its own
glazed barrel and red-brick gable. Plan positions come from the mapped outlines and the aerial (roofs there lean about
a fifth of their height north). No heights are published: the tower (about 26 m to its turrets), the mosaic gable's
crown (13.5 m) and the other walls are estimated from the photographs, scaled from the tower's mapped width (6.8 m)
and the mosaic. The ground rises north, so the North Hall is drawn a little higher than the South Hall, as it shows
above it. The 1894 conservatory just north of the museum is a separate building and is left out. `along` runs up the
halls from the London Road front (bearing 6.5); `out` runs east along the front from the 2002 vault's west wall.
"""
import math


def draw(h):
    s = h.site(6.5, 51.4407607, -0.0613982)
    part = h.part
    p = []

    def rounded(a0, a1, o0, o1, r, n=4):
        """A box with rounded corners, as the tower is."""
        pts = []
        for ca, co, d0 in ((a1 - r, o1 - r, 0), (a0 + r, o1 - r, 90), (a0 + r, o0 + r, 180), (a1 - r, o0 + r, 270)):
            for i in range(n + 1):
                t = math.radians(d0 + 90 * i / n)
                pts.append((ca + r * math.cos(t), co + r * math.sin(t)))
        return s.ring(pts)

    # The 1912 library and lecture hall, west of the museum: flat roofed, its west end set back from the road.
    p.append(part(s.ring([(0, -15.1), (0, 0), (23.5, 0), (23.5, -22.8), (3.8, -22.8), (3.8, -15.1)]), 0, 8.0))
    # The 2002 extension: a long vault with its gable to the road, and its lower flat-roofed east side.
    p.append(part(s.box(0, 53.0, 0, 15.0), 0, 14.5, 5.5, 'round'))
    p.append(part(s.box(0, 51.6, 15.0, 17.5), 0, 8.0))
    # Townsend's middle wing: two square stone blocks on the front, a slate roof between them, a flat link behind.
    p.append(part(s.box(0, 4.5, 16.5, 20.5), 0, 11.7))
    p.append(part(s.box(0, 4.5, 26.0, 30.5), 0, 11.0))
    p.append(part(s.box(2.0, 22.0, 18.5, 28.0), 0, 10.0, 3.0, 'gabled'))
    p.append(part(s.box(22.0, 37.0, 17.5, 30.0), 0, 8.0))
    p.append(part(s.box(37.0, 51.6, 17.5, 19.5), 0, 7.0))
    p.append(part(s.box(37.0, 51.7, 25.3, 30.0), 0, 8.0))
    # The South Hall: the mosaic gable on the road, a glazed barrel behind it; a flat brick range along its east side.
    p.append(part(s.box(0, 35.5, 30.0, 45.5), 0, 13.5, 4.5, 'round'))
    p.append(part(s.box(0.5, 35.5, 45.5, 50.5), 0, 8.5))
    # The North Hall, up the slope behind it: a higher barrel and its own flat east range.
    p.append(part(s.box(35.5, 70.5, 29.5, 45.5), 0, 16.5, 5.0, 'round'))
    p.append(part(s.box(35.5, 70.5, 45.5, 50.5), 0, 10.5))
    # The clock tower at the south-east corner: a square shaft with rounded corners, a corbelled cornice, a parapet
    # ring and four domed turrets.
    ta0, ta1, to0, to1 = -6.8, 0.0, 46.2, 53.1
    p.append(part(rounded(ta0, ta1, to0, to1, 1.3), 0, 21.0))
    p.append(part(rounded(ta0 - 0.3, ta1 + 0.3, to0 - 0.3, to1 + 0.3, 1.5), 21.0, 22.0))
    p.append(part(rounded(ta0 + 0.4, ta1 - 0.4, to0 + 0.4, to1 - 0.4, 1.2), 22.0, 23.8))
    for ca in (ta0 + 0.9, ta1 - 0.9):
        for co in (to0 + 0.9, to1 - 0.9):
            p.append(part(s.circle(ca, co, 0.9, 12), 22.0, 26.1, 0.9, 'dome'))
    # The ground it covers.
    o = s.ring([(0, -15.1), (3.8, -15.1), (3.8, -22.8), (23.5, -22.8), (23.5, 0), (53.0, 0), (53.0, 15.0), (51.6, 15.0),
                (51.6, 19.5), (37.0, 19.5), (37.0, 25.3), (51.7, 25.3), (51.7, 29.5), (70.5, 29.5), (70.5, 50.5),
                (0.5, 50.5), (0, 53.1), (-6.8, 53.1), (-6.8, 46.2), (0, 46.2)])
    # Its mark: the mosaic gable with the panel in it, and the clock tower with its turrets beside it.
    mark = ['........#.#',
            '........###',
            '........###',
            '..####..###',
            '.######.###',
            '.######.###',
            '.#....#.###',
            '.#....#.###',
            '.######.###',
            '###########',
            '###########']
    # Seen from London Road to the south-east, as in the drone view: the tower stands in front of the mosaic gable.
    return {'o': [o], 'p': p, 'v': 340, 'g': mark}
