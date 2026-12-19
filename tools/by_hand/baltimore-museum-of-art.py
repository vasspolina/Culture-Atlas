"""Baltimore Museum of Art, 10 Art Museum Drive, Baltimore (John Russell Pope, 1927 to 1929, addition 1933; wings by
Wrenn, Lewis and Jencks 1950 to 1957; East Wing and Zamoiski entrance 1982 and the Contemporary Wing 1994 by Bower,
Lewis and Thrower).

No mapped file: the outline is OpenStreetMap's way 114709357 ("Baltimore Museum of Art", wikidata Q377579), read from
the OSM API; it matches the Esri aerial closely and is kept as it is. The parts are laid out on that outline and on the
aerial (Esri World Imagery, zoom 19, turned to the building's axes): Pope's front range on Art Museum Drive with the
six-column Ionic portico and pediment at its middle, the long hall behind it and, either side, two galleries under
pyramidal skylights; behind it the main block round the open sculpture court; the back range of the 1950s wings on the
campus side; the block and the 1982 East Wing to the north-east; and the 1994 Contemporary Wing, set at an angle on the
south-west, with its raised middle and round stair drum. Photographs on Wikimedia Commons: the portico from the steps
and from the south-west (Eli Pousson 2018, "Baltimoremuseumofart.jpg", the BMA press view), the front from Art Museum
Drive (Pousson 2019, "1baltomuseum.jpg") and the north-east end of the front range with its four columns in antis
("Baltimore Museum of Art entrance.jpg"). No heights are published; all are estimates from those photographs, above the
level of Art Museum Drive: the portico on a 3 m podium, columns to 13.5 m, pediment to 19 m; the front range 15 m;
the main block 17.5 m (it shows above the front range in the photographs); the back range 15.5 m; the East Wing 13 m;
the Contemporary Wing 13 m with its middle 16 m (35,000 sq ft on three floors, Christian Science Monitor 1994). The
ground rises behind, towards the Homewood campus, so the back walls stand lower than this from the north. Plan sizes
are from the outline and the aerial. `along` runs north-east, parallel to Art Museum Drive; `out` runs south-east,
towards the street and Wyman Park Dell: the front range lies between out = 13.8 and 43.9, the portico's columns at
out = 50.5; the axis of the portico is along = -1.0. The pin stands in the sculpture court.
"""


def draw(h):
    s = h.site(45.75, 39.32582, -76.61972)
    part = h.part
    p = []
    ax = -1.05                                   # the portico's axis
    # Pope's front range on Art Museum Drive, either side of the hall (with its small bays at the ends).
    p.append(part(s.ring([(-30.8, 13.8), (-7.5, 13.8), (-7.5, 46.1), (-17.0, 46.1), (-17.0, 43.9), (-30.8, 43.9),
                          (-30.8, 36.6), (-33.6, 36.6), (-33.6, 21.2), (-30.8, 21.2)]), 0, 15.0))
    p.append(part(s.ring([(5.4, 13.8), (28.4, 13.8), (28.4, 21.0), (31.0, 21.0), (31.0, 35.8), (28.7, 35.8),
                          (28.7, 43.9), (15.6, 43.9), (15.6, 46.1), (5.4, 46.1)]), 0, 15.0))
    # The pyramidal skylights over the two galleries either side of the hall.
    for a0, a1 in ((-19.5, -10.0), (10.0, 19.5)):
        p.append(part(s.box(a0, a1, 23.5, 33.5), 15.0, 17.5, 2.5, 'pyramidal'))
    # The hall behind the portico, its attic standing as high as the pediment.
    p.append(part(s.box(-7.5, 5.4, 13.8, 46.1), 0, 18.5))
    # The portico: podium, six Ionic columns, entablature, and the pediment, its ridge running out to the street.
    p.append(part(s.box(-9.4, 7.3, 46.1, 51.5), 0, 3.0))
    for i in range(6):
        p.append(part(s.circle(ax - 7.15 + 2.86 * i, 50.5, 0.6, 12), 3.0, 13.5))
    p.append(part(s.box(-9.4, 7.3, 46.1, 51.5), 13.5, 15.5))
    q = part(s.box(-9.4, 7.3, 44.0, 51.5), 15.5, 19.0, 3.5, 'gabled')
    q[6] = 1
    p.append(q)
    # The main block round the sculpture court (open between along -8.5 and 8, out -7 and 8.5).
    p.append(part(s.box(-46.2, -14.0, -14.0, 13.8), 0, 17.5))
    p.append(part(s.box(-14.0, 12.5, -14.0, -7.0), 0, 17.5))
    p.append(part(s.box(-14.0, 12.5, 8.5, 13.8), 0, 17.5))
    p.append(part(s.box(-14.0, -8.5, -7.0, 8.5), 0, 17.5))
    p.append(part(s.box(8.0, 12.5, -7.0, 8.5), 0, 17.5))
    p.append(part(s.box(12.5, 44.4, -14.0, 13.1), 0, 17.5))
    # The back range on the campus side (the 1950s wings), with its long skylights.
    p.append(part(s.ring([(-46.2, -30.5), (-24.2, -30.5), (-24.2, -32.0), (-13.4, -32.0), (-13.4, -30.0),
                          (12.5, -30.0), (12.5, -27.4), (44.4, -27.5), (44.4, -14.0), (-46.2, -14.0)]), 0, 15.5))
    p.append(part(s.box(-11.5, 11.0, -27.0, -22.5), 15.5, 17.0, 1.5, 'gabled'))
    p.append(part(s.box(15.0, 43.0, -26.0, -23.0), 15.5, 17.0, 1.5, 'gabled'))
    # The block between the main block and the East Wing, and the 1982 East Wing with the Zamoiski entrance.
    p.append(part(s.box(44.4, 57.6, -27.5, 13.1), 0, 16.0))
    p.append(part(s.ring([(57.6, -16.5), (79.6, -16.4), (79.5, 13.2), (57.6, 13.1)]), 0, 13.0))
    # The 1994 Contemporary Wing on the south-west, set square to Charles Street: its lower ring, the raised middle
    # and the round stair drum on its east side.
    w = h.site(75.7, 39.32582, -76.61972)
    p.append(part(w.ring([(-49.5, 50.5), (-74.1, 50.5), (-74.1, 3.1), (-51.6, 3.1), (-55.3, -3.4), (-46.0, -1.0),
                          (-42.7, 6.0), (-42.7, 41.9), (-49.5, 41.9)]), 0, 13.0))
    p.append(part(w.box(-58.0, -42.7, 10.0, 42.0), 0, 16.0))
    p.append(part(w.circle(-44.7, 25.6, 5.0, 24), 0, 17.0))
    # Its mark: the portico, six columns under the pediment.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    # Seen from Art Museum Drive, looking north-west at the portico.
    # The ground it covers: OpenStreetMap's outline.
    return {'o': [OUTLINE], 'p': p, 'v': 316, 'g': mark}



