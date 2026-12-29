"""Rijksmuseum van Oudheden (National Museum of Antiquities), Rapenburg 28, Leiden: the long brick front with its hipped
slate roof and dormers on the Rapenburg canal, the wings behind it round the covered court, and the southern block
round the hall with the glazed roof. Only the museum; the houses to the north of it are not part of it.

Sources: OpenStreetMap way 272492526 (building=museum, BAG pand 0546100000042566), kept as the outline; the 3DBAG
model of the same pand (api.3dbag.nl, LoD 2.2 from the national laser survey), from which every roof height and the
plan of the roofs are taken, above its ground level of 0.50 m NAP; the PDOK aerial photograph (orthophoto, from
above: the grey zinc roofs, the dark flat roof over the covered court with a glass strip round it, the half-glazed
pyramid in the south block); a photograph of the Rapenburg front from the west (whichmuseum.co.uk: two storeys, a
hipped roof, dormers spaced evenly along it, a portal in the middle). No photograph of the south or east side was seen.

Measured: the plan, eaves 11.7 m and ridge 15.7 m on the Rapenburg, 11.4 / 15.6 m at the back, 10.7 / 14.4 m on the
south block, the flat court roof 12.9 m, the pyramid 17.5 m, the block between them (19.0 m, plant or stage tower).
Estimates: the size of the dormers; three stand where the survey shows them, the other two follow the photograph.
Small stair and lift heads are left out.

`along` runs north-north-west (bearing 348) with the Rapenburg front, from the record's pin (52.158333, 4.485833);
`out` runs square to it, to the east-north-east. The front is at out -18; the building runs from along -24 to 40.
"""

OUTLINE = [(-12.9, -17.9), (6.4, -17.8), (40.6, -17.7), (39.7, 0.3), (40.1, 0.3), (38.8, 21.6), (38.4, 24.5),
           (38.0, 30.9), (2.6, 31.9), (-23.7, 32.6), (-16.5, -1.3)]


def draw(h):
    s = h.site(348, 52.158333, 4.485833)
    p = []

    def flat(pts, base, top):
        p.append(h.part(s.ring(pts), base, top))

    def slope(pts, base, top, roof, down):
        # a leaning roof; `down` is the bearing it falls towards, in the frame (0 = along, 90 = out)
        p.append([[s.ring(pts)], base, top, roof, 'skillion', (348 + down) % 360, 0])

    north = [(7.5, -17.9), (40.6, -17.7), (39.7, 0.3), (40.1, 0.3), (38.8, 21.6), (38.4, 24.5), (38.0, 30.9), (2.6, 31.9), (5, 5)]
    south = [(-12.9, -17.9), (7.5, -17.9), (5, 5), (2.6, 31.9), (-23.7, 32.6), (-16.5, -1.3)]
    flat(north, 0, 11.4)
    flat(south, 0, 10.7)
    # The Rapenburg wing: slate roof hipped at the south end, over a flat zinc top.
    slope([(7.5, -17.9), (40.5, -17.8), (38.0, -15.4), (10.2, -15.4)], 11.4, 15.7, 4.0, 270)
    flat([(10.2, -15.4), (38.0, -15.4), (40.4, -14.0), (39.9, 0.3), (39.0, 19.9), (36.2, 24.5), (31.2, 24.5), (33.4, -12.0),
          (10.4, -12.0)], 11.4, 15.7)
    for a in (11.4, 17.1, 23.4, 29.3, 35.0):
        p.append(h.part(s.box(a - 1.0, a + 1.0, -17.2, -14.9), 12.0, 14.6))
    # The wing at the back, hipped at its north end.
    slope([(2.6, 31.9), (37.4, 30.9), (34.1, 27.2), (6.6, 27.8)], 11.4, 15.6, 4.2, 90)
    slope([(38.4, 24.5), (38.0, 30.9), (34.1, 27.2), (36.2, 24.5)], 11.4, 15.5, 4.1, 0)
    flat([(6.6, 27.8), (34.1, 27.2), (36.2, 24.5), (31.2, 24.5), (31.2, 18.2), (9.4, 18.2), (8.0, 25.3)], 11.4, 15.5)
    # The strip on the west side of the court, and the covered court: a flat dark roof with a glass strip round it.
    flat([(10.4, -12.0), (33.4, -12.0), (33.2, -10.7), (13.6, -10.7), (12.8, 1.5), (11.2, 1.5)], 11.4, 14.2)
    flat([(13.6, -10.7), (31.3, -10.7), (29.6, 17.0), (11.1, 17.0), (12.8, 1.5)], 11.4, 12.9)
    slope([(33.4, -12.0), (31.2, 18.2), (29.5, 17.0), (31.3, -10.7)], 11.4, 14.0, 0.8, 184)
    flat([(9.4, 18.2), (31.2, 18.2), (29.5, 17.0), (11.1, 17.0)], 11.4, 13.7)
    # The tall block between the court and the south hall.
    flat([(4.6, -0.2), (11.4, -1.0), (11.2, 2.6), (9.2, 19.3), (3.2, 18.4), (3.7, 9.0)], 10.7, 19.0)
    flat([(5.4, -12.5), (9.5, -15.0), (10.4, -12.8), (9.6, -5.3), (10.8, -1.1), (5.3, -0.2)], 10.7, 16.2)
    flat([(3.2, 18.6), (9.2, 19.3), (8.0, 25.3), (5.0, 24.4)], 10.7, 16.4)
    # The south block: slate slopes on three sides, a flat rim, the hall's half-glazed pyramid.
    slope([(-12.9, -17.9), (7.5, -17.9), (8.3, -14.7), (-10.4, -14.7)], 10.7, 14.4, 3.7, 270)
    slope([(-23.7, 32.6), (-12.9, -17.9), (-10.4, -14.7), (-19.8, 29.4)], 10.7, 14.4, 3.7, 192.1)
    slope([(2.6, 31.9), (-23.7, 32.6), (-19.8, 29.4), (1.6, 28.6)], 10.7, 14.4, 3.7, 90)
    flat([(-10.4, -14.7), (8.3, -14.7), (5.3, -5.0), (3.2, 18.4), (1.6, 28.6), (-19.8, 29.4)], 10.7, 14.4)
    slope([(-9.3, -4.5), (-14.4, 28.2), (0.2, 22.0), (0.6, 9.5)], 14.4, 17.5, 2.5, 188.9)
    slope([(-9.3, -4.5), (0.6, 9.5), (5.3, -5.0)], 14.4, 17.5, 2.5, 270)
    slope([(-14.4, 28.2), (0.2, 22.0), (2.2, 27.2)], 14.4, 17.5, 2.5, 90)
    slope([(0.6, 9.5), (0.2, 22.0), (2.2, 27.2), (3.4, 18.4), (3.7, 9.0), (5.3, -5.0)], 14.4, 17.5, 2.5, 2)
    return {
        'o': [s.ring(OUTLINE)],
        'p': p,
        'v': 88,   # looking east: the Rapenburg front, a little from its south end
        'g': [
            '...........',
            '..#######..',
            '.#.#.#.#.#.',
            '###########',
            '#.........#',
            '#.#.#.#.#.#',
            '#.........#',
            '###########',
            '#.#.###.#.#',
            '#...###...#',
            '###########',
        ],
    }
