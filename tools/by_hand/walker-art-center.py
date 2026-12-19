"""Walker Art Center, 725 Vineland Place, Minneapolis (Edward Larrabee Barnes, 1971, extended 1984; Herzog & de Meuron,
2005; entrance pavilion by HGA, 2017).

The Walker's own building page gives the parts: Barnes's brick tower of seven box galleries round a central core,
with three roof terraces; and Herzog & de Meuron's cubic tower clad in folded aluminium mesh, cantilevered over the
plaza on Hennepin Avenue (nearly 50 ft, per the Walker's engineering article), joined to the Barnes building by a long
two-storey glass link. Sources for the massing: Esri World Imagery at zoom 19 (roofs, the
tower's skewed square, the 2017 pavilion) and Wikimedia Commons photographs: "Walker Art Center, May 2009.jpg" (the
Barnes west face from the upper lawn), "Walker Art Center, October 2017.jpg" (the same face with the new pavilion),
"Walker Art Center 02.jpg" and "Walker Art Center 2011.JPG" (the mesh tower and the glass link from Hennepin
Avenue), and the two views from the Irene Hixon Whitney Bridge (2018), which show both towers from the north-east.
No heights are published. All heights here are estimates: Barnes's tallest block (27 m) and its terraces (14 to 18 m)
are scaled from the 2009 west view against the 40 m west face. The mesh tower (28 m, its cube over a glazed ground
storey) is scaled from the Hennepin views against its 31 to 38 m plan. The link (12 m) and the service arm (8 m) are
also estimates. The outline is OpenStreetMap's (way 45530842), which fits the imagery; the 2017 pavilion on the west
face is outside it and is added as a second ring. All positions are in metres east (e) and north (n) of the pin, which
stands on the Vineland Place sidewalk about 13 m north of the Barnes building's north wall.
"""

OUTLINE = [(-33.7, -79.3), (-47.3, -82.4), (-42.3, -108.6), (-28.1, -107.0), (-28.2, -110.6), (-28.3, -114.9),
           (-32.5, -117.0), (-21.0, -142.2), (-18.2, -147.9), (-14.3, -156.1), (-13.6, -157.4), (-8.9, -167.3),
           (2.5, -161.8), (1.1, -158.5), (-0.3, -155.1), (-6.2, -141.2), (-9.3, -133.7), (-6.9, -134.2), (6.4, -137.8),
           (10.4, -123.3), (19.3, -104.6), (8.9, -100.6), (5.9, -99.5), (5.8, -98.9), (6.2, -37.7), (6.1, -34.5),
           (7.4, -34.5), (7.4, -36.5), (12.0, -36.5), (12.1, -31.5), (5.9, -31.4), (6.1, -13.2), (-17.1, -13.2),
           (-17.1, -12.0), (-15.1, -12.0), (-15.2, -7.2), (-20.0, -7.2), (-20.0, -12.9), (-31.9, -13.1), (-33.6, -13.1),
           (-33.6, -24.0), (-33.7, -26.6), (-33.7, -30.0), (-33.5, -57.1)]


def draw(h):
    s = h.site(90)                    # along = east, out = south
    part = h.part

    def ring(pts):
        return s.ring([(e, -n) for e, n in pts])

    def box(e0, e1, n0, n1):
        return ring([(e0, n0), (e1, n0), (e1, n1), (e0, n1)])

    p = []
    # The Barnes building: brick boxes stepping up round the core, square to the compass.
    p.append(part(box(-33.8, 4.5, -13.7, -31.7), 0, 14.0))     # the north terraces (Sol LeWitt's cubes stand on them)
    p.append(part(box(-33.8, -19.7, -31.7, -42.0), 0, 16.0))
    p.append(part(box(-9.7, 4.5, -31.7, -53.9), 0, 18.0))      # the terrace over Hennepin Avenue
    p.append(part(box(-19.7, -9.7, -31.7, -53.9), 0, 24.0))    # the second tower
    p.append(part(box(-33.8, -19.7, -42.0, -53.9), 0, 27.0))   # the tallest block, flush with the west face
    p.append(part(box(6.0, 12.0, -31.5, -36.5), 0, 5.0))       # the stair on the Hennepin side
    p.append(part(box(-33.6, -22.9, -53.9, -79.2), 0, 10.0))   # the low block behind, on the west side
    # The Herzog & de Meuron link: two glazed storeys from the Barnes building to the tower, with the gallery block
    # angled out to the west; its white-walled middle part stands a little higher.
    p.append(part(ring([(-33.7, -53.9), (6.1, -53.9), (5.8, -98.9), (8.9, -100.6), (-5.0, -118.0), (-28.3, -114.9),
                        (-28.1, -107.0), (-42.3, -108.6), (-47.3, -82.4), (-33.7, -79.3)]), 0, 12.0))
    p.append(part(box(-22.9, 2.4, -55.4, -76.6), 0, 13.0))
    # The service arm running south-east to the corner of Hennepin and Lyndale, and the low strip on the tower's west.
    p.append(part(ring([(-32.5, -117.0), (-21.0, -142.2), (-18.2, -147.9), (-14.3, -156.1), (-13.6, -157.4),
                        (-8.9, -167.3), (2.5, -161.8), (1.1, -158.5), (-0.3, -155.1), (-6.2, -141.2), (-9.3, -133.7),
                        (-6.9, -134.2), (-10.0, -120.0), (-28.3, -114.9)]), 0, 8.0))
    # The mesh tower: a skewed square in plan, its cube over a recessed glass ground storey.
    tower = [(-12.9, -95.0), (17.7, -106.6), (7.7, -137.8), (-21.9, -132.0)]
    ce, cn = sum(e for e, n in tower) / 4, sum(n for e, n in tower) / 4
    p.append(part(ring([(ce + (e - ce) * 0.8, cn + (n - cn) * 0.8) for e, n in tower]), 0, 4.5))
    p.append(part(ring(tower), 4.5, 28.0))
    # The 2017 entrance pavilion along the Barnes west face.
    p.append(part(box(-55.6, -33.8, -23.2, -43.3), 0, 5.0))
    o = [ring(OUTLINE), box(-55.6, -33.8, -23.2, -43.3)]
    # Its mark: the mesh cube with its cut corner, the low link, and Barnes's brick tower.
    mark = ['...........',
            '.#####.....',
            '######..##.',
            '######.###.',
            '######.###.',
            '######.###.',
            '###########',
            '###########',
            '###########']
    # Seen from Hennepin Avenue to the south-east, as in the photographs: the mesh tower in front and the glass link
    # running back to the Barnes building.
    return {'o': o, 'p': p, 'v': 310, 'g': mark}
