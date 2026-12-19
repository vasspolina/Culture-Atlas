"""Shedhalle, Rote Fabrik, Seestrasse 409, Zürich-Wollishofen (silk-weaving hall of the Henneberg mill, 1892).

The Shedhalle is the low brick hall that stands right on the shore of Lake Zürich, in front of the four-storey red
factory (Seestrasse 407, Carl Arnold Séquin, 1892) and beside the chimney, which stands north of it in the courtyard
and is not part of this building. OpenStreetMap puts the Shedhalle node (Q27490302) inside this hall, and the federal
building register (EGID 9011350) gives 1892, two storeys, 3534 m². Sources: swisstopo's swissBUILDINGS3D 3.0 (2025)
model of this building, roof by roof (ground 407.7 m, roofs 5.1 to 9.8 m above it); the federal solar roof cadastre
(skylight pitch 37 degrees); the SWISSIMAGE aerial; Commons photographs from the lake ("'Rote Fabrik' in
Zürich-Wollishofen, Ansicht vom ZSG-Motorschiff "Wädenswil" 2012-07-30", "Zürich - Wollishofen - Rote Fabrik IMG
1018") and from the promenade. Every height and position below is taken from the swisstopo model, rounded to about
0.1 m; only the walls under each roof are assumed to rise straight from the ground. The OpenStreetMap outline agrees
with that model to within 0.6 m and is kept.

The hall: a main gallery under a flat roof at 6 m with two fields of six glazed ridge lights that run towards the
lake, so their gable ends show above the lakeside wall; a higher strip at 8.5 m along the factory, with one long ridge
light; a 7.3 m block and a 5.1 m block with cross ridge lights on the courtyard side; a 6.3 m strip on the south.
`along` runs on bearing 64, from the factory towards the lake; `out` runs on bearing 154, from the courtyard and the
chimney towards the south end. The lakeside wall is at along = 38.2.
"""


def draw(h):
    s = h.site(64, 47.3434473, 8.5364251)
    part = h.part
    p = []
    # The flat blocks under the roofs, lowest first.
    p.append(part(s.box(9.4, 38.2, -9.8, 8.0), 0, 5.1))         # courtyard side, towards the lake
    p.append(part(s.box(-10.5, 38.2, 7.0, 42.1), 0, 6.0))       # the main gallery
    p.append(part(s.box(-23.3, 38.2, 42.1, 48.0), 0, 6.3))      # the south strip
    p.append(part(s.box(-16.4, 9.4, -9.9, 8.0), 0, 7.3))        # courtyard side, towards the factory
    p.append(part(s.box(-23.3, -16.4, -9.9, 0.9), 0, 7.6))      # the north-west corner
    p.append(part(s.box(-23.3, -10.5, 0.9, 42.1), 0, 8.5))      # the strip along the factory
    p.append(part(s.box(-10.5, -5.4, 4.2, 8.5), 0, 8.5))
    # The gallery's ridge lights: two fields of six, ridges running towards the lake, eaves 6.3 m, ridges 7.45 m.
    for o0, o1 in ((10.45, 13.35), (16.8, 19.7), (22.1, 25.0), (27.55, 30.4), (33.0, 35.85), (38.35, 41.25)):
        for a0, a1 in ((-9.75, 5.95), (8.05, 36.45)):
            p.append(part(s.box(a0, a1, o0, o1), 6.0, 7.45, 1.12, 'gabled'))
    # The long ridge light on the high strip, 33 m long.
    p.append(part(s.box(-21.8, -18.7, 4.0, 36.9), 8.5, 9.65, 1.05, 'gabled'))
    # On the courtyard side: one ridge light across the 7.3 m block, a small lantern, and a gabled roof house.
    p.append(part(s.box(2.3, 4.9, -4.6, 7.5), 7.3, 8.8, 1.26, 'gabled'))
    p.append(part(s.box(-11.5, -9.6, 2.5, 4.3), 7.3, 8.05, 0.7, 'gabled'))
    p.append(part(s.box(8.5, 12.1, 1.7, 6.1), 0, 9.75, 1.45, 'gabled'))
    # Cross ridge lights on the 5.1 m block.
    for a0, a1, top in ((9.2, 10.6, 6.3), (11.9, 15.1, 6.4), (16.1, 18.0, 6.2), (19.9, 22.6, 6.4), (26.5, 29.4, 6.55)):
        o0 = -3.1 if a0 < 11 else -4.0
        o1 = 1.7 if a0 < 11 else 7.9
        p.append(part(s.box(a0, a1, o0, o1), 5.1, top, top - 5.1 - 0.05, 'gabled'))
    # The ground the hall covers, as OpenStreetMap outlines it (way 604908901).
    o = [[8.5364259, 47.3429686], [8.5360936, 47.3434314], [8.5360905, 47.3434357], [8.5363016, 47.3435053],
         [8.5363052, 47.3435003], [8.5363263, 47.3435073], [8.5363454, 47.3435136], [8.5363419, 47.3435185],
         [8.5364803, 47.3435642], [8.536483, 47.3435604], [8.5367442, 47.3436465], [8.5367416, 47.3436502],
         [8.5368227, 47.343677], [8.537158, 47.34321]]
    # Its mark: the lakeside wall with the gable ends of the ridge lights along its top.
    mark = ['.#...#...#.',
            '###.###.###',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    # Seen from the lake, as in the photographs: the camera looks west-south-west at the lakeside wall.
    return {'o': [o + [o[0]]], 'p': p, 'v': 244, 'g': mark}
