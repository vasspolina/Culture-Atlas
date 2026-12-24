"""Market Theatre, 56 Margaret Mcingana Street, Newtown, Johannesburg (the Newtown market, 1913, built by Henderson &
Gordon to the town engineer's design; converted to a theatre by Manfred Hermer and Rodney Grosskopf, opened 1976).

The theatre is the east end of the old Newtown market: the Indian Fruit Market, an octagonal hall under a pointed roof
(now the John Kani Theatre), with the east end of the long market hall beside it, whose front on Margaret Mcingana
Street carries the theatre's entrance. The rest of the long hall is Museum Africa (1994); it is one listed building, so
the whole of it is drawn. The record's pin (OpenStreetMap's "John Kani Market Theatre parking" node) lies about 120 m
north-west, in the Newtown Junction car park; the earlier model drew that mall. The east front is at about -26.20165,
28.03231 and the octagon at -26.20136, 28.03224 (Wikipedia gives -26.201654, 28.032389).

Sources: OpenStreetMap's outline of the complex (way 846541435), its parts for the hall, the annex, the octagon and the
corner towers, which the Esri satellite view confirms; photographs on Wikimedia Commons ("Market Theatre
Johannesburg.JPG", "Market Theatre JHB.jpg", "The Market Theatre of Johannesburg (5440094598).jpg", "Market Theatre
(47101207021).jpg", "Newtown Market Theatre.jpg", "Museum Africa 01.jpg"); the Heritage Portal and Wikipedia for the
history. Published: the dates and the octagonal plan; a hall of 206 by 37 m is published for the market, but the hall
standing now measures about 180 by 44 m on the map and satellite view, in two spans of about 20 and 23 m under curved
roofs. Estimated: every height. The cornice of the domed fronts is about 13.5 m and the little domes about 18 m,
scaled from a door in "Museum Africa 01.jpg"; the side roofs meet the fronts at about 9 m; the crowns of the two curved
roofs (16 and 15 m), the octagon's walls (11 m) and roof (16 m) and its lantern are judged from the satellite view.

`along` runs east along the hall, toward Margaret Mcingana Street (the east fronts stand at along = 52 to 54); `out`
runs south, across the hall toward Mary Fitzgerald Square; the hall lies between out = 81 and 124, the Indian Fruit
Market north of it, out = 48 to 83.

The frame stays at the record's former pin (-26.2008, 28.03166), which the offsets below are measured from; the pin
itself now sits on the building.
"""

OUTLINE = [(46.5, 49.3), (49.9, 54.5), (58.8, 48.5), (66.5, 53.4), (62.1, 76.8), (53.7, 82.5), (54.3, 121.2),
           (34.7, 121.5), (34.7, 124.0), (-43.9, 124.9), (-43.9, 120.6), (-64.7, 120.8), (-64.7, 125.1),
           (-127.2, 126.1), (-127.2, 122.2), (-133.8, 122.1), (-133.9, 85.4), (-127.8, 85.4), (-127.8, 82.5),
           (-10.0, 81.0), (-10.0, 77.3), (-0.2, 77.3), (-0.2, 74.1), (10.4, 74.0), (10.3, 69.9), (16.2, 69.8),
           (15.6, 68.9), (22.6, 64.0), (23.4, 65.0)]
OCTAGON = [(41.7, 62.8), (48.6, 58.4), (56.5, 60.1), (61.0, 66.9), (59.3, 74.9), (52.4, 79.3), (44.5, 77.6),
           (40.0, 70.8)]
ANNEX = [(33.5, 82.8), (30.3, 67.7), (58.8, 48.6), (66.4, 53.4), (62.0, 76.8), (53.7, 82.4)]
LINK = [(46.5, 49.3), (49.9, 54.5), (33.7, 65.3), (30.3, 60.2)]
LOW = [(-10.0, 77.3), (-0.2, 77.3), (-0.2, 74.1), (19.2, 73.9), (15.6, 68.9), (22.6, 64.0), (23.4, 65.0),
       (30.3, 60.2), (33.7, 65.3), (30.3, 67.7), (33.5, 82.8), (8.3, 83.1), (8.3, 80.8), (-10.0, 81.0)]


def draw(h):
    s = h.site(83.6, -26.2008, 28.03166)
    part = h.part
    p = []
    # The long market hall: two spans under curved roofs, and a lean-to on its west end.
    p.append(part(s.box(-127.8, 52.0, 81.5, 101.0), 0, 16.0, 7.0, 'round'))
    p.append(part(s.box(-127.5, 52.0, 101.0, 124.5), 0, 15.0, 6.0, 'round'))
    p.append(part(s.box(-133.8, -127.6, 85.4, 122.1), 0, 7.0))
    # The east front on Margaret Mcingana Street (the theatre's entrance under its big arched window), with a domed
    # tower at each corner.
    p.append(part(s.box(44.0, 53.6, 81.5, 121.2), 0, 13.5))
    for o0, o1 in ((81.5, 87.5), (115.2, 121.2)):
        p.append(part(s.box(47.8, 54.0, o0, o1), 0, 15.6))
        p.append(part(s.circle(50.9, (o0 + o1) / 2, 2.6, 16), 15.6, 18.2, 2.4, 'dome'))
    # Museum Africa's front on the square: the same domed pavilion, set forward of the south span.
    p.append(part(s.box(-65.0, -43.8, 116.5, 125.2), 0, 13.5))
    for a0, a1 in ((-65.0, -59.0), (-49.9, -43.8)):
        p.append(part(s.box(a0, a1, 116.6, 122.6), 0, 15.6))
        p.append(part(s.circle((a0 + a1) / 2, 119.6, 2.6, 16), 15.6, 18.2, 2.4, 'dome'))
    # The Indian Fruit Market: the flat-roofed annex round the octagon, and the octagon under its pointed roof and lantern.
    p.append(part(s.ring(ANNEX), 0, 8.0))
    p.append(part(s.ring(LINK), 0, 8.0))
    p.append(part(s.ring(OCTAGON), 0, 16.0, 5.0, 'pyramidal'))
    p.append(part(s.circle(50.5, 68.8, 1.8, 8), 14.5, 18.0, 1.5, 'pyramidal'))
    # West of it, the small hall under three gabled roofs, and the low two-storey ranges along the hall's north side.
    for a0 in (10.4, 16.8, 23.2):
        p.append(part(s.box(a0, a0 + 6.4, 69.8, 81.5), 0, 10.0, 3.0, 'gabled'))
    p.append(part(s.ring(LOW), 0, 7.0))
    # Its mark: the east front, the big arched window between the two domed towers.
    mark = ['.#.......#.',
            '###.....###',
            '###########',
            '##..###..##',
            '##.#...#.##',
            '##.#...#.##',
            '##.#####.##',
            '##.......##',
            '##.#.#.#.##',
            '###########']
    # Looking west down the hall from Margaret Mcingana Street, at the theatre's front.
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 264, 'g': mark}
