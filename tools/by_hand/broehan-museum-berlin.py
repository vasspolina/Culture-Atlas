"""Broehan-Museum, Schlossstrasse 1a, Berlin-Charlottenburg: the long former barracks block beside the Stueler building,
now the museum of Art Nouveau, Art Deco and Functionalism.

A plain rendered block of three storeys on a basement, 55 m along the street, with a four-storey middle that stands up
above it, a pavilion behind each end, and very low hipped roofs behind the cornices.

Measured: the outline from OpenStreetMap (way 93942770); the heights from the state's open 3D building model (LoD2,
basemap.de): ends 16.4 to 17.8 m, middle 21.1 m.
Estimated: how the ends' height divides between cornice (16.5 m) and roof (17.7 m), the middle's cornice (20.7 m), the
depth of the cornices, the basement plinth. The low hips are seen in Esri's aerial photograph; the model has them flat.
Seen: the street front, its north corner, the court side with the middle's back.

`along` runs south with the street (bearing 175.2), `out` runs west to the court; the street front is at out -14.
"""


def draw(h):
    s = h.site(175.2, 52.51867, 13.29534)
    part, box = h.part, s.box
    p = []

    def block(a0, a1, o0, o1, eave, roof, c=.45):
        p.append(part(box(a0, a1, o0, o1), 0, eave - .5))
        p.append(part(box(a0 - c, a1 + c, o0 - c, o1 + c), eave - .5, eave))
        if roof:
            p.append(part(box(a0, a1, o0, o1), eave, eave + roof, roof, 'hipped'))

    block(-25.7, -6.2, -13.75, .1, 16.5, 1.2)       # north end
    block(-25.7, -14.6, .1, 10.2, 16.5, .9)         # its pavilion on the court
    block(10.3, 29.7, -13.8, .1, 16.5, 1.2)         # south end
    block(18.5, 30, 5.2, 16.6, 16.5, 1)             # its pavilion
    p.append(part(box(19.4, 24.8, .1, 5.2), 0, 16.4))
    block(-6.2, 10.3, -14.5, 6.6, 20.7, 1.1, .6)    # the middle
    p.append(part(box(-.1, 4.2, 6.6, 7.3), 0, 20.2))
    p.append(part(box(-26.5, -25.7, -5.5, 2.5), 0, 15.9))
    # The plinth, and the string course over the ground floor that runs round the street front.
    p.append(part(box(-25.9, 29.9, -14.05, -13.7), 0, 2.1))
    p.append(part(box(-6.4, 10.5, -14.8, -14.5), 0, 2.1))
    p.append(part(box(-25.9, 29.9, -14.0, -13.7), 6.6, 6.95))
    p.append(part(box(-6.4, 10.5, -14.75, -14.5), 6.6, 6.95))

    outline = s.ring([(29.7, -13.8), (29.8, 2.8), (30, 16.6), (18.5, 16.6), (18.5, 5.2), (19.4, 5.2), (19.4, .1), (10.3, .1), (10.3, 6.6),
                      (4.2, 6.6), (4.2, 7.3), (-.1, 7.3), (-.1, 6.6), (-6.2, 6.6), (-6.2, .1), (-14.6, .1), (-14.6, 10.2), (-25.7, 10.2),
                      (-25.7, 2.5), (-26.5, 2.5), (-26.5, -5.5), (-25.7, -5.5), (-25.7, -13.75), (-6.2, -13.75), (-6.2, -14.5), (10.3, -14.5), (10.3, -13.8)])
    # The street front: the raised middle and the rows of windows.
    mark = ['...#####...',
            '...#.#.#...',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 240, 'g': mark}