# OpenStreetMap way 114709357, [lon, lat], as read from the OSM API.
OUTLINE = [[-76.6201326, 39.3252706], [-76.6203252, 39.3252326], [-76.6204089, 39.3252161], [-76.6204534, 39.325351],
            [-76.6204997, 39.3254914], [-76.6205451, 39.3256287], [-76.6204614, 39.3256453],
            [-76.620377, 39.3256619], [-76.6202917, 39.3256788], [-76.6203516, 39.3257267],
            [-76.6202883, 39.3257743], [-76.6201686, 39.3258643], [-76.6201809, 39.3258741],
            [-76.620091, 39.3259418], [-76.6200751, 39.3259291], [-76.6198888, 39.3260694],
            [-76.6198596, 39.3260914], [-76.6198385, 39.3260746], [-76.6194606, 39.3263599],
            [-76.6193713, 39.3262891], [-76.6193481, 39.3263065], [-76.6191911, 39.3264243],
            [-76.6191465, 39.3263887], [-76.6190007, 39.3262726], [-76.6189925, 39.3262661],
            [-76.6189617, 39.3262416], [-76.618952, 39.3262338], [-76.6189546, 39.3262319],
            [-76.6191348, 39.3260965], [-76.6192444, 39.3260141], [-76.6193129, 39.3259625],
            [-76.6193778, 39.3259137], [-76.6193726, 39.3259096], [-76.6193535, 39.3258944],
            [-76.6193139, 39.325863], [-76.6192984, 39.3258747], [-76.6192821, 39.3258618],
            [-76.6192761, 39.3258663], [-76.6192668, 39.3258589], [-76.6192346, 39.3258334],
            [-76.6191963, 39.325803], [-76.6191931, 39.3258004], [-76.6191991, 39.3257959],
            [-76.6191779, 39.3257791], [-76.6191913, 39.325769], [-76.6191313, 39.3257215],
            [-76.6191259, 39.3257172], [-76.6192001, 39.3256612], [-76.6192348, 39.3256349],
            [-76.6192303, 39.3256314], [-76.6192174, 39.3256211], [-76.6192344, 39.3256084],
            [-76.6192857, 39.3255696], [-76.619264, 39.3255517], [-76.6192423, 39.3255344], [-76.6193094, 39.325484],
            [-76.6193812, 39.32543], [-76.6194034, 39.3254476], [-76.6194244, 39.3254649], [-76.6194882, 39.3254167],
            [-76.6195055, 39.3254304], [-76.6195117, 39.3254257], [-76.6195636, 39.3253867],
            [-76.6196201, 39.3253442], [-76.6196792, 39.3253914], [-76.6196968, 39.3253782],
            [-76.6197145, 39.3253924], [-76.6197202, 39.3253881], [-76.6197379, 39.3254022],
            [-76.6197996, 39.3254514], [-76.6198117, 39.325461], [-76.619801, 39.3254691], [-76.6198168, 39.3254816],
            [-76.6198045, 39.3254909], [-76.6198447, 39.3255228], [-76.6198643, 39.3255383],
            [-76.6199292, 39.3254893], [-76.6199928, 39.3254413], [-76.620002, 39.3254486],
            [-76.6200154, 39.3254383], [-76.6201006, 39.3254212], [-76.6200973, 39.3254113],
            [-76.620095, 39.3254044], [-76.6200853, 39.3253753], [-76.6200804, 39.3253603],
            [-76.6201572, 39.3253451], [-76.6201326, 39.3252706]]
