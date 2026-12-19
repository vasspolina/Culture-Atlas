"""National Portrait Gallery, St Martin's Place, London (Ewan Christian and J. K. Colling, 1890 to 1896; the Duveen
Wing on Orange Street, Richard Allison of the Office of Works, 1933; the Ondaatje Wing, Dixon Jones, 2000; the new
north entrance on Ross Place, Jamie Fobert with Purcell, 2023).

The gallery stands against the back of the National Gallery (tools/by_hand/national-gallery-london.py), so this file
uses that file's frame, and its parts stay inside the gallery's own outline, which meets the National Gallery's along
shared edges: the two drawings touch and do not overlap. The outline is OpenStreetMap's (way 59161723, named, 18 m;
fetched 19 Dec 2026). Its east strip is the listing's south wing, which carries on the National Gallery's east front
along St Martin's Place, with the bowed centre; north of it, on the stepped corner, the lower pedimented block of the
old entrance; then the main block of 1896, whose north front on Ross Place now holds the three bronze doors; to the
west, the plainer and lower Duveen Wing.
Sources: the Historic England list entry (via britishlistedbuildings.co.uk: two main floors over a basement, top-lit
galleries above, slate, lead and glazed roofs; the 2023 doors are published as 4 m high); photographs on Wikimedia
Commons (the north front and its doors, "National Portrait Gallery new front.jpg" and "...June 2023 01" and "03",
which also show the Duveen Wing lower than the main cornice; the south wing beside the National Gallery,
"National Portrait Gallery (40400017910).jpg"; the bow and the old entrance block from St Martin's Place, geograph
1692635 and 5505749; the roofs from above, geograph 7615364); and Esri World Imagery for the roofs: the main block's
south half under two parallel pitched roofs, its north range flat with rows of roof lights and a long glazed lantern
at its east end, a plant block between them at the east, a glass roof on the south wing.
No height is published; all are estimates from the photographs: the south wing level with the National Gallery's
front at 16 m, the main block to its parapet at 19.5 m and its pitched roofs to 23.5 m, the Duveen Wing 16 m, the old
entrance block 12 m with its pediment to 14.5 m. The square tower seen above the bow from St Martin's Place stands
inside the National Gallery's outline and is left to it.
`along` runs east-north-east (bearing 75), with the National Gallery's front; `out` runs south-south-east, so the
north front on Ross Place is at out = -95, the back of the National Gallery at out = -64, and St Martin's Place along
the east side at along = 70 to 73. The pin (17.7, -66) is on the main block.
"""

def draw(h):
    s = h.site(75, 51.508670, -0.128316)
    part = h.part
    # OpenStreetMap's outline (way 59161723), in this frame.
    ring = [(69.7, -20.1), (69.7, -27.5), (71.7, -28.5), (74.3, -31.7), (74.5, -35.7), (71.7, -39.2), (69.6, -40.2),
            (69.7, -43.9), (69.7, -47.7), (72.6, -47.7), (72.7, -63.8), (69.2, -63.9), (69.4, -69.4), (69.5, -74.7),
            (59.5, -75.0), (59.9, -86.4), (54.6, -86.6), (54.9, -94.5), (40.3, -94.9), (9.1, -95.9), (8.4, -91.0),
            (3.1, -91.9), (3.6, -94.1), (-24.2, -99.8), (-26.4, -89.6), (-21.6, -88.4), (-22.9, -82.4), (-9.5, -79.7),
            (-9.8, -78.1), (-9.2, -77.0), (-8.2, -76.7), (-7.0, -77.5), (-6.7, -79.1), (-6.0, -78.9), (-5.9, -79.2),
            (4.2, -77.2), (3.9, -75.2), (3.3, -73.5), (8.2, -73.3), (8.1, -63.7), (61.7, -63.5), (63.8, -61.7),
            (63.3, -20.0)]
    p = []
    # Everything but the old entrance block, to the south wing's cornice (the Duveen Wing stops here too).
    low = ring[:13] + [(59.5, -63.8)] + ring[15:]
    p.append(part(s.ring(low), 0, 16.0))
    # The old entrance on the stepped corner: a lower block with a pediment towards St Martin's Place.
    p.append(part(s.ring([(59.5, -63.8), (69.2, -63.9), (69.4, -69.4), (69.5, -74.7), (59.5, -75.0)]), 0, 12.0))
    p.append(part(s.box(59.5, 69.4, -72.8, -65.8), 12.0, 14.5, 2.5, 'gabled'))
    # The main block of 1896, to its parapet.
    main = [(8.1, -63.7), (59.5, -63.8), (59.5, -75.0), (59.9, -86.4), (54.6, -86.6), (54.9, -94.5), (40.3, -94.9),
            (9.1, -95.9), (8.4, -91.0), (8.2, -73.3)]
    p.append(part(s.ring(main), 16.0, 19.5))
    # Its south half: the top-lit galleries under two parallel pitched roofs, ridges running with the front.
    p.append(part(s.box(8.5, 52.0, -74.3, -64.2), 19.5, 23.5, 4.0, 'gabled'))
    p.append(part(s.box(8.5, 52.0, -84.6, -74.3), 19.5, 23.5, 4.0, 'gabled'))
    # Its north range on Ross Place: roof lights, the long glazed lantern at the east end, a plant block behind.
    for a0, a1 in ((13.0, 24.0), (26.0, 33.0), (35.0, 45.0)):
        p.append(part(s.box(a0, a1, -93.0, -87.5), 19.5, 21.0, 1.5, 'hipped'))
    p.append(part(s.box(47.0, 53.5, -94.0, -77.5), 19.5, 22.5, 3.0, 'gabled'))
    p.append(part(s.box(52.0, 58.5, -76.5, -65.0), 19.5, 22.0))
    # The Duveen Wing: roof lights and a plant room on its flat roof.
    p.append(part(s.box(-19.0, -6.0, -96.0, -89.0), 16.0, 17.2, 1.2, 'hipped'))
    p.append(part(s.box(-4.0, 3.5, -90.0, -80.0), 16.0, 18.0))
    # The south wing on St Martin's Place: its glass roof.
    p.append(part(s.box(64.5, 70.5, -62.5, -49.0), 16.0, 17.8, 1.8, 'hipped'))
    # Its mark: the north front with the round-arched windows above and the three doors below, under the cornice.
    mark = ['###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#########.',
            '.##.#.#.##.',
            '.##.#.#.##.',
            '###########']
    # Seen from the north, from Charing Cross Road and Ross Place: the camera looks south-south-east at the front.
    return {'o': [s.ring(ring)], 'p': p, 'v': 165, 'g': mark}
