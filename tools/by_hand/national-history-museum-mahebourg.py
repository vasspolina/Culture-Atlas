"""National History Museum, Mahébourg: the Maison de Robillard (Château Gheude) of about 1770, a two-storey French colonial
house under a steep hipped roof, standing on a terrace with a double stair before the east front.

Plan: OpenStreetMap's outline (way 589530431, "National History Museum Mahebourg"), 21 by 15 m, which the Esri aerial
matches (hipped roof, ridge north to south, a white terrace on the east side where the drive's loop arrives).
Photographs: stock and travel pictures captioned as the museum (Alamy, Adobe Stock, Shutterstock, a hotel's page): the
five-bay east front over the terrace, and the back with its broad steps.
No height is published. Read from the photographs: the terrace about 2 m against the people on it, two storeys above it
to eaves at about 9.5 m, the roof about 6 m more (three quarters of the two storeys).
Estimated: the depth of the terrace and stairs (the trees hide them in the aerial) and the back steps.
Left out: the small dormers, the balcony over the door, the fountain.
`along` runs north (bearing 353.2) with the front, `out` runs east to the drive.
"""


def draw(h):
    s = h.site(353.2)
    house = s.box(-8.8, 12.3, -6.7, 8.5)
    p = [h.part(house, 0, 15.5, 6, 'hipped'),
         h.part(s.box(-9.8, 13.3, 8.5, 12), 0, 2),             # the terrace before the front
         h.part(s.box(-5.2, 8.7, -9.2, -6.7), 0, 1.5)]         # the landing at the back
    for a0, a1, t in ((-1.2, 4.7, 2), (-4.2, -1.2, 1.5), (4.7, 7.7, 1.5), (-7.2, -4.2, 1), (7.7, 10.7, 1),
                      (-10.2, -7.2, 0.5), (10.7, 13.7, 0.5)):
        p.append(h.part(s.box(a0, a1, 12, 14), 0, t))          # the double stair, rising to the middle
    for o0, t in ((-10, 1), (-10.8, 0.5)):
        p.append(h.part(s.box(-5.2, 8.7, o0, o0 + 0.8), 0, t))  # the back steps
    o = [(-10.2, 14), (13.7, 14), (13.7, 12), (13.3, 12), (13.3, 8.5), (12.3, 8.5), (12.3, -6.7), (8.7, -6.7),
         (8.7, -10.8), (-5.2, -10.8), (-5.2, -6.7), (-8.8, -6.7), (-8.8, 8.5), (-9.8, 8.5), (-9.8, 12), (-10.2, 12)]
    # The steep roof over two rows of five shuttered openings, the stair below.
    mark = ['...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '.####.####.',
            '###.....###']
    return {'o': [s.ring(o)], 'p': p, 'v': 270, 'g': mark}
