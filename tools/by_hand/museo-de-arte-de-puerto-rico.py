"""Museo de Arte de Puerto Rico, 299 Avenida José de Diego, Santurce, San Juan. The museum fills the former surgery
building of the San Juan Municipal Hospital (William H. Shimmelpfennig, 1920) and a five-storey addition behind it
(Otto Reyes Casanova and Luis Gutierrez Negron, "The Museum Group"; the museum opened 1 July 2000). The museum calls
the historic building its west wing and the addition its east wing.

The historic building is two storeys of white stucco under hipped roofs of red tile. Its front faces west-north-west
onto a paved plaza on Avenida de Diego. A central block carries a portico of four columns rising two storeys, under an
attic with the museum's monogram. On each side two ranges run back from the front, joined at the rear by a cross range,
so the front shows five hip-ended ranges with recesses between them. Behind them the addition rises as one flat-roofed
white block, with a taller square block near its middle and a curved end toward Avenida Baldorioty de Castro. A low
flat-roofed wing runs out toward the sculpture garden on the south-east.

Sources: OpenStreetMap way 196598864 "Museo de Arte de Puerto Rico" (one outline for the whole museum, no heights;
used as the outline here, and its corners give the front's recesses, the curved north end and the south-east wing).
The Esri World Imagery aerial (z19) shows the red-tiled ranges, the cross ranges and the flat roofs of the addition.
It sits about 4 m from OpenStreetMap along the front, and the ranges here are laid out symmetrically between the two.
Photographs seen: Wikimedia Commons "Museo de Arte de Puerto Rico.jpg" (2012, the front),
"Santurce - Museo de Puerto Rico.jpg" (the front from the south-west), "Museo de Arte de Puerto Rico en Santurce,
San Juan.jpg" (the front with the murals), "Fachada de Museo de Arte de Puerto Rico.jpg" (the portico). Published: the
addition has five storeys and a three-storey atrium; the whole museum covers 130,000 sq ft. Estimated: every height.
The historic eaves are put at 10.5 m and its ridges at 13.5 m, counting two tall storeys in the photographs. The
portico attic is 14.5 m. The addition is 19 m. The square block is 24 m, from how far it shows above the portico
attic in the frontal photograph, which was taken about 40 m away. The garden wing is 6 m.

Frame: h.site(31) at the front's south-west corner (18.4482365, -66.0666127): `along` runs north-north-east along
the front on Avenida de Diego, and `out` runs east-south-east into the building, from the front (out 0) toward the
garden, in metres.
"""

LAT, LON = 18.4482365, -66.0666127

EAVE, RIDGE = 10.5, 13.5          # historic wings
RANGES = [(0, 9.5), (14.5, 23.5), (51, 60), (65.5, 74.5)]   # the four hip-ended ranges, along
CROSS = [(4, 20), (55, 70)]       # the rear cross ranges joining each pair, along


def draw(h):
    s = h.site(31, LAT, LON)
    part = h.part
    p = []
    # The 1920 hospital building.
    for a0, a1 in RANGES:
        p.append(part(s.box(a0, a1, 0, 14.5), 0, RIDGE, RIDGE - EAVE, 'hipped'))
    for a0, a1 in CROSS:
        p.append(part(s.box(a0, a1, 8.5, 16.5), 0, RIDGE, RIDGE - EAVE, 'hipped'))
    # Flat-roofed links beside the central block, and along the north-west end.
    p.append(part(s.box(23.5, 30, 7.8, 19), 0, EAVE))
    p.append(part(s.box(44, 51, 7.8, 19), 0, EAVE))
    p.append(part(s.box(0, 4, 14.5, 24.6), 0, EAVE))
    p.append(part(s.box(74.5, 78.5, 0, 14), 0, EAVE))
    # Central block under its hipped roof, the attic over the portico, and the four columns.
    p.append(part(s.box(30, 44, 1.5, 17), 0, 15, 3.5, 'hipped'))
    p.append(part(s.box(32.5, 41.5, 0.6, 2.2), 9.3, 14.5))
    for a in (33.2, 35.6, 38.4, 40.8):
        p.append(part(s.circle(a, 1.0, 0.55, 12), 0, 9.3))
    # The 2000 addition: the main block, the taller square block, the curved north end, the garden wing.
    p.append(part(s.ring([(3, 16), (50, 16), (50, 48.4), (3, 48.4)]), 0, 15))
    p.append(part(s.box(50, 66, 16, 48.3), 0, 19))
    p.append(part(s.box(28, 47, 28, 46), 0, 22))
    p.append(part(s.ring([(66, 14), (78.5, 14), (77.4, 15.5), (79.6, 28.6), (79.5, 33.6), (79.8, 39.3), (78.5, 44.0),
                          (75.8, 48.3), (72.4, 50.9), (68.1, 53.0), (66, 48.3)]), 0, 19))
    p.append(part(s.ring([(23.7, 48.4), (56.5, 48.3), (56.4, 72.3), (23.6, 72.1)]), 0, 6))
    o = [[[-66.0666127, 18.4482365], [-66.0665655, 18.4483102], [-66.0665007, 18.4482729], [-66.0664749, 18.4483133],
          [-66.0665394, 18.4483504], [-66.0664961, 18.448418], [-66.0664338, 18.4483821], [-66.0664064, 18.4484249],
          [-66.06647, 18.4484616], [-66.066429, 18.4485241], [-66.0663878, 18.4485899], [-66.0663256, 18.4485541],
          [-66.0663027, 18.4485899], [-66.0663665, 18.4486267], [-66.0663159, 18.4487059], [-66.0662456, 18.4486653],
          [-66.0662187, 18.4487074], [-66.066295, 18.4487513], [-66.0662294, 18.4488467], [-66.0661275, 18.4487786],
          [-66.0661093, 18.4487611], [-66.065992, 18.448717], [-66.0659523, 18.4486933], [-66.065905, 18.4486691],
          [-66.0658731, 18.4486372], [-66.0658508, 18.4485966], [-66.0658465, 18.4485589], [-66.0658503, 18.4485156],
          [-66.0658991, 18.4485211], [-66.0659452, 18.4484482], [-66.0658388, 18.4483869], [-66.0657511, 18.4483363],
          [-66.0659122, 18.4480847], [-66.0660244, 18.4481493], [-66.0661035, 18.4481949], [-66.0662057, 18.4480354],
          [-66.0663982, 18.4481463], [-66.0664139, 18.4481219], [-66.0666127, 18.4482365]]]
    # Its mark: the columned portico under its attic between hip-roofed wings.
    mark = ['....###....',
            '....###....',
            '.#.#####.#.',
            '###########',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '###########']
    # Seen from the plaza on Avenida de Diego, looking east-south-east at the portico.
    return {'o': o, 'p': p, 'v': 121, 'g': mark}
