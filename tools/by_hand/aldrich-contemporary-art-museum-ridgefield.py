"""The Aldrich Contemporary Art Museum, 258 Main Street, Ridgefield, Connecticut.

The museum building of 2004 (Tappe Associates, Boston, design principal Charles Hay; about 17,000 sq ft; opened June
2004), standing behind Old Hundred, the 18th-century house on Main Street that holds the offices (not drawn here: it is
a separate building). The design abstracts New England barns: two white clapboard gabled gallery wings with ridges
running east-west, their gable ends facing Main Street, joined by a two-storey glass and timber entrance hall, with a
flat-roofed white box at the south-west corner.

Sources: OpenStreetMap way 216577708 (outline, tagged with the museum's name, wikidata Q4713992) and its building:parts
(heights from a survey import: 11.1 m and 11.3 m for the two wings, 7.1 m hall, 6.6 m box, 8.9 m and 4.7 m at the back);
the Commons photograph AldrichMuseumExterior.jpg (the west front from the drive) and the architects' project
photographs (the west front over the terrace, the second gable visible behind the box). Published: the floor area and
the architects. The part heights come from the mapped survey; the eave heights (the roofs about 3.5 m high) are
estimated from the photographs.

Frame: `along` runs east, with the long wings (bearing 80.6, the mapped walls); `out` runs south. The wing on the north
(along -9.7..15.8) is the one with the bay window that greets visitors; the camera looks east at the west front.
"""


def draw(h):
    s = h.site(80.6)
    P = h.part
    parts = [
        P(s.box(-9.7, 15.8, -11.9, -1.3), 0, 11.1, 3.6, 'gabled'),          # north gallery wing, gable to the street
        P(s.box(4.4, 29.9, 2.9, 13.3), 0, 11.3, 3.5, 'gabled'),             # south-east gallery wing
        P(s.ring([(9.7, 1.9), (4.8, 1.9), (4.8, 2.9), (4.4, 2.9), (4.4, 5.9), (-9.7, 5.9),
                  (-9.7, -1.3), (9.7, -1.3)]), 0, 7.1),                     # glass entrance hall
        P(s.box(-12.8, 4.4, 5.5, 12.8), 0, 6.6),                            # white flat-roofed box
        P(s.ring([(25.4, -6.6), (23.9, -6.6), (23.9, -4.1), (15.8, -4.2), (15.8, -11.2),
                  (23.9, -11.2), (23.9, -11.1), (25.4, -11.1)]), 0, 4.7),    # low block behind the north wing
        P(s.box(29.9, 36.4, 5.8, 13.1), 0, 8.9),                            # east end block
    ]
    outline = s.ring([(4.4, 12.8), (-12.8, 12.8), (-12.8, 5.5), (-9.7, 5.5), (-9.7, -11.9), (15.8, -11.9),
                      (15.8, -11.2), (25.4, -11.1), (25.4, -6.6), (23.9, -6.6), (23.9, -4.1), (15.8, -4.2),
                      (15.7, -1.3), (9.7, -1.3), (9.7, 1.9), (4.8, 1.9), (4.8, 2.9), (29.9, 3.0), (29.9, 5.8),
                      (36.4, 5.8), (36.4, 13.1), (29.9, 13.1), (29.9, 13.3), (4.4, 13.3)])
    mark = [
        '...........',
        '..#........',
        '.###.......',
        '#####...#..',
        '#####..###.',
        '#####.#####',
        '#####.#####',
        '#####.#####',
        '#####.#####',
        '###########',
    ]
    return {'o': [outline], 'p': parts, 'v': 80, 'g': mark}
