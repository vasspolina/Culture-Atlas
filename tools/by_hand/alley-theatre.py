"""Alley Theatre, Houston (Ulrich Franzen, opened 1968; renovated 2013-15 with a new fly loft over the Hubbard Stage).

A brutalist block of board-formed concrete on the south half of the block between Smith Street, Louisiana Street and
Texas Avenue; the Alley's 18-storey garage fills the north half against it. Its walls run between round turret-like
towers that flare out at the top (the sources count nine, which hold lifts and air-conditioning plant). The entrance is
at the east end of the Texas Avenue front: a wide flight of steps under a curved drum, beside the tallest tower at the
corner of Louisiana Street. West of it a low slab with a planted top spans a drive-through. Since 2015 a grey metal-clad
fly loft rises above everything on the Smith Street side.

OpenStreetMap maps the outline well (way 54369011, "Alley Theatre", 19 m, with the towers as rounded bumps) and it is
kept as the outline. Sources: photographs from Texas Avenue (Wikimedia Commons, 2003 and 2008; Flickr, 2007-2017,
including one from 2017 that shows the fly loft), Esri satellite imagery (oblique: tall roofs lean south-east, which
gives the fly loft's roof edge and height), and articles on the renovation. Published: the fly loft is 40 to 45 ft
(12 to 14 m) tall above the building and stands on the Smith Street face (Texas Architects; The Architect's Newspaper).
Estimated from photographs and the imagery: the main walls at 12.5 m, the towers at 15.5 m, the corner tower at
Louisiana Street at 19 m (as OpenStreetMap gives the building), the drum from 10.5 to 14.5 m, the planted slab from
4.8 to 7 m, and the fly loft's top at 25.5 m and its east face 12 m in from Smith Street. Eight of the nine towers are
placed (the ninth is not clear in any view I saw).

`along` runs east-south-east (124 degrees) along Texas Avenue, from Smith Street (along = -41) to Louisiana Street
(along = 36). `out` runs south-south-west, from the garage (out = -22) to the Texas Avenue front (out = 26).
"""


