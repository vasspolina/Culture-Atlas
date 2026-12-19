"""MeetFactory, Ke Sklárně 3213/15, Praha 5 - Smíchov (a former factory hall by the railway; arts centre founded by
David Černý, opened 2001; the two red cars hanging on the east facade are his).

Sources: OpenStreetMap's footprints (way 50215369, named MeetFactory, 3 levels; way 50215368, the white block at its
south end that carries the house numbers 3213/15) and three photographs on Wikimedia Commons: "Ke Sklárně, pohled z
Nádražní.jpg" (the long east facade seen across the tracks), "MeetFactory, ulice Ke sklárně.jpg" (along the lane, the
white four-storey end block in front of the green hall) and "Pohled z Dobešky, křižovatka Lihovar.jpg" (from the hill
across the river: a low red roof over the green hall). No heights are published; all are estimated from the photographs
(storey counts, and the hanging cars, about 4.3 m long, as a scale): the green hall's three tall storeys about 11.5 m to
the cornice (its southern third has a heavier attic band, at most a metre higher, left out) and a low hipped roof seen
from the hill; the white block's four storeys about 13.5 m to the eaves under a gabled roof. The footprints are
OpenStreetMap's, with the small pilaster nubs left out.

`along` runs north up the railway (bearing 356.2) from the pin; `out` runs east, toward the tracks and the lane. The
east facade is at out = 12.5, the west at out = -8.9.
"""


def draw(h):
    s = h.site(356.2, 50.053247, 14.408179)
    part = h.part
    p = []
    # The green hall: three tall storeys under one low hipped roof; the cars hang on its east side.
    p.append(part(s.box(-33.9, 22.9, -9.0, 12.5), 0, 14.5, 2.5, 'hipped'))
    # Its north end, where the east corner is cut off on the slant.
    p.append(part(s.ring([(22.9, -9.3), (31.3, -9.6), (32.2, 6.9), (22.9, 12.2)]), 0, 14.5, 2.5, 'hipped'))
    # The stair block that stands out from the west side.
    p.append(part(s.ring([(-7.1, -8.9), (-7.1, -12.4), (2.8, -12.5), (2.7, -8.9)]), 0, 12.0))
    # The white end block on the lane (nos. 3213/15): four storeys under a gabled roof, ridge along the lane.
    p.append(part(s.ring([(-50.7, 12.9), (-51.0, -3.8), (-33.9, -3.8), (-33.5, 12.4)]), 0, 17.0, 3.5, 'gabled'))
    # Its low wing toward the west.
    p.append(part(s.ring([(-40.0, -3.8), (-40.0, -8.7), (-33.9, -8.8), (-33.9, -3.8)]), 0, 8.0))
    outline = [(-51.0, -3.8), (-44.0, -3.8), (-43.8, -1.1), (-40.8, -1.2), (-40.8, 0.2), (-40.0, 0.2), (-39.9, -8.7),
               (-33.9, -8.8), (-7.2, -8.9), (-7.1, -12.4), (2.8, -12.5), (2.7, -9.0), (31.3, -9.6), (32.2, 6.9),
               (22.9, 12.2), (-33.5, 12.5), (-50.7, 12.9)]
    o = s.ring(outline)
    # Its mark: the east facade, the white gabled end block on the left, then the long hall with its three rows of
    # windows.
    mark = ['.#.........',
            '###........',
            '#####......',
            '###########',
            '#.##.#.#.#.',
            '###########',
            '#.##.#.#.#.',
            '###########',
            '#.##.#.#.#.',
            '###########']
    # Seen as from Nádražní, across the tracks: the camera looks west-northwest at the east facade.
    return {'o': [o], 'p': p, 'v': 280, 'g': mark}
