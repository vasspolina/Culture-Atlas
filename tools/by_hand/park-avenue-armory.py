"""Park Avenue Armory (Seventh Regiment Armory), 643 Park Avenue (Charles W. Clinton, 1877-1881; head house raised a
storey in 1909 and a recessed fifth storey added about 1930).

From photographs of the Park Avenue front (Wikimedia Commons, "Seventh Regiment Armory - Park Avenue Armory - Front
(48377217362).jpg", taken square on, and "Park Avenue Armory jeh.JPG", from the 66th Street corner), of the Lexington
Avenue end (HABS NY-6295-2, "General view from northeast", and "7th Rgt Lexington Av 67 St jeh.jpg"), an Esri
satellite view, OpenStreetMap's outline of the block (way 266886536, 36.8 m) and the Wikipedia article.
Published: the Park Avenue front 200 ft (61 m) wide; the drill hall 200 by 300 ft (61 by 91 m), its roof top 100 ft
(30 m) above the floor, the iron arches 187 ft (57 m) wide and 75 ft (23 m) high, two tiers of clerestory along the
crest. Measured from the square-on photograph against the 61 m front (estimates): the brick front to 22.7 m, the
mansard to 25.6 m, the recessed fifth storey to 27.5 m, the corner towers to 29 m, the central tower to about 37 m
(OpenStreetMap's 36.8). Estimated from the Lexington photographs: the hall's eaves at 16 m, its gable to 27 m, the
northeast corner tower on Lexington to 33.5 m, the low southeast turret and the crenellated entrance bay to 16-17 m.
The towers' widths and the head house's depth (to out = -28) follow the jogs in the mapped outline.
`along` runs up Park Avenue from 66th Street to 67th (bearing 29); `out` runs from Park Avenue (out = -59.4, the
front between the towers) to Lexington (out = 61); the block runs from along = -30.7 to 31; the pin is the origin.
"""


def draw(h):
    s = h.site(29, 40.76723, -73.9655)
    part = h.part
    p = []
    # The head house on Park Avenue: three storeys of brick, a mansard, and the fifth storey set back behind it.
    p.append(part(s.box(-30.6, 31.0, -59.4, -28.0), 0, 22.7))
    p.append(part(s.box(-30.2, 30.6, -59.0, -28.4), 22.7, 25.6, 2.9, 'mansard'))
    p.append(part(s.box(-24.0, 24.0, -54.0, -29.0), 22.7, 27.5))
    # Its three crenellated towers: one at each corner and the tall one over the entrance, standing proud of the front.
    for a0, a1 in ((-30.6, -20.6), (21.0, 31.0)):
        p.append(part(s.box(a0, a1, -60.4, -49.0), 0, 29.0))
    p.append(part(s.box(-3.7, 4.5, -62.5, -51.0), 0, 37.0))
    # The drill hall behind it, to Lexington Avenue: brick walls, a gabled roof over the arches, its ridge running east.
    p.append(part(s.box(-29.6, 30.6, -28.0, 61.0), 0, 16.0))
    p.append(part(s.box(-29.6, 30.6, -28.0, 61.0), 16.0, 27.0, 11.0, 'gabled'))
    # The two tiers of clerestory along the crest, to 30 m.
    p.append(part(s.box(-8.0, 8.0, -27.0, 60.0), 23.0, 28.3))
    p.append(part(s.box(-4.5, 4.5, -27.0, 60.0), 28.3, 30.0, 0.8, 'gabled'))
    # The Lexington end: the tall tower on the 67th Street corner, the low turret on 66th, the entrance bay between.
    p.append(part(s.box(20.0, 31.0, 50.0, 61.0), 0, 33.5))
    p.append(part(s.box(-30.7, -25.0, 54.5, 61.0), 0, 16.0))
    p.append(part(s.box(-7.5, 7.6, 58.0, 61.2), 0, 17.0))
    # The ground the armory covers, as OpenStreetMap outlines it.
    o = [[-73.9647844, 40.7672387], [-73.9647797, 40.7672452], [-73.9646993, 40.7672118], [-73.9648317, 40.7670275],
         [-73.9648223, 40.7670236], [-73.9648635, 40.7669662], [-73.9649078, 40.7669046], [-73.9649171, 40.7669085],
         [-73.9650486, 40.7667255], [-73.9651291, 40.7667589], [-73.9651198, 40.7667718], [-73.9659512, 40.7671171],
         [-73.9659574, 40.7671085], [-73.9660303, 40.7671388], [-73.9660274, 40.7671429], [-73.9662323, 40.767228],
         [-73.9662348, 40.7672246], [-73.9663, 40.7672516], [-73.9662527, 40.7673174], [-73.9662423, 40.7673131],
         [-73.9661372, 40.7674594], [-73.9661693, 40.7674728], [-73.9661386, 40.7675155], [-73.9661228, 40.7675374],
         [-73.9660907, 40.7675241], [-73.9659851, 40.7676711], [-73.9659955, 40.7676755], [-73.9659509, 40.7677376],
         [-73.9656079, 40.7675951], [-73.9656158, 40.767584], [-73.9647844, 40.7672387]]
    # Its mark: the Park Avenue front, the tall entrance tower between the two corner towers, all crenellated.
    mark = ['....#.#....',
            '....###....',
            '....###....',
            '#.#.###.#.#',
            '###.###.###',
            '###########',
            '###########',
            '###########',
            '#####.#####']
    # Seen from Park Avenue: the front faces west-northwest, so the camera looks east-southeast.
    return {'o': [o], 'p': p, 'v': 119, 'g': mark}
