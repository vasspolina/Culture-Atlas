"""Indian Museum, 27 Jawaharlal Nehru Road (Chowringhee), Kolkata (W. L. Granville with Sir Thomas Holland, completed
1875; opened in this building 1878).

The museum is a two-storey Italianate quadrangle, painted white, round a lawned court that is lined on both floors by
arcaded verandahs. Its front, on Chowringhee, has a central entrance pavilion of three tall arches, Corinthian columns
on the upper floor and an attic storey above the cornice, and at the two corners pavilions with giant columns and
stepped attic blocks. The later Geological Survey building on Sudder Street, the administrative building behind it and
the range that runs on south along Chowringhee (the art college side) are not drawn.

Where it stands: OpenStreetMap maps the museum as one multipolygon (relation 2900062, name "Indian Museum", wikidata
Q1364900) whose outline is rough and runs some 80 m too far south, over the next building. The plan here is measured
from the Esri World Imagery tiles at zoom 19, cross-checked with the Bing aerial tiles. The two are oblique from opposite
sides (Esri shows the west-facing walls, Bing the east- and south-facing ones), so the Esri roof outline stands about
8 m east of the walls: the east wall's foot in Bing and the west front's roof edge in both agree once it is moved 8 m
west, and it then lies about 11 m from the Chowringhee carriageway as OpenStreetMap maps it. The record's pin lies on
the south range of the quadrangle.

Sources: photographs on Wikimedia Commons: the Chowringhee front from the north-west (Francis Frith, about 1875; "The
Museum", 1906; a print of about 1900), the entrance pavilion straight on and from below (2010s), the arcaded court
(2010s); the Esri and Bing aerial tiles. Published: the frontage, 312 ft (95 m) (quoted by secondary web sources; not traced to a primary one); two storeys and an
attic, with columned pavilions (Cambridge University Library photograph description). Measured from the aerial views:
the front 99 m from Sudder Street south (the published 95 m is within the error of the roof edges), the block 82 m deep,
the court and its verandahs 68 by 44 m, the lawn 56 by 34 m, the entrance pavilion 19 m wide and projecting 7 m.
Estimated from the photographs (no height is published): the main ranges 18 m to the top of the parapet, the court
verandahs 15 m, the entrance pavilion 19 m with its attic to 24.5 m, the corner pavilions 19 m with attics to 22.5 m and
their corner blocks to 25 m.

`along` runs north-north-east up the Chowringhee front (bearing 6), from the pin; `out` runs east-south-east, square to
it, from the front into the block (the front lies at out = -42, the east wall at out = 40.5).
"""


def draw(h):
    s = h.site(6)
    part = h.part
    p = []
    S, N = -5.5, 93.5          # south and north walls
    W, E = -42.0, 40.5         # Chowringhee front and east wall
    # The four ranges round the court, to the top of the parapet.
    p.append(part(s.box(S, 10, W, E), 0, 18))           # south range
    p.append(part(s.box(78, N, W, E), 0, 18))           # north range, on Sudder Street
    p.append(part(s.box(10, 78, W, -18), 0, 18))        # west range, the Chowringhee front
    p.append(part(s.box(10, 78, 26, E), 0, 18))         # east range
    # The two-storey arcaded verandahs round the lawn.
    p.append(part(s.box(10, 16, -18, 26), 0, 15))
    p.append(part(s.box(72, 78, -18, 26), 0, 15))
    p.append(part(s.box(16, 72, -18, -14), 0, 15))
    p.append(part(s.box(16, 72, 20, 26), 0, 15))
    # The entrance pavilion, projecting into Chowringhee, and its attic storey.
    p.append(part(s.box(35, 54, -49, -18), 0, 19))
    p.append(part(s.box(37, 52, -49, -40), 19, 24.5))
    # The two corner pavilions on the front: a raised block, its attic and the four corner blocks of the attic.
    for a0, a1 in ((S, 11), (77, N)):
        p.append(part(s.box(a0, a1, W, -26), 18, 19))
        p.append(part(s.box(a0 + 1, a1 - 1, W, -28), 19, 22.5))
        for a in (a0 + 1, a1 - 6):
            for o in (W, -33):
                p.append(part(s.box(a, a + 5, o, o + 5), 22.5, 25))
    ring = s.ring([(S, W), (35, W), (35, -49), (54, -49), (54, W), (N, W), (N, E), (S, E)])
    # Its mark: the white front, its corner pavilions with their attic blocks and the arched entrance in the middle.
    mark = ['#.#.....#.#',
            '###.###.###',
            '###.###.###',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '###.#.#.###']
    # Looking east-south-east across Chowringhee at the front.
    return {'o': [ring], 'p': p, 'v': 96, 'g': mark}
