"""Museum of the National Center of Afro-American Artists, 300 Walnut Avenue, Roxbury: "Abbotsford", the Roxbury
puddingstone villa built for Aaron Davis Williams Jr. in 1872 (Alden Frink), the museum since 1980. Two tall storeys
under a mansard roof with a raised middle stage, a steep-roofed entrance tower on the south front with a canted bay
beside it, a two-storey service wing at the west and a stone porch on the east side.

The outline is OpenStreetMap's (way 29738317, which names the museum), set to the USGS laser scan it is about 1 m
off. Heights are measured from that scan, above the ground at the house: cornice about 11.5 m, the mansard's deck
15.2 m, the middle stage 18.2 m, the tower's point about 21 m (the scan's highest returns there reach 22.4 m, with a
finial), west wing 7.2 m, front bay 7 m, east porch 3.8 m. Photographs that show the house with the sculpture
"Eternal Presence" on its lawn, and the museum's own page, give the front: tower left of the middle, bay to its right.
`along` runs east-south-east with the south front (bearing 109.2), `out` runs south-south-west, out of the front.
"""


def draw(h):
    s = h.site(109.2)
    part, box = h.part, s.box
    body = [(-13.5, -10), (10.5, -10), (10.5, 9.5), (-10.3, 9.5), (-10.3, 0), (-13.5, 0)]
    p = [part(s.ring(body), 0, 15.2, 3.7, 'mansard'),
         part(box(-4.5, 5.5, -7.5, 1.5), 15.2, 18.2, 3.0, 'mansard'),
         part(box(-3.6, 1.2, 4.0, 10.0), 0, 21.0, 8.5, 'pyramidal'),       # the entrance tower
         part(box(1.5, 5.5, 9.5, 11.3), 0, 7.0),                          # the canted bay beside it
         part(box(-13.5, -10.3, 0, 9.0), 0, 7.2),                         # the west wing
         part(box(10.5, 14.5, -7.5, -3.5), 0, 3.8)]                       # the east porch
    o = s.ring([(-13.5, -10), (10.5, -10), (10.5, -7.5), (14.5, -7.5), (14.5, -3.5), (10.5, -3.5), (10.5, 9.5), (5.5, 9.5),
                (5.5, 11.3), (1.5, 11.3), (1.2, 10.0), (-3.6, 10.0), (-3.6, 9.5), (-10.3, 9.5), (-10.3, 9.0), (-13.5, 9.0)])
    mark = ['...#.......',
            '..###......',
            '..###......',
            '.#####.....',
            '.#####.###.',
            '.##########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###.#######']
    return {'o': [o], 'p': p, 'v': 345, 'g': mark}
