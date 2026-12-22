"""Azerbaijan National Museum of Art, Baku: the De Bour mansion, Niyazi Street (attributed to Nikolai von der Nonne,
plans approved by Anton Kandinov, built 1891 to 1895 for the oil industrialist Lev de Bour; the museum's main building
since 1951, restored 2006 to 2009).

The museum holds two neighbouring 19th-century buildings: this mansion, where the pin and the entrance are, and the
former Mariinsky Women's Gymnasium of 1885 to 1887 (Mikhail Botov), joined to it by a glass link of 2013. Only the
mansion is drawn here. The mansion is a two-storey stone palace around a square inner court, facing north-east across
Niyazi Street to the Philharmonic. Its front is symmetrical: corner avant-corps with arched upper windows and paired
columns, two one-storey Ionic porticoes carrying balconies, and between them a three-bay middle with a sculpted
pediment and, behind it, a small square dome roofed in scale tiles, ringed by a parapet with railings.

Sources: OpenStreetMap (a multipolygon with the inner court, 3 levels, no name; the museum's own node stands inside it);
English Wikipedia "Palace of De Boure" (two storeys, the facade composition, the courtyard plan); the museum's site;
Wikimedia Commons photographs of the front from the east ("First building of the National Art Museum of Azerbaijan.jpg",
"De Burs palace Baku.JPG") and the published first-floor plan ("Floorplan of first floor of Debur's palace.jpg").
Published: two storeys; the plan with its court. From the mapped outline: the front of 31.6 m and the depth of 47 m,
the court. Estimated from the photographs: storeys of about 6.5 m, the main cornice at 14.5 m and the parapet at 16 m,
the corner avant-corps to 17 m, the porticoes 6.5 m high and 3.5 m deep, the pediment to 18.5 m, the dome to 21.5 m;
the rear wings, not seen in any photograph, at 13.5 m.

`along` runs south-east along the front on Niyazi Street (bearing 116) from the west front corner; `out` runs
south-west, into the building, so the front is at out = 0 and the back at out = 47.
"""


def draw(h):
    s = h.site(116, 40.363388, 49.831721)
    part = h.part
    outline = s.ring([(0, 0), (31.6, 0), (31.0, 46.9), (-1.3, 47.1)])
    p = []
    # The wings round the court, to the main cornice: front, back, and the two sides.
    p.append(part(s.ring([(0, 0), (31.6, 0), (31.5, 16.2), (-0.3, 16.2)]), 0, 14.5))
    p.append(part(s.ring([(-0.9, 30.0), (31.2, 30.0), (31.0, 46.9), (-1.3, 47.1)]), 0, 13.5))
    p.append(part(s.ring([(-0.3, 16.2), (10.1, 16.2), (9.9, 30.0), (-0.9, 30.0)]), 0, 13.5))
    p.append(part(s.ring([(20.3, 16.2), (31.5, 16.2), (31.2, 30.0), (20.2, 30.0)]), 0, 13.5))
    # The front block's parapet with its railings.
    p.append(part(s.box(0, 31.6, 0.3, 15.5), 14.5, 16))
    # The corner avant-corps, standing forward and a little higher.
    for a0, a1 in ((-0.4, 5.5), (26.1, 32.0)):
        p.append(part(s.box(a0, a1, -0.8, 8), 0, 17))
    # The middle: three bays, forward, with the pediment (ridge running out from the street).
    p.append(part(s.box(12.3, 19.3, -0.8, 6), 0, 16))
    p.append(part(s.box(12.3, 19.3, -0.8, 3.5), 16, 18.5, 2.5, 'gabled'))
    # The small square dome behind the pediment, on a low drum.
    p.append(part(s.box(13.0, 18.6, 3.0, 8.6), 16, 17.5))
    p.append(part(s.box(13.0, 18.6, 3.0, 8.6), 17.5, 21.5, 4, 'pyramidal'))
    # The two Ionic porticoes and the balconies on them.
    for c in (8.8, 22.8):
        p.append(part(s.box(c - 2.6, c + 2.6, -4.3, -0.8), 0, 6.5))
        p.append(part(s.box(c - 2.6, c + 2.6, -4.3, -0.8), 6.5, 7.6))
    # The Ionic side loggia with a balcony on the north-west flank, near the front (plan and photographs).
    p.append(part(s.box(-3.0, -0.2, 9.0, 16.0), 0, 7.5))
    return {
        'o': [outline],
        'p': p,
        'v': 206,
        'g': [
            '.....#.....',
            '....###....',
            '...#####...',
            '#..#####..#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '##.#####.##',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
