"""Korea Stamp Museum, Changgwang Street, Pyongyang (opened as a museum 9 April 2012; refaced 2018-19, architect not
published).

A low three-storey block wedged between two apartment towers on the west side of Changgwang Street, south of the
Koryo Hotel. It is known from one side only, the street front: a glazed ground floor under a thin canopy, and above it
a windowless panel two storeys high set in a broad white frame with rounded corners, with a row of round holes along
its top and bottom so that the whole front reads as a postage stamp.

Sources: the outline is OpenStreetMap way 411428122, which carries the museum's name and its Wikidata item
(Q20480685) and lies under the pin; its three levels are tagged there and stated in the Wikipedia article. Two
photographs of the street front were seen, both square on from the east: the Wikimedia Commons picture of 2010 (the
earlier plain panelled front) and the Korean Central News Agency picture of the reopening in February 2019 (the stamp
front drawn here). No side, rear or aerial view was seen, so the body behind the front is the mapped outline at one
flat height.

No dimension is published. The heights are estimates scaled from the entrance doors in the photographs: ground floor
3.8 m, roof 10.5 m, the frame of the stamp standing from 4.2 to 11.6 m and 1 m proud of the wall, the canopy 2.2 m
deep.

`along` runs north along the street front (bearing 6.6), `out` runs east, towards Changgwang Street; the origin is
the pin.
"""

RING = [[125.736599, 39.0074023], [125.7366238, 39.0075732], [125.7367713, 39.0075603], [125.736776, 39.0075926],
        [125.7368734, 39.007584], [125.7368439, 39.0073809], [125.7366619, 39.0073968], [125.736599, 39.0074023]]


def draw(h):
    s = h.site(6.6)
    se, ne = s.of(RING[5]), s.of(RING[4])      # the two ends of the street front
    a0, a1 = se[0], ne[0]
    face = (se[1] + ne[1]) / 2
    p = [
        h.part(RING, 0, 3.8),                                       # glazed ground floor
        h.part(RING, 3.8, 10.5),                                    # the two upper floors, windowless to the street
        h.part(s.box(a0, a1, face, face + 2.2), 3.5, 3.8),          # canopy over the entrances
        h.part(s.box(a0 + 0.3, a1 - 0.3, face, face + 0.6), 4.6, 11.2),   # the green field of the stamp
        h.part(s.box(a0, a1, face, face + 1.0), 4.2, 5.0),          # the frame: bottom
        h.part(s.box(a0, a1, face, face + 1.0), 10.8, 11.6),        # top, standing above the roof
        h.part(s.box(a0, a0 + 0.9, face, face + 1.0), 4.2, 11.6),   # south side
        h.part(s.box(a1 - 0.9, a1, face, face + 1.0), 4.2, 11.6),   # north side
    ]
    g = ['###########',
         '#.#.#.#.#.#',
         '###########',
         '###########',
         '####...####',
         '###########',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '...........',
         '#.##.#.##.#']
    return {'o': [RING], 'p': p, 'v': 277, 'g': g}