def draw(h):
    s = h.site(124)
    part = h.part
    # OpenStreetMap way 54369011, as mapped (there is no file for it in tools/by_hand/mapped/).
    o = [[-95.3650443, 29.7618511], [-95.3650548, 29.7618413], [-95.3650651, 29.7618072], [-95.3650903, 29.761781],
         [-95.3651141, 29.7617698], [-95.3651135, 29.761765], [-95.3651216, 29.7617493], [-95.3651478, 29.7617172],
         [-95.3651583, 29.7617135], [-95.3651757, 29.7617173], [-95.3652082, 29.7617372], [-95.3652174, 29.7617461],
         [-95.3652174, 29.761758], [-95.3652117, 29.7617695], [-95.3652341, 29.761773], [-95.3652628, 29.7617777],
         [-95.3653018, 29.7618022], [-95.365327, 29.7618423], [-95.3653861, 29.7618794], [-95.3654006, 29.7618738],
         [-95.3654396, 29.7618718], [-95.3654816, 29.7618881], [-95.3655102, 29.7619199], [-95.3655167, 29.761958],
         [-95.3655233, 29.7619613], [-95.3655333, 29.7619494], [-95.3655438, 29.7619456], [-95.3655612, 29.7619494],
         [-95.3655938, 29.7619693], [-95.3656029, 29.7619782], [-95.3656029, 29.7619901], [-95.3655989, 29.7619985],
         [-95.3656438, 29.7620127], [-95.3656827, 29.7620332], [-95.3657182, 29.7620729], [-95.365725, 29.7620649],
         [-95.3657355, 29.7620612], [-95.3657529, 29.762065], [-95.3657854, 29.7620849], [-95.3657946, 29.7620938],
         [-95.3657946, 29.7621057], [-95.3657889, 29.7621173], [-95.3657703, 29.7621404], [-95.3657606, 29.7621488],
         [-95.3657457, 29.7621531], [-95.3657317, 29.7621512], [-95.3657274, 29.7621486], [-95.3657259, 29.7621664],
         [-95.3657098, 29.7622009], [-95.3656816, 29.7622463], [-95.3656373, 29.7623006], [-95.3656045, 29.7623301],
         [-95.3655616, 29.7623616], [-95.3655722, 29.7623715], [-95.3655722, 29.7623834], [-95.3655665, 29.762395],
         [-95.3655479, 29.7624181], [-95.3655382, 29.7624265], [-95.3655234, 29.7624308], [-95.3655093, 29.7624289],
         [-95.3654768, 29.762409], [-95.3654696, 29.7624001], [-95.3654683, 29.7623904], [-95.3654765, 29.7623746],
         [-95.3654644, 29.7623742], [-95.365435, 29.7623646], [-95.3653938, 29.7623444], [-95.3653582, 29.7623067],
         [-95.3653496, 29.7623146], [-95.3653387, 29.7623178], [-95.3653229, 29.7623157], [-95.3652872, 29.7622961],
         [-95.3652798, 29.7622869], [-95.3652788, 29.7622785], [-95.3652871, 29.7622626], [-95.3652683, 29.7622415],
         [-95.3652574, 29.7622308], [-95.3652477, 29.7622235], [-95.3652297, 29.7622123], [-95.3651996, 29.7621986],
         [-95.3651888, 29.7621963], [-95.3651788, 29.7621962], [-95.3651652, 29.76219], [-95.3650933, 29.7621456],
         [-95.3650645, 29.7621464], [-95.3650352, 29.7621409], [-95.3649986, 29.7621177], [-95.364973, 29.7620945],
         [-95.3649664, 29.7620756], [-95.3649624, 29.7620791], [-95.3649476, 29.7620833], [-95.3649335, 29.7620814],
         [-95.364901, 29.7620615], [-95.3648939, 29.7620526], [-95.3648925, 29.762043], [-95.3649006, 29.7620273],
         [-95.3649268, 29.7619952], [-95.3649373, 29.7619914], [-95.3649407, 29.7619922], [-95.3649433, 29.7619779],
         [-95.3649502, 29.7619557], [-95.3649651, 29.7619291], [-95.3649907, 29.761905], [-95.3650028, 29.7618995],
         [-95.3650096, 29.7618862], [-95.3650358, 29.7618541], [-95.3650443, 29.7618511]]
    top = 12.5
    p = []
    # The main block: the mapped outline, cut back at the entrance, where the steps run in under the drum.
    body = [s.of(q) for q in o[:-1]]
    front = [q for q in body if not (-10.0 < q[0] < 26.7 and q[1] > 18.0)]
    i = next(k for k, q in enumerate(front) if q[0] < -10.0 and q[1] > 18.0)
    front[i:i] = [(26.7, 17.0), (6.0, 17.0), (6.0, 19.0), (-10.0, 19.0)]
    p.append(part(s.ring(front), 0, top))
    # The entrance drum over the steps, between the planted slab and the corner tower.
    drum = [(6.0, 16.0)] + [(16.3 + 10.3 * c, 16.0 + 9.5 * w) for c, w in
                            ((-1.0, 0.35), (-0.9, 0.62), (-0.7, 0.82), (-0.4, 0.95), (0.0, 1.0), (0.4, 0.95),
                             (0.7, 0.82), (0.9, 0.62), (1.0, 0.35))] + [(26.6, 16.0)]
    p.append(part(s.ring(drum), 10.5, 14.5))
    # The low slab with its planted top over the drive-through, on a pier at its west end.
    p.append(part(s.ring([(-10.5, 18.5), (5.5, 18.5), (5.5, 23.0), (3.5, 25.6), (-2.4, 26.1), (-6.7, 24.7),
                          (-10.5, 22.0)]), 4.8, 7.0))
    p.append(part(s.box(-10.5, -7.5, 18.5, 22.5), 0, 4.8))
    # The fly loft of 2015, on the Smith Street side, its west face following the curve of the old wall.
    p.append(part(s.ring([(-29.0, -11.0), (-29.0, 17.0), (-38.3, 17.0), (-39.4, 13.6), (-40.2, 9.5), (-40.7, 3.8),
                          (-40.6, -3.6), (-39.9, -8.0), (-39.2, -11.0)]), 0, 25.5))
    # The towers: round shafts that widen into a flared cap.
    towers = [(-36.8, 20.2, 4.3, 15.5), (-14.5, 21.0, 4.0, 15.5), (3.0, 14.0, 4.0, 16.5), (31.0, 20.8, 4.6, 19.0),
              (32.0, 2.0, 4.0, 15.5), (31.2, -16.8, 4.3, 15.5), (-14.4, -18.2, 4.0, 15.5), (-36.6, -17.8, 4.3, 15.5)]
    for a, b, r, t in towers:
        p.append(part(s.circle(a, b, r, 16), 0, t - 3.0))
        p.append(part(s.circle(a, b, r + 1.1, 16), t - 3.0, t))
    mark = [
        '##......###',
        '##.###...#.',
        '##..#..###.',
        '###########',
        '#####...###',
        '#####...###',
        '#####...###',
        '###########',
    ]
    return {'o': [o], 'p': p, 'v': 34, 'g': mark}
