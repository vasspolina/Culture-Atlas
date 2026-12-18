"""The Jordan Museum, Ali Bin Abi Taleb Street, Ras al-Ain, Amman (Jafar Tukan, opened 2014).

Sources: OpenStreetMap's footprint (way 179440338, named The Jordan Museum, Wikidata Q24521524), which fits the court
and the wings on Esri satellite imagery to within a metre or two; the photograph of the entrance from the court
(Wikimedia Commons, "The Jordan Museum.jpg", 2022); the site plan, the elevation, a rendering and three photographs on
arab-architecture.org (panorama, entrance, outdoor gallery). The museum is a block of pale cut stone round an open
court on its south side. The main gallery block on the north has a slot in its court front, and a square glass box
rises out of it above the roof, over the arched entrance. A lower west terrace with plant on its roof, a two-storey
office wing on the east (windows to the court), a low block closing the court on the south, and pergolas along the
court's sides.
Published: the plan of rooms only (ground-floor galleries 2,800 m2, about 10,000 m2 in all). Every height is
estimated. The court front, about 13 m, is scaled from people and the door in the Commons photograph. The glass box,
about 17.5 m, is from its rise above the parapet there and in the elevation. The wings are 6 to 9 m, from the
photographs and the roof steps on the imagery. Plan positions come from the footprint, and the glass box and the roof
steps from the imagery.
`along` runs east-southeast (bearing 102.7) with the court front; `out` runs south-southwest, away from the gallery
block towards the court and the southern road. The court front is at out = -14.7, the court from along 17.7 to 48.6.
"""


def draw(h):
    s = h.site(102.7)
    part = h.part
    box = s.box
    p = []
    # The main gallery block, stone, about 13 m; its court front has a 12 m slot for the entrance and the glass box.
    p.append(part(s.ring([(-30.4, -38.9), (-21.9, -38.9), (-21.9, -45.2), (23, -45.2), (23, -14.7), (-30.4, -14.7)]), 0, 13.0))
    p.append(part(box(23, 35, -45.2, -21), 0, 13.0))
    p.append(part(s.ring([(35, -45.2), (51.4, -45.2), (51.4, -39.5), (53, -39.5), (53, -14.7), (35, -14.7)]), 0, 13.0))
    # The glass box: square, set back behind the slot, rising some 4.5 m above the roof; its lower glass fills the slot.
    p.append(part(box(18.5, 38.5, -40, -21), 13.0, 17.5))
    p.append(part(box(23, 35, -21, -18), 0, 13.0))
    # The arched entrance block standing in the slot.
    p.append(part(box(23.5, 34.5, -18, -14.7), 0, 7.5))
    # West: a lower strip on the west end and the terrace south of the block (plant on its roof), stepping down.
    p.append(part(box(-42.6, -30.4, -29.9, 4.4), 0, 9.0))
    p.append(part(box(-30.4, 0.5, -14.7, -2), 0, 8.0))
    p.append(part(box(-30.4, 0.5, -2, 4.4), 0, 5.0))
    p.append(part(box(-26, -18, -12, -6), 8.0, 9.6))
    # The court's west side, a low stone wing with the passage to the gardens south of it.
    p.append(part(box(0.5, 17.7, -14.7, 15.3), 0, 7.5))
    # The office wing on the east of the court, two storeys.
    p.append(part(s.ring([(48.6, -39.5), (60, -39.5), (60, -22.2), (66.3, -22.2), (66.5, 32.5), (62.3, 32.5), (62.3, 26.3),
                          (49.3, 26.3), (48.6, 18.6)]), 0, 9.0))
    # The low block closing the court on the south, two roofs.
    p.append(part(box(17.9, 38, 21.7, 33.6), 0, 6.0))
    p.append(part(box(38, 49.4, 21.7, 33.6), 0, 7.0))
    # Pergolas on stone piers along the court front and the court's two sides.
    p.append(part(box(17.7, 48.6, -14.7, -11.0), 3.2, 3.7))
    p.append(part(box(17.7, 21.0, -11.0, 18.6), 3.2, 3.7))
    p.append(part(box(45.3, 48.6, -11.0, 18.6), 3.2, 3.7))
    # The ground it covers: OpenStreetMap's outline (the court is the notch on the south).
    o = s.ring([(60.0, -39.5), (51.4, -39.6), (51.4, -45.1), (-21.9, -45.2), (-21.9, -38.9), (-30.4, -38.9), (-30.4, -29.9),
                (-42.5, -29.9), (-42.6, 4.3), (0.5, 4.4), (0.5, 15.3), (17.7, 15.3), (17.7, -14.7), (48.6, -14.7),
                (48.6, 18.6), (41.3, 18.6), (41.3, 21.6), (17.9, 21.7), (18.0, 33.6), (49.4, 33.5), (49.3, 26.3),
                (62.3, 26.3), (62.3, 32.5), (66.5, 32.5), (66.5, -3.3), (62.2, -3.3), (62.2, -4.0), (66.3, -4.0),
                (66.3, -22.2), (59.9, -22.2)])
    # Its mark: the court front, two stone walls, the glass box rising between them over the arched door.
    mark = ['..#######..',
            '..#.#.#.#..',
            '####.#.####',
            '####.#.####',
            '####.#.####',
            '###########',
            '####...####',
            '####...####',
            '###########']
    # Seen from the court, as in the photographs: the camera looks north-northeast at the entrance and the glass box.
    return {'o': [o], 'p': p, 'v': 13, 'g': mark}
