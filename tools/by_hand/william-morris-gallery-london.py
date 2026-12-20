"""William Morris Gallery, Water House, Lloyd Park, Forest Road, Walthamstow (house c.1762; new wing by Pringle
Richards Sharratt, 2012).

Sources: the Grade II* listing (Historic England 1065620): three storeys, nine windows, the outer bays in full-height
semicircular bows of three windows, a central timber porch with Corinthian columns, stock brick, a hipped slate roof
behind a parapet with a stucco cornice. Photographs on Wikimedia Commons: the front from Forest Road
("20231231_London_Walthamstow_09b.jpg") and the garden side from Lloyd Park ("William_Morris_Gallery-002.JPG"), which
shows the 2012 wing on the east (brick, a glazed hipped roof, the tea room's balcony) and the older single-storey
west wing with a hipped slate roof. Plan positions are OpenStreetMap's (way 181770911 and its parts 472894496-8): the
house 18 m by 15 m, the two bows 6.2 m across and 2.7 m deep, the east wing 11.6 m by 16.5 m, the west wing 8 to 10 m
by 15 m. Heights are estimates from the photographs and storey counts: parapet 12.6 m, roof ridge about 15.4 m,
chimneys 16.8 m, west wing parapet 4.6 m, east wing 5.2 m with its glass roof to 7.2 m. No height is published.

`along` runs along the front from the house's south-west corner eastward (bearing 79); `out` runs to the right of it,
towards Forest Road: the front wall is at out = 0, the house reaches back to out = -15, the bows stand out to +2.7.
"""


def draw(h):
    s = h.site(79, 51.5912083, -0.0204109)
    part = h.part
    p = []
    # The house: a three-storey block to the parapet, its hipped slate roof set behind it, three chimney stacks.
    p.append(part(s.box(0, 18.0, -15.0, 0), 0, 12.6))
    p.append(part(s.box(0.5, 17.5, -14.5, -0.5), 12.6, 15.4, 2.8, 'hipped'))
    for a, o in ((1.2, -7.5), (8.0, -2.0), (16.8, -7.5)):
        p.append(part(s.box(a - 0.6, a + 0.6, o - 0.9, o + 0.9), 12.6, 16.8))
    # The two full-height bows on the front, to the parapet.
    for a in (3.1, 14.9):
        p.append(part(s.circle(a, -0.4, 3.1, 24), 0, 12.6))
    # The porch between them.
    p.append(part(s.box(7.8, 10.3, 0, 1.8), 0, 3.6))
    # The west wing: one storey behind a parapet, a low hipped slate roof.
    west = s.ring([(0, 0), (-8.1, 0), (-8.1, -8.0), (-10.3, -8.0), (-10.3, -15.0), (0, -15.0)])
    p.append(part(west, 0, 4.6))
    p.append(part(s.box(-9.9, -0.3, -14.6, -8.4), 4.6, 6.6, 2.0, 'hipped'))
    p.append(part(s.box(-7.7, -0.3, -8.4, -0.4), 4.6, 6.2, 1.6, 'hipped'))
    # The 2012 wing on the east: brick, a glazed hipped roof.
    east = s.ring([(18.1, 0), (17.9, -16.4), (29.6, -16.5), (29.7, -0.1)])
    p.append(part(east, 0, 5.2))
    p.append(part(s.box(18.5, 29.3, -16.1, -0.4), 5.2, 7.2, 2.0, 'hipped'))
    # The ground it covers, as OpenStreetMap outlines it (way 181770911).
    o = [[-0.0203227, 51.5912189], [-0.0203257, 51.5912062], [-0.0203364, 51.5911964], [-0.0203526, 51.5911902],
         [-0.0203715, 51.5911886], [-0.0203898, 51.5911919], [-0.0204044, 51.5911996], [-0.0204109, 51.5912083],
         [-0.0205254, 51.5911942], [-0.0205315, 51.5912133], [-0.020548, 51.591265], [-0.0205793, 51.5912611],
         [-0.020599, 51.5913227], [-0.0205548, 51.5913282], [-0.0204533, 51.5913407], [-0.0201978, 51.591372],
         [-0.0202015, 51.5913833], [-0.0200368, 51.5914042], [-0.0199893, 51.5912603], [-0.0201541, 51.5912393],
         [-0.0201594, 51.5912258], [-0.0201702, 51.591216], [-0.0201864, 51.5912098], [-0.0202053, 51.5912082],
         [-0.0202236, 51.5912115], [-0.0202381, 51.5912192], [-0.0202453, 51.5912284], [-0.020268, 51.5912256],
         [-0.0202877, 51.5912232], [-0.0203061, 51.5912209], [-0.0203227, 51.5912189]]
    # Its mark: the front, three storeys with the rounded bows at the corners, the low wing to the left, the door.
    mark = ['....#...#..',
            '...#######.',
            '..#########',
            '..#.#.#.#.#',
            '..#########',
            '..#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Forest Road: the front faces south-south-east, so the camera looks north-north-west.
    return {'o': [o], 'p': p, 'v': 349, 'g': mark}
