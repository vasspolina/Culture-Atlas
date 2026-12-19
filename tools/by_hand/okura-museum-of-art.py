"""Okura Museum of Art (Okura Shukokan), Toranomon, Tokyo (Chuta Ito, 1927; moved about 6 m and set on a new basement
by Taniguchi and Associates, 2019).

Only the 1927 museum hall in the forecourt of The Okura Tokyo is drawn, not the hotel towers. Sources: the views on
Wikimedia Commons ("Okura-Shukokan-01.jpg", the arcaded front; "Hotel Okura Tokyo 190912c1.jpg", the front and north
end seen across the Okura Square pond after the 2019 works; "Okura Shukokan 01.jpg", the south end with its hipped
end), the Japanese Wikipedia article, and the published figures for the 2019 building: two storeys above ground and one
below, building area 459.61 m2. The hall is a long block: a stone ground storey with five round arches, an upper storey
with a loggia of red columns across the middle of the front and solid white walls at the ends, under one big hipped roof
of green copper with upturned corners and ornaments at the ends of the ridge. A small one-storey pavilion with its own
green roof stands against the east half of the north end.

OpenStreetMap's outline (assets/buildings/okura-museum-of-art.json, building=retail, 2 levels, hipped) fits the
photographs: 36 by 15.6 m with the pavilion as a bump at the north-east corner. It traces the roof edge, so the walls
are set 1.2 m inside it (33.6 by 13.2 m, about the published building area). It is kept as the outline. Heights are
estimates scaled from the photographs against that outline: the stone storey 6 m, the eaves 10 m, the ridge 14.8 m, the
ridge ornaments to 16 m, the pavilion's eaves 3.8 m and its roof 6.2 m. OpenStreetMap had one 11.1 m block.

`along` runs north-north-east (bearing 27.4) along the west side from the roof's south-west corner; `out` runs
east-south-east, to the front, which faces the pond and the hotel. The roof edge lies between along 0 and 36 and out 0
and 15.6; the walls between along 1.2 and 34.8 and out 1.2 and 14.4.
"""


def draw(h):
    s = h.site(27.385, 35.666891, 139.74312)
    part = h.part
    p = []
    a0, a1, o0, o1 = 1.2, 34.8, 1.2, 14.4      # the walls
    l0, l1 = 9.8, 28.6                          # the loggia across the front
    # The stone ground storey, and the balcony along the loggia on top of it.
    p.append(part(s.box(a0, a1, o0, o1), 0, 6.0))
    p.append(part(s.box(l0, l1, o1, o1 + 0.5), 5.6, 6.8))
    # The upper storey: solid at both ends, set back 2 m behind the loggia's columns in the middle.
    p.append(part(s.box(a0, l0, o0, o1), 6.0, 10.0))
    p.append(part(s.box(l1, a1, o0, o1), 6.0, 10.0))
    p.append(part(s.box(l0, l1, o0, o1 - 2.0), 6.0, 10.0))
    for i in range(7):
        a = l0 + (l1 - l0) * i / 6
        p.append(part(s.box(a - 0.25, a + 0.25, o1 - 0.5, o1), 6.0, 9.8))
    # The great hipped roof over the whole hall, out to the eaves, with a thin red fascia under it.
    p.append(part(s.box(0, 36.0, 0, 15.6), 9.6, 14.8, 5.2, 'hipped'))
    # The ornaments at the ends of the ridge.
    for a in (10.0, 26.0):
        p.append(part(s.box(a - 0.4, a + 0.4, 7.5, 8.1), 14.0, 16.0))
    # The small pavilion against the north end, under its own hipped roof.
    p.append(part(s.box(a1, 39.6, 7.9, 13.1), 0, 3.8))
    p.append(part(s.box(a1, 40.4, 7.1, 13.9), 3.6, 6.2, 2.6, 'hipped'))
    # The ground it covers: OpenStreetMap's outline, the roof edge with the pavilion's bump.
    o = [s.ring([(0, 0), (36.0, 0), (36.0, 7.1), (40.4, 7.1), (40.4, 13.9), (36.0, 13.8), (36.0, 15.6), (0, 15.6)])]
    # Its mark: the front, the ridge ornaments, the wide roof, the loggia, the stone storey with its arches.
    mark = ['..#.....#..',
            '..#######..',
            '.#########.',
            '###########',
            '.##.#.#.##.',
            '.#########.',
            '.#########.',
            '.#.#.#.#.#.']
    # Seen across the pond from the hotel's forecourt: the camera looks west-north-west at the arcaded front.
    return {'o': o, 'p': p, 'v': 297, 'g': mark}
