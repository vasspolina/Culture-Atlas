"""The Foundling Museum, 40 Brunswick Square, London: a brick house of two storeys and dormers under tiled roofs, next to Coram.
The museum opened in it in 2004, after a refurbishment by Jestico + Whiles (Wikipedia).

Sources: the Environment Agency's 1 m lidar surface model for the plan and every height, taken above the pavement (22.1 m above
sea level); photographs on Flickr of the front, square on, and of the west side from the square; Esri's aerial picture.
OpenStreetMap's outline takes in the terrace before the front and stops short of the back, so the plan was drawn again from
the lidar (23.6 m of front, about 19 m deep), good to about half a metre.
Measured: the cornice (10 m), the ridges of the front and east roofs (14.2 m), the lead flat they enclose (12.5 m), the
plant rooms behind (15 and 13.9 m), the grey block at the back of the west side (8.8 m). Read off the square-on photograph: the
place and size of the five dormers and of the doorway. Estimated: the top of the tall chimney (16.3 m; the lidar has 15.9 m) and
the slope of its shoulders. The back was seen only from above.
`along` runs with the front, from the west to Coram (bearing 70); `out` runs from the back to Brunswick Square.
"""


def draw(h):
    s = h.site(70, 51.525272, -0.121686)
    b, part = s.box, h.part
    w, e, f = -12.8, 10.9, 12.4
    walls = [(w, f), (e, f), (e, -7.0), (3.0, -7.4), (1.2, -6.4), (-3.4, -6.0), (-6.6, -4.8), (-6.6, 3.2), (-9.4, 3.2), (-9.4, 4.2), (w, 4.2)]
    p = [
        part(s.ring(walls), 0, 10.0),
        part(b(w - 0.35, e + 0.35, f - 1.0, f + 0.4), 9.5, 10.0),
        part(b(w - 0.35, w + 0.6, 4.0, f + 0.4), 9.5, 10.0),
        # The tiled roofs: along the front, down the east side, and the lower one that ends at the chimney.
        part(b(-9.8, e, 4.4, f), 10.0, 14.2, 4.2, 'hipped'),
        part(b(3.7, e, -7.0, 9.0), 10.0, 14.0, 4.0, 'hipped'),
        [[b(w, -7.0, 4.8, f - 0.6)], 10.0, 12.5, 2.5, 'gabled', 160, 0],
        # The flat they enclose and the plant rooms at the back.
        part(b(-6.6, 6.0, -4.8, 6.0), 10.0, 12.5),
        part(b(-4.4, 0.8, -5.4, -0.8), 12.5, 15.0),
        part(b(-4.6, -1.0, -0.8, 3.4), 12.5, 13.9),
        # The grey block at the back of the west side.
        part(b(-12.7, -6.6, -3.6, 3.2), 0, 8.8),
        # The chimney on the west gable, with its stepped shoulders.
        part(b(w, w + 1.2, 5.4, 11.0), 10.0, 11.4),
        part(b(w, w + 1.2, 6.3, 10.1), 11.4, 12.8),
        part(b(w, w + 1.3, 7.1, 9.3), 12.8, 16.3),
        # The doorway, its steps, and the terrace wall along the front.
        part(b(-0.6, 2.4, f, f + 0.5), 1.1, 5.6),
        part(b(-11.6, 9.8, f, f + 1.8), 0, 1.1),
        part(b(-0.9, 2.7, f + 1.8, f + 2.8), 0, 0.6),
    ]
    for a in (-4.8, -2.0, 0.7, 3.4, 6.0):
        p.append(part(b(a - 0.65, a + 0.65, 9.4, 11.7), 10.0, 12.5))
    outline = s.ring([(w, f), (e, f), (e, -7.0), (3.0, -7.4), (1.2, -6.4), (-3.4, -6.0), (-6.6, -4.8), (-6.6, -3.6), (-12.7, -3.6), (-12.7, 4.2), (w, 4.2)])
    # The chimney, the hipped roof with its dormers, two rows of windows and the door.
    mark = ['#..........',
            '#..#######.',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': [outline], 'p': p, 'v': 340, 'g': mark}
