"""Museum of Applied Arts, Budapest (Iparmuveszeti Muzeum; Odon Lechner and Gyula Partos, 1893 to 1896).

There was no mapped file. The outline is OpenStreetMap way 240902171 ("Iparmuveszeti Muzeum", wikidata Q1088467), fetched
from the OpenStreetMap API: the front wing on Ullo"i ut, the side wings on Kinizsi utca and Hogyes Endre utca, the
glass-roofed central hall between them, and the two courts left open to the south-west where the rear wing was never
built. Esri aerial imagery agrees with it. It carries no heights, so they come from photographs: the main facade seen
from the east corner (Wikimedia Commons, "Main facade from south", DSCN3639) and the oblique aerial view on the English
Wikipedia page ("Iparmuveszeti legifoto"). Published: the architects, dates, four storeys, the plan. Estimated from the
photographs (no source gives heights): the wings stand 19 to 20 m to the cornice under tall tiled hipped roofs to
26 to 28 m; the entrance tower to 28.5 m, its green tiled dome to 38 m (the lantern above it, about 46 m, was taken down
in 2011 and is left out); the corner pavilion on Hogyes Endre utca under its pointed dome to about 33 m; the central
hall under a hipped glass-and-metal roof to about 26 m, with the small dome of the vestibule between it and the tower.
`along` runs south-east down the Ullo"i ut facade from its north (Kinizsi utca) corner; `out` runs south-west, into the
block. The entrance tower stands at along 31 to 49.
"""

OUTLINE = [[19.0685493, 47.4861771], [19.0685772, 47.4862061], [19.0684818, 47.4862533], [19.068385, 47.4863011],
           [19.0683573, 47.486273], [19.0680616, 47.4864231], [19.0680101, 47.4864262], [19.0676182, 47.4862311],
           [19.0671796, 47.4860128], [19.0672332, 47.4859612], [19.0672671, 47.485978], [19.0675132, 47.4857436],
           [19.0676538, 47.4858054], [19.0674312, 47.4860144], [19.0676632, 47.4861332], [19.0677312, 47.4860699],
           [19.0677827, 47.4860699], [19.0677991, 47.4861031], [19.0677288, 47.4861712], [19.0679702, 47.4862805],
           [19.0680812, 47.4862201], [19.0680569, 47.4861938], [19.068064, 47.4861586], [19.0677921, 47.4858988],
           [19.0677944, 47.4858608], [19.0681671, 47.4856882], [19.0682233, 47.4856961], [19.0684858, 47.48594],
           [19.0685374, 47.4859337], [19.0685772, 47.4859669], [19.0686963, 47.4859102], [19.068268, 47.4856464],
           [19.0682418, 47.4856656], [19.0681034, 47.4855883], [19.0682224, 47.4854928], [19.0686137, 47.4857286],
           [19.0689593, 47.4859368], [19.0689686, 47.4859702], [19.0685493, 47.4861771]]


def draw(h):
    # Origin: the north corner, Ullo"i ut and Kinizsi utca.
    s = h.site(126.5, 47.4864262, 19.0680101)
    part = h.part
    p = []
    # Front wing on Ullo"i ut, under its tall tiled hipped roof.
    p.append(part(s.ring([(0, 0), (3.3, -2), (88.2, -2.1), (89.8, 1.3), (86.7, 16), (-4.6, 15)]), 0, 28, 8, 'hipped'))
    # Wing on Hogyes Endre utca (south-east), with the long yellow-and-green roof.
    p.append(part(s.ring([(75.7, 15.5), (86.7, 16), (82.7, 35.4), (74.6, 74), (61.1, 70.8), (64.4, 57.7), (67.2, 58.2)]),
                  0, 27, 8, 'hipped'))
    # Wing on Kinizsi utca (north-west).
    p.append(part(s.ring([(-4.6, 15), (-10.8, 35), (-22.8, 74.2), (-16.2, 76.4), (-15.3, 73.4), (-7.7, 62.8),
                          (-1.6, 41.7), (-0.1, 35.4), (7.2, 14.8)]), 0, 26, 7, 'hipped'))
    # The short rear wing at its south-west end.
    p.append(part(s.ring([(-15.3, 73.4), (15.2, 83.3), (19.6, 71.5), (-7.7, 62.8)]), 0, 23, 6, 'hipped'))
    # The central hall, under its hipped glass-and-metal roof.
    p.append(part(s.ring([(17.9, 15.3), (18.2, 18.7), (21, 21.5), (21.7, 56.9), (24.4, 60.2), (58.4, 59), (61.2, 55.8),
                          (61, 22.2), (64.5, 20.5), (64.7, 15.7)]), 0, 26, 9, 'hipped'))
    # The entrance tower, projecting from the facade, its drum and green tiled dome.
    p.append(part(s.box(31, 49, -5.6, 10), 0, 28.5))
    p.append(part(s.circle(40, 2.5, 7.5), 28.5, 30))
    p.append(part(s.circle(40, 2.5, 7), 30, 38, 8, 'dome'))
    # The small dome over the vestibule, behind the tower.
    p.append(part(s.circle(40, 17, 4.5), 18, 23))
    p.append(part(s.circle(40, 17, 4.5), 23, 27, 4, 'dome'))
    # The corner pavilion on Hogyes Endre utca, its hipped roof and pointed dome.
    p.append(part(s.ring([(73, -2.1), (88.2, -2.1), (89.8, 1.3), (87.2, 14), (73, 14)]), 0, 28, 7, 'hipped'))
    p.append(part(s.box(77, 86, 1.5, 10.5), 24, 26))
    p.append(part(s.box(77.5, 85.5, 2, 10), 26, 33, 7, 'dome'))
    # Its mark: the Ullo"i ut facade with the corner dome and the tower dome.
    mark = ['.......#...',
            '..#...###..',
            '.###.#####.',
            '####.#####.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the east corner, looking south-west across the Ullo"i ut facade.
    return {'o': [OUTLINE], 'p': p, 'v': 236, 'g': mark}
