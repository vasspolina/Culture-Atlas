"""National Museum and House of Culture, Dar es Salaam: the King George V Memorial Museum of 1940, its first building.

The museum is a campus between Shaaban Robert Street and the Botanical Gardens. Drawn here is only the old building every
photograph of the museum shows, on the garden side: a white, flat-roofed, one-storey range about 45 m long, whose middle
third steps 6 m forward to carry the tiled Moorish doorway under the words "National Museum", with a square raised
lantern over the hall behind it under a low hipped roof of red tiles, and round steps before the door.
Not drawn: the large two-storey House of Culture building of 2011 and the 1963 wing to the south-west, for which no outside
photograph was found that shows their form.

Sources: the outline from OpenStreetMap (way 400056754, "King George V Memorial Museum"); Esri's aerial view (the red
lantern roof in the middle of the range); a dozen photographs of the front captioned National Museum, Dar es Salaam
(Alamy, Getty, Flickr, travel pages), all with the name over the door.
Heights are read from the photographs against people on the steps: the front 5.5 m to its green cornice, the wings a
little lower, the lantern walls 1.6 m above the roof and its tiled roof 1.6 m more. The lantern's plan, 9 m square and just behind the front, is read
from the aerial view and the front. The back and the wings' far sides were not seen.

The frame is set at the range's north corner: `along` runs south-east down its back wall (bearing 140.4), `out` runs
south-west, towards the front.
"""


def draw(h):
    s = h.site(140.4, -6.813014, 39.294475)
    part, box = h.part, s.box
    FRONT, WING = 5.5, 4.8
    mid = 22.15
    p = [
        part(box(0, 14.7, 0, 12.0), 0, WING),                 # north-west wing
        part(box(29.6, 45.0, 0, 10.2), 0, WING),              # south-east wing
        part(box(41.9, 45.0, -1.7, 0), 0, WING),
        part(box(14.7, 29.6, 0, 18.2), 0, FRONT),             # the middle block with the doorway
        part(box(mid - 4.5, mid + 4.5, 8.2, 17.0), FRONT, FRONT + 3.2, 1.6, 'hipped'),     # the lantern over the hall
        part(box(mid - 4.8, mid + 4.8, 7.9, 17.3), FRONT + 1.45, FRONT + 1.6),             # its cornice
        part(s.circle(mid, 18.2, 3.4, 24), 0, 0.3),           # the round steps
        part(s.circle(mid, 18.2, 2.5, 24), 0.3, 0.6),
    ]
    outline = [(0, 0), (41.9, 0), (41.9, -1.7), (45.0, -1.7), (45.0, 10.2), (29.6, 10.2), (29.6, 18.2), (14.7, 18.2),
               (14.7, 12.0), (0, 12.0)]
    mark = ['....###....',
            '...#####...',
            '..#######..',
            '..#.#.#.#..',
            '###########',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '...#####...']
    return {'o': [s.ring(outline)], 'p': p, 'v': 50, 'g': mark}
