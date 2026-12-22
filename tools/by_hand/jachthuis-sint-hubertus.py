"""Jachthuis Sint Hubertus, Houtkampweg 9, Otterlo, in the Hoge Veluwe park (H.P. Berlage, designed 1914, built
1915-1920, for Anton and Helene Kroller-Muller).

From OpenStreetMap's footprint (way 271885663, BAG outline, tagged with the house's name and Wikidata Q1678308), the
view across the pond (Wikimedia Commons, "Sint Hubertus Hoge Veluwe 0107 - Front view with lake.jpg"), Berlage's
ground plan of 1914 ("H.P. Berlage Jachthuis St. Hubertus plan 1.jpg") and a kite photograph down onto the roofs. The
plan is symmetric about one axis: a block on the pond with half-round ends, the hall behind it, the tower over the
middle, and two wings at right angles that open round a court (the "antlers"), each ending in a small hooked pavilion.
Two round tea pavilions stand at the ends of the pond wall (OSM ways 271885675 and 271885676).
Published: the tower is 31 m (Dutch Wikipedia). Estimated from the photographs: two storeys under slate hipped roofs,
eaves near 7.5 m and ridges near 13 m; the tower about 7 m square, its body to 27 m under a 4 m roof.
`along` runs along the pond facade from its south-east end to its north-west end; `out` runs from the pond up the axis
into the court; the axis is along = 0, the pond terrace at out = -8.4, the wing ends at out = 36.
"""


def draw(h):
    s = h.site(316, 52.121448, 5.832707)
    part = h.part
    p = []
    # The pond block: a long body with half-round ends, and the low terrace room before it on the water.
    p.append(part(s.box(-8.5, 8.5, -4.0, 3.6), 0, 13.0, 5.5, 'hipped'))
    for a in (-8.5, 8.5):
        p.append(part(s.circle(a, -0.2, 3.85, 24), 0, 11.0, 3.5, 'cone'))
    p.append(part(s.box(-7.8, 7.1, -8.4, -4.0), 0, 4.5))
    # The hall and service rooms behind it, up to where the wings start.
    p.append(part(s.box(-8.2, 8.2, 3.6, 14.0), 0, 13.0, 5.5, 'hipped'))
    # The court front between the wings, with the entrance: a bow towards the court.
    p.append(part(s.ring([(-7.8, 14.0), (7.8, 14.0), (5.8, 19.0), (3.8, 21.3), (1.4, 22.4), (-0.6, 22.4),
                          (-3.3, 21.2), (-4.8, 20.2)]), 0, 9.0, 2.0, 'hipped'))
    # The two wings, mirror images, each ending in a hooked pavilion.
    for m in (1, -1):
        w = [(8.2, 13.8), (20.1, 24.2), (16.2, 28.5), (5.8, 19.0)]
        p.append(part(s.ring([(m * a, o) for a, o in w]), 0, 12.5, 5.0, 'hipped'))
        end = [(20.1, 24.2), (20.4, 29.3), (15.1, 35.0), (13.1, 35.0), (12.9, 32.8), (15.2, 30.2), (16.2, 28.5)]
        p.append(part(s.ring([(m * a, o) for a, o in end]), 0, 10.0, 3.5, 'hipped'))
    # The tower over the middle of the house: 31 m.
    p.append(part(s.box(-4.2, 4.2, 8.0, 16.0), 0, 15.0))
    p.append(part(s.box(-3.5, 3.5, 8.6, 15.4), 15.0, 31.0, 4.0, 'hipped'))
    # The tea pavilions at the ends of the pond wall.
    for a in (-49.2, 49.5):
        p.append(part(s.circle(a, 7.9 if a < 0 else 6.0, 4.4, 12), 0, 7.0, 3.0, 'pyramidal'))
    outline = [(7.1, -8.4), (7.3, -4.2), (10.4, -3.4), (11.9, -1.7), (12.3, 0.4), (11.0, 2.7), (8.8, 3.6), (7.9, 3.5),
               (7.7, 13.7), (9.2, 13.9), (20.1, 24.2), (20.4, 29.3), (15.1, 35.0), (13.1, 35.0), (12.9, 32.8),
               (15.2, 30.2), (14.4, 26.8), (5.8, 19.0), (3.8, 21.3), (1.4, 22.4), (-0.6, 22.4), (-3.3, 21.2),
               (-4.8, 20.2), (-12.7, 28.3), (-13.0, 31.2), (-10.4, 33.5), (-10.7, 35.8), (-12.4, 36.0), (-18.1, 30.7),
               (-18.3, 25.9), (-7.8, 14.2), (-8.4, 4.3), (-10.5, 3.6), (-12.1, 1.8), (-12.4, -0.3), (-11.7, -2.2),
               (-9.9, -3.8), (-8.0, -4.1), (-7.8, -7.9), (-4.5, -8.0), (-4.5, -6.9), (4.5, -7.0), (4.5, -8.4)]
    o = [s.ring(outline), s.circle(-49.2, 7.9, 4.4, 12), s.circle(49.5, 6.0, 4.4, 12)]
    g = ['.....#.....',
         '....###....',
         '....###....',
         '....###....',
         '....###....',
         '....###....',
         '...#####...',
         '.#########.',
         '###########',
         '###########',
         '###########']
    return {'o': o, 'p': p, 'v': 46, 'g': g}
