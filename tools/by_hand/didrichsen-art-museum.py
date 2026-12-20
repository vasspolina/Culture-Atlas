"""Didrichsen Art Museum, Kuusilahdenkuja 1, Kuusisaari, Helsinki (Viljo Revell: villa 1957-58, exhibition wing 1964,
opened 1965; renovated 2013-14).

Sources: the OpenStreetMap outline of the building (way 31984997, named Didrichsenin taidemuseo) and its entrance
canopy (way 1265814911, building=roof); an Esri aerial view, which matches that outline to within about 2 m and shows
one flat roof over the villa and the block east of the court, a raised square on it and a few round roof lights; and
photographs on Wikimedia Commons ("Didrichsen Art Museum 01-05.JPG", "Didrichsenin taidemuseo.jpg" and "... 2.jpg",
"Didrichsenin museo piha Lehtisaari Helsinki 200924.jpg"). They show the villa at the north side as two glazed
storeys toward the sea park, with red brick piers and a deep white roof fascia, and one storey toward the courtyard,
which lies higher. The court is closed into a U by the long red-brick and board-marked-concrete gallery wing on the
south, which is one storey with small roof domes, lower than the villa's roof. The entrance canopy runs along the
court side of the villa. A pool lies in the court.

No heights are published. Estimates: the villa and east block share one roof at 6.0 m (about 7 m above the sea-side
ground and 4.5 m above the court, as the ground falls to the northwest; the model stands on flat ground), the fascia
0.6 m deep, the raised square 0.8 m above it, the south wing 4.2 m, the canopy at 3 m. The outline and plan are
OpenStreetMap's.

`along` runs northeast (bearing 53) along the villa's sea front; `out` runs southeast, from the sea front (out = -7.3)
across the court to the south wing's outer face (out = 25.9). The pin (along 0, out 0) is on the villa.
"""


def draw(h):
    s = h.site(53)
    part = h.part
    p = []
    # The villa: a sea-side storey under the main floor, the glazing set back a little under the floor above.
    p.append(part(s.ring([(-7.9, -4.1), (1.2, -4.1), (1.2, -6.5), (25.3, -6.5), (25.3, 4.8), (-7.7, 4.7)]), 0, 3.0))
    p.append(part(s.ring([(-7.9, -4.9), (1.2, -4.9), (1.2, -7.3), (25.3, -7.3), (25.3, 4.8), (-7.7, 4.7)]), 3.0, 5.4))
    # The block east of the court, under the same roof.
    p.append(part(s.ring([(14.3, 4.8), (25.3, 4.8), (25.3, 2.4), (28.0, 2.4), (28.0, 20.0), (14.3, 20.0)]), 0, 5.4))
    # The white fascia: one roof slab over both, standing a little proud of the walls.
    p.append(part(s.ring([(-8.3, -5.3), (0.8, -5.3), (0.8, -7.7), (25.7, -7.7), (25.7, 2.0), (28.4, 2.0), (28.4, 20.4),
                          (13.9, 20.4), (13.9, 5.1), (-8.1, 5.1)]), 5.4, 6.0))
    # The raised square on the roof, and the round roof lights over the galleries east of the court.
    p.append(part(s.box(18.0, 22.6, -0.7, 3.8), 6.0, 6.8))
    for a, o in ((21.7, 8.5), (19.4, 10.8), (22.4, 13.7)):
        p.append(part(s.circle(a, o, 0.7, 12), 6.0, 6.4, 0.4, 'dome'))
    # The south gallery wing of 1964, one storey of brick and concrete, with small domes along its roof.
    p.append(part(s.ring([(-1.8, 18.5), (14.3, 18.4), (14.3, 20.0), (24.1, 20.0), (24.1, 25.9), (-1.8, 25.9)]), 0, 4.2))
    for a in (2.0, 7.5, 13.0, 18.5):
        p.append(part(s.circle(a, 22.2, 0.8, 12), 4.2, 4.7, 0.5, 'dome'))
    # The entrance canopy along the court side of the villa and the east block.
    p.append(part(s.ring([(-7.7, 4.7), (14.3, 4.8), (14.6, 18.4), (13.6, 18.4), (13.5, 6.3), (-7.7, 6.2)]), 2.7, 3.0))
    # The ground the building covers, as OpenStreetMap outlines it.
    o = [[24.8560627, 60.1852681], [24.8561936, 60.1853173], [24.8561672, 60.1853346], [24.8565154, 60.1854654],
         [24.8566218, 60.1853954], [24.8566598, 60.1854097], [24.8568508, 60.1852839], [24.8567948, 60.1852629],
         [24.8568504, 60.1852263], [24.8568589, 60.1852207], [24.856485, 60.1850803], [24.8564046, 60.1851332],
         [24.856426, 60.1851413], [24.8566278, 60.1852179], [24.8566407, 60.185223], [24.8564981, 60.1853132],
         [24.8564901, 60.1853182], [24.8563351, 60.1852612], [24.8561708, 60.1852007], [24.8560627, 60.1852681]]
    # Its mark: the villa's sea front, two glazed storeys between brick piers under the deep white roof.
    mark = ['###########',
            '###########',
            '.#..#..#..#',
            '.#..#..#..#',
            '.##########',
            '..#..#..#.#',
            '..#..#..#.#',
            '###########']
    # Seen from the sea park, as in the photographs: the camera looks southeast at the villa's two storeys.
    return {'o': [o], 'p': p, 'v': 143, 'g': mark}
