"""The National Museum of Somaliland, 26 June Street, Hargeisa: two towers side by side on one plot, each closed at the
top by an open terrace under a flat roof with a rectangular opening. Rio Architects Somaliland (Rashid Ali), begun 2019,
inaugurated in the middle of 2024.

Which building: OpenStreetMap outlines and names it (way 1347615515, "Somaliland National Museum"). The architects'
drone photograph of October 2022 (rio-arch.com) and the 2021 photograph on Wikipedia, captioned with the museum's name,
show the same two towers below the white and green office block that Esri's aerial shows north of the outline. The
mapped outline is one block over both towers and the gap; the aerial gives the two roofs.

Measured: the roofs on the aerial, to about 1 m (20.8 by 15.5 m and 9.3 by 15.5 m). Heights from a camera fitted to
eighteen points of the drone photograph, with those roof sizes as the scale (4 px off on average in a picture 1500 px
wide): both roofs 25.5 m, terrace walls 23.1 m, the large tower's walls from 4.1 m up, the small tower's from 7.5 m, the
floors below set back 1.2 m. With other lens lengths the roofs come to between 25.1 and 26.0 m. The photograph is from
before the cladding was finished.
Estimated: the low link between the towers (depth and height), and the thickness of the roofs. The concrete fins of the
fronts and the slab between the small tower's two open floors are left out.

`along` runs along the street side from the west corner (0) to the east one (40.3), bearing 93.4; `out` runs from the
back (0) south to the street front (16.2).
"""


def draw(h):
    s = h.site(93.4, 9.561527 + 2.1 / 111320, 44.066 - 17.9 / 109775)
    part = h.part
    p = []

    def tower(a0, a1, o0, o1, hole, na, no, z):
        # The floors below z stand back behind columns, then the walls, the terrace, its posts and the pierced roof.
        p.append(part(s.box(a0 + 1.2, a1 - 0.3, o0, o1 - 1.2), 0, z))
        p.append(part(s.box(a0, a1, o0, o1), z, 22.1))
        for b in ((a0, a1, o0, o0 + 0.3), (a0, a1, o1 - 0.3, o1), (a0, a0 + 0.3, o0, o1), (a1 - 0.3, a1, o0, o1)):
            p.append(part(s.box(*b), 22.1, 23.1))
        for i in range(na + 1):
            a = a0 + (a1 - a0 - 0.5) * i / na
            p.append(part(s.box(a, a + 0.5, o1 - 0.5, o1), 0, z))
            for o in (o0, o1 - 0.5):
                p.append(part(s.box(a, a + 0.5, o, o + 0.5), 23.1, 25))
        for i in range(1, no):
            o = o0 + (o1 - o0 - 0.5) * i / no
            for a in (a0, a1 - 0.5):
                p.append(part(s.box(a, a + 0.5, o, o + 0.5), 23.1, 25))
        # The roof in four pieces round its opening (a part cannot have a hole).
        x0, x1, y0, y1 = hole
        for b in ((a0, a1, o0, y0), (a0, a1, y1, o1), (a0, x0, y0, y1), (x1, a1, y0, y1)):
            p.append(part(s.box(*b), 25, 25.5))

    tower(0, 20.8, 0.7, 16.2, (6, 18.5, 5.5, 10), 4, 3, 4.1)
    tower(31, 40.3, 0.7, 16.2, (33.5, 38.5, 5, 10), 2, 3, 7.5)
    p.append(part(s.box(20.8, 31, 0.7, 8), 0, 7.6))     # the low link
    # Its mark: the two towers under their open roofs.
    mark = ['#######.###',
            '#.#.#.#.#.#',
            '#######.###',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#######.###',
            '###########',
            '#.#.#.#.#.#']
    o = s.ring([(0, 0.7), (40.3, 0.7), (40.3, 16.2), (31, 16.2), (31, 8), (20.8, 8), (20.8, 16.2), (0, 16.2)])
    return {'o': [o], 'p': p, 'v': 40, 'g': mark}
