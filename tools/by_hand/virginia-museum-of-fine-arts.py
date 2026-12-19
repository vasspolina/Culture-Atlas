"""Virginia Museum of Fine Arts, 200 N Arthur Ashe Boulevard, Richmond (Peebles and Ferguson, 1936; South Wing,
Baskervill & Son, 1970; West Wing, Hardy Holzman Pfeiffer, 1985; McGlothlin Wing, Rick Mather with SMBW, 2010).

OpenStreetMap outlines the whole complex as one block (way 146689449, three levels, no heights); the outline matches
the aerial view (Esri World Imagery) and is kept as `o`. The parts are traced on that aerial view and stood up from
photographs on Wikimedia Commons: the 1936 front with its pedimented stone centre ("Virginia Museum of Fine Arts
(historic entrance).JPG"), a 1952 aerial of the square 1936 block with its roof lanterns ("Virginia Museum of Fine
Arts 1952.jpg"), the McGlothlin Wing from the sculpture garden with its glass stair tower and the banded stone West
Wing beyond ("Virginia Museum of Fine Arts (5393974101).jpg", "(5393974361).jpg") and its north face from the garden
bridge ("Virginia Museum of Fine Arts - entrance Fall2010.JPG"). Published: the dates and architects, the McGlothlin
Wing's 165,000 sq ft and its three-storey Cochrane Atrium with a 40-foot glass wall to the east (Wikipedia). Every
height is estimated from storeys in the photographs: the 1936 cornice 14 m and pediment 18 m, the McGlothlin stone body
15 m and its four-storey west range and upper box 21 m, the stair tower 25 m, the West Wing 18 m on a 5 m terrace,
the South Wing 17 m. `along` runs north-north-east up the Boulevard (bearing 24); `out` runs east-south-east towards
it; the origin is the record's pin, which lies on the building, where the West Wing meets the older galleries.
The McGlothlin Wing is the north end (along 17.5 to 79), the 1936 building faces the Boulevard at out 52 to 54
between along -50 and -8.
"""


def draw(h):
    s = h.site(24.0, 37.55606, -77.4749)
    part = h.part
    box = s.box
    p = []
    # McGlothlin Wing (2010): the stone body, the four-storey west range on the garden, the upper box, the stair tower.
    p.append(part(box(20, 69, -49, 37), 0, 15.0))
    p.append(part(box(20, 79, -49, -27), 0, 21.0))
    p.append(part(box(30, 64, -27, 35), 15.0, 21.0))
    p.append(part(box(71, 79, -27, -20), 0, 25.0))
    p.append(part(box(69, 71.5, -20, 20), 0, 10.0))
    # The Cochrane Atrium, glass-roofed, between the new wing and the old galleries, open to the Boulevard.
    p.append(part(box(17.5, 30, -27, 37), 0, 16.0))
    # West Wing (1985): banded limestone, its terrace on the lawn with two glazed corner pavilions, a raised clerestory.
    p.append(part(box(-15, 17.5, -41, 0), 0, 18.0))
    p.append(part(box(-75, -15, -25, 0), 0, 18.0))
    p.append(part(box(-62, -15, -41, -25), 0, 5.0))
    for a0, a1 in ((-10, -1), (-50, -41)):
        p.append(part(box(a0, a1, -41, -35), 5.0, 14.0, 2.0, 'pyramidal'))
    p.append(part(box(-40, -5, -24, -2), 18.0, 20.5))
    # The galleries between the West Wing and the 1936 building.
    p.append(part(box(-50, 17.5, 0, 14), 0, 15.0))
    # South Wing (1970) on Grove Avenue, taller than the 1936 block beside it.
    p.append(part(box(-77, -50, 0, 52), 0, 17.0))
    # The 1936 building: brick on a stone base to a 14 m cornice, the stone centre with its pediment to the Boulevard.
    p.append(part(box(-50, -8, 14, 52), 0, 14.0))
    p.append(part(box(-34, -23, 40, 54), 0, 18.0, 4.0, 'gabled'))
    # Its roof lanterns, two rows of three, as in the 1952 aerial.
    for a0, a1 in ((-19, -14), (-41, -35)):
        for o0, o1 in ((16, 21), (25, 30), (34, 39)):
            p.append(part(box(a0, a1, o0, o1), 14.0, 15.8, 1.0, 'hipped'))
    # North of it, the lower galleries round a court (1954 onward).
    p.append(part(box(-8, 10, 14, 52), 0, 13.0))
    p.append(part(box(10, 17.5, 14, 45), 0, 13.0))
    # The ground the complex covers, as OpenStreetMap outlines it.
    outline = [(-54.6, -58.2), (-9.7, -78.1), (-10.9, -80.8), (-1.0, -85.2), (0.1, -82.8), (13.2, -88.6), (16.7, -80.7),
               (21.7, -82.9), (37.0, -48.5), (52.9, -12.7), (45.5, -9.4), (48.9, -1.7), (41.8, 1.4), (50.8, 21.5),
               (48.5, 22.5), (55.6, 38.3), (54.5, 38.8), (58.5, 47.6), (59.0, 48.8), (56.3, 50.0), (45.9, 54.6),
               (45.3, 53.2), (43.8, 49.7), (7.7, 65.8), (12.4, 76.7), (13.8, 79.6), (11.8, 80.5), (10.3, 81.2),
               (9.0, 81.8), (7.4, 82.5), (6.1, 79.5), (4.6, 76.1), (-4.1, 80.0), (-16.2, 85.3), (-38.1, 36.1),
               (-30.0, 32.5), (-30.4, 31.6), (-31.2, 30.5), (-49.3, -10.8), (-60.2, -35.6), (-61.8, -39.5),
               (-48.7, -45.1)]
    o = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in outline]
    # Its mark: the 1936 front, the pedimented stone centre between brick wings on a stone base.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '###########',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Boulevard, looking west-north-west at the 1936 front and the McGlothlin Wing beyond it.
    return {'o': [o + [o[0]]], 'p': p, 'v': 294, 'g': mark}
