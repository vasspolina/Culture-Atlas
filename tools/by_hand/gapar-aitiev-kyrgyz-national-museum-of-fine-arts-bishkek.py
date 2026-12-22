"""Gapar Aitiev Kyrgyz National Museum of Fine Arts, Abdrakhmanov Street 196, Bishkek (Shailo Djekshenbaev, 1974).

A square block of about 78 by 75 m: four two-storey wings under low hipped metal roofs around a court. The west half
of the court is filled by two square top-lit exhibition halls under flat tarred roofs, joined by a hipped block and
low links. The east half of the court is open. The front faces east onto Abdrakhmanov Street across a paved
forecourt. It is a marble-clad entrance block, wider at the foot than at the top, with a deep loggia over the doors
and a flat cantilevered concrete slab as its roof. The rendered wings on either side have ribbon windows on the
ground floor and blank walls above.

Sources: OpenStreetMap relation 2348664 "Музей изобразительных искусств имени Гапара Айтиева" (outline 78 by 75 m,
the open court as an inner ring, building:levels 3, no heights). The Esri World Imagery aerial matches that outline
and shows the wings, halls, links and court used here, and the four small boxes standing above the wings' roofs.
Photographs seen: Wikimedia Commons "National Museum of Fine Arts Gapar Aitiev.jpg" and "Entrance of National Museum
of Fine Arts Gapar Aitiev.jpg" (the east front, head on), "National Museum of Fine Arts Gapar Aitiev, 2024-09-11.jpg"
(the entrance block close up) and "...Aitiev 1.jpg" (a top-lit hall inside). Published: the date and the architect.
Estimated from the photographs, scaled from the doors at about 2.6 m: the wings reach about 10 m to the eaves, the
marble block 12.5 m and the slab about 14 m. The heights of the halls (12 m) and their links are guesses from the
aerial, since no photograph shows them. The entrance's place on the east front, centred on the forecourt, is read
from the aerial; the slab is hard to tell from the wing roof there.

Frame: h.site(1.76) at the outline's south-west corner: `along` runs north up the east front, `out` runs east, in
metres.
"""

SW = (42.8783876, 74.610398)


def draw(h):
    s = h.site(1.76, *SW)
    P = h.part
    o = [[[74.610398, 42.8783876], [74.611351, 42.8783662], [74.6113792, 42.8790391], [74.6104262, 42.8790606],
          [74.610398, 42.8783876]]]   # OpenStreetMap's outline
    L, W = 75.0, 78.0
    p = []
    wing = (10.0, 1.6)   # eaves, roof height
    # wings: south, north, west, east (west and east run between the south and north wings)
    for a0, a1, o0, o1 in [(0, 16.4, 0, W), (58.2, L, 0, W), (16.4, 58.2, 0, 14.1), (16.4, 58.2, 60.7, W)]:
        p.append(P(s.box(a0, a1, o0, o1), 0, wing[0] + wing[1], wing[1], 'hipped'))
    # the two square top-lit halls in the court's west half, flat tarred roofs
    p.append(P(s.box(41.1, 58.2, 14.1, 35.8), 0, 12.0))
    p.append(P(s.box(16.4, 33.9, 14.1, 35.8), 0, 12.0))
    # the hipped block between them and the low links along the open court
    p.append(P(s.box(28.8, 45.8, 31.0, 46.0), 0, 11.5, 2.0, 'hipped'))
    p.append(P(s.box(33.9, 41.1, 14.1, 31.0), 0, 9.0))
    p.append(P(s.box(16.4, 28.8, 35.8, 44.4), 0, 7.0))
    p.append(P(s.box(45.8, 58.2, 35.8, 44.4), 0, 7.0))
    # the four small boxes above the wing roofs (stair or plant rooms), from the aerial
    for a0, a1, o0, o1 in [(56.5, 62.0, 70.4, 79.5), (2.0, 9.0, 59.0, 64.5), (11.0, 17.5, 0.0, 7.5), (67.0, L, 13.5, 19.5)]:
        p.append(P(s.box(a0, a1, o0, o1), 0, 12.0))
    # the entrance block on the east front: marble, flared at the foot, a cantilevered slab on top
    p.append(P(s.box(22.0, 46.0, 74.0, 81.0), 0, 4.0))
    p.append(P(s.box(22.5, 45.5, 74.0, 80.6), 4.0, 8.5))
    p.append(P(s.box(23.0, 45.0, 73.0, 80.2), 8.5, 12.5))
    p.append(P(s.box(21.0, 47.0, 71.5, 82.5), 12.5, 14.0))
    return {
        'o': o,
        'p': p,
        'v': 271.8,
        'g': [
            '...........',
            '..#######..',
            '...#####...',
            '...#...#...',
            '##.#...#.##',
            '##.#####.##',
            '##.#####.##',
            '##.##.##.##',
            '##.##.##.##',
            '###########',
        ],
    }
