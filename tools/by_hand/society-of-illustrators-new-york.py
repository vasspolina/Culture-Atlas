"""Society of Illustrators (Museum of Illustration), 128 East 63rd Street, New York: a carriage house of 1875, turned into a
dwelling in 1908, the Society's own house since 1939 (illustrationhistory.org, eastsidefeed.com).

A narrow flat-fronted house of five storeys, three windows wide, between taller neighbours, with a low rear part over the
rest of the lot. The Society has the whole house: galleries, dining room, bar.

Measured, from NOAA's laser scan of 2017 (folder 9306), in metres above the sidewalk at the door: roof 18.1 in front, 17.6
at the back, front parapet 18.4, rear part 6.6. Outline from OpenStreetMap (way 266236235), which agrees with the scan.
Not certain: on the rear roof the scan shows something uneven, about 2.5 m high, along the back wall. No photograph shows it (a
planted trellis or a shed) and it is left out, as are the red awning, cornices, the small balcony, flags and roof hatches.

`along` runs west-north-west with the street (bearing 299), `out` runs to the street.
"""


def draw(h):
    s = h.site(299, 40.7646, -73.967)
    part, box = h.part, s.box
    E, W = -4.7, 2.8
    p = [
        part(box(E, W, 14.5, 29.9), 0, 18.1),
        part(box(E, W, 8, 14.5), 0, 17.6),
        part(box(E, W, 29.5, 29.9), 18.1, 18.4),
        part(box(E, W, -.6, 8), 0, 6.6),
    ]
    # The front: attic windows, square windows, three arches, small windows, the door between two windows.
    mark = ['#########',
            '#.#.#.#.#',
            '#########',
            '#.#.#.#.#',
            '#.......#',
            '#.#.#.#.#',
            '#.#.#.#.#',
            '#########',
            '#.#.#.#.#',
            '#...#...#',
            '#.#.#.#.#']
    return {'o': [box(E, W, -.6, 29.9)], 'p': p, 'v': 215, 'g': mark}
