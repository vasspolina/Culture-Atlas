"""Zeugma Mosaic Museum, Sani Konukoğlu Bulvarı, Gaziantep (built 2008 to 2010 on the old Tekel factory site, opened
9 September 2011; the architect is not named in the sources found).

From the photographs in Wikimedia Commons, "Category:Exterior of Zeugma Mosaic Museum" (the view from the boulevard,
"ZeugmaMüze.jpg"; up the steps, "ZeugmaMuseum1.jpg"; under the roof, "Gaziantep Zeugma Museum Exterior in 2011 2116.jpg"
and "... 2014 2715.jpg"), Esri satellite imagery, and OpenStreetMap's outline of the complex (way 322631331), which fits the
roofs in the imagery. Published: three blocks (A the museum, B a second gallery block, C the exhibition and conference
centre), exhibition halls on three floors, 25,000 m2 enclosed on a 30,000 m2 site. Seen from the boulevard: a cascade of
steps rises to a court between the museum block (west, with the name on its angled south face) and the conference centre
(southeast, set further forward); a thin, wide roof on tall columns spans the court the whole length of the complex, its
underside dished. The blocks' plan comes from the outline; every height is estimated from people and the steps in the
photographs (blocks about 15 m, the roof's edge at about 18 to 19 m, the court about 2 m above the street).
`along` runs north (bearing 3.3, with the outline's long sides), from the boulevard into the site; `out` runs east.
"""


def draw(h):
    s = h.site(3.3)
    part = h.part
    p = []
    # Block A, the museum: the long west block, its south face cut on the slant towards the boulevard.
    p.append(part(s.ring([(-53.2, -34.7), (63.6, -36.1), (63.6, -4.0), (-30.3, -4.0)]), 0, 15.0))
    # Block B: the northeast block, its west face on the court.
    p.append(part(s.box(12.2, 63.6, 30.3, 62.1), 0, 15.0))
    # The low link between B and C, a terrace in the imagery.
    p.append(part(s.box(-6.6, 12.2, 30.3, 34.6), 0, 5.0))
    # Block C, the exhibition and conference centre, standing forward to the boulevard.
    p.append(part(s.box(-52.2, -6.6, 30.3, 90.4), 0, 15.0))
    # The court, raised above the street at the head of the steps.
    p.append(part(s.box(-34.0, 63.6, -4.0, 30.3), 0, 2.0))
    # The columns along both sides of the court.
    for a in (-31, -19, -7, 5, 17, 29, 41, 53):
        for o in (-3.0, 29.3):
            p.append(part(s.box(a - 0.5, a + 0.5, o - 0.5, o + 0.5), 2.0, 17.5))
    # The roof: a thin edge slab overhanging the blocks, its underside dished in two steps, its top slightly raised.
    p.append(part(s.box(-36.0, 61.0, -6.0, 32.0), 17.5, 18.9))
    p.append(part(s.box(-33.0, 58.0, -1.0, 27.0), 16.8, 17.5))
    p.append(part(s.box(-30.0, 55.0, 4.0, 22.0), 16.2, 16.8))
    p.append(part(s.box(-34.0, 59.0, -2.0, 28.0), 18.9, 19.4))
    # The ground the complex covers, as OpenStreetMap outlines it.
    o = [[37.3851851, 37.075121], [37.3852457, 37.076169], [37.3863496, 37.0761184], [37.3863163, 37.075657],
         [37.3860073, 37.0756712], [37.3859952, 37.0755029], [37.3866219, 37.0754742], [37.3865924, 37.0750652],
         [37.3859166, 37.0750962], [37.3859284, 37.0752598], [37.3855433, 37.0752775], [37.3855457, 37.0753104]]
    # Its mark: the wide roof on its columns between the two blocks, seen from the steps.
    mark = ['###########',
            '.#########.',
            '..#.....#..',
            '###.....###',
            '###.....###',
            '###.....###',
            '###.....###',
            '###########']
    # Seen from the boulevard to the south-southwest, as in the photographs: the camera looks north-northeast up the steps.
    return {'o': [o + [o[0]]], 'p': p, 'v': 15, 'g': mark}
