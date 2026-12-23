"""MIMA, Middlesbrough Institute of Modern Art, Centre Square, Middlesbrough (Erick van Egeraat associated architects,
built 2004 to 2006, opened January 2007).

The gallery stands on the south side of Centre Square, beside the Central Library to its west, and is known from the
square: a glass hall over 16 m high under a thin dark roof slab that oversails it, at the east end of the front; west
of it a lower box clad in white limestone; and at the north-west corner a glazed cafe box with a roof terrace behind a
glass balustrade and a small white cone on top. Behind the hall the galleries fill the rest of the plot, under flat
roofs. Sources: Wikipedia (architect, dates, roof terrace); architects' descriptions quoted by e-architect and
Dexigner (a glass hall over 16 m high; height 16.5 m, length 30 m, depth 20 m); Wikimedia Commons photographs
"Middlesbrough Institute of Modern Art - Mima 2013.jpg" and "Middlesbrough Institute of Modern Art - MIMA.jpg" (the
front from the north-west, hall, stone box and cafe box in one line), "MIMA exterior, Middlesbrough.jpg" (the hall from
the north-east, its blank white east end wall, the stone box beyond) and "MIMA - geograph.org.uk - 3189026.jpg";
Esri World Imagery, which shows one flat roof on the main block and the light deck of the terrace at the north-west.

OpenStreetMap's outline (way 60953959, "Middlesbrough Institute of Modern Art") matches the roofs in the aerial view to
within about 3 m and is kept, simplified only at the small step in the east wall. Published: the hall 16.5 m high,
30 m long on the square and 20 m deep, which fits the outline's north front east of the stone box. Estimated from the
photographs: the roof slab 0.8 m thick with 2.5 m of overhang on the square and the east end; the stone box 14 m; the
cafe box 12.5 m with a 1.1 m balustrade and a 2.5 m cone; the galleries behind the hall 12 m, with a rooflight 0.8 m high where the aerial view shows one; the
ground storey of the stone box set back 2 m beside the hall, where the entrance is.

`along` runs a little south of east (bearing 97), along the front on Centre Square; `out` runs south-south-west, away
from the square, so the front is at out = -26, the hall's back at out = -6 and the south wall at out = 12.9. The
origin is the record's pin, which stands inside the building, in the galleries behind the hall.
"""

FRONT = -26.0      # the front on Centre Square
HALL = 16.5        # the glass hall, to the underside of the roof slab (published)


def draw(h):
    s = h.site(97)
    part = h.part
    outline = s.ring([
        (-26.0, -19.5), (-37.0, -19.9), (-39.8, -10.6), (-26.5, -9.7), (-26.5, -8.1), (-17.3, -8.1), (-17.2, 12.3),
        (17.4, 12.9), (17.3, -13.0), (19.5, -13.0), (19.5, -26.2), (-25.3, -26.0)])
    p = []
    # The galleries behind the hall, to the south wall.
    p.append(part(s.ring([(-17.3, -8.1), (-17.2, 12.3), (17.4, 12.9), (17.3, -13.0), (19.5, -13.0), (19.5, -6.0),
                          (-17.3, -6.0)]), 0, 12.0))
    # The glass hall on the square, 30 m by 20 m.
    p.append(part(s.box(-10.5, 19.5, FRONT, -6.0), 0, HALL))
    # Its roof slab, oversailing the square side and the east end, and running back over the stone box's top.
    p.append(part(s.box(-12.0, 22.0, FRONT - 2.5, -5.0), HALL, HALL + 0.8))
    # The white limestone box west of the hall: its ground storey set back at the entrance beside the hall, the
    # stone above carried over it.
    stone = [(-25.3, FRONT), (-10.5, FRONT), (-10.5, -6.0), (-17.3, -6.0), (-17.3, -8.1), (-26.5, -8.1),
             (-26.5, -9.7), (-26.0, -19.5)]
    p.append(part(s.ring([(-25.3, FRONT), (-15.5, FRONT), (-15.5, FRONT + 2.0), (-10.5, FRONT + 2.0)] + stone[2:]),
                  0, 4.0))
    p.append(part(s.ring(stone), 4.0, 14.0))
    # The glazed cafe box at the north-west corner, with its roof terrace.
    cafe = [(-26.0, -19.5), (-37.0, -19.9), (-39.8, -10.6), (-26.5, -9.7)]
    p.append(part(s.ring(cafe), 0, 12.5))
    # The terrace's glass balustrade, as thin rims on the front, the west side and against the stone box.
    p.append(part(s.ring([(-26.0, -19.5), (-37.0, -19.9), (-36.9, -19.6), (-26.0, -19.2)]), 12.5, 13.6))
    p.append(part(s.ring([(-37.0, -19.9), (-39.8, -10.6), (-39.5, -10.6), (-36.7, -19.6)]), 12.5, 13.6))
    p.append(part(s.ring([(-26.5, -9.7), (-39.8, -10.6), (-39.7, -10.9), (-26.5, -10.0)]), 12.5, 13.6))
    # The small white cone on the cafe roof.
    p.append(part(s.circle(-28.0, -18.0, 0.9, 16), 12.5, 15.0, 2.5, 'cone'))
    # The long rooflight over the galleries, seen in the aerial view.
    p.append(part(s.box(-9.0, -2.0, 4.0, 9.5), 12.0, 12.8))
    return {
        'o': [outline],
        'p': p,
        'v': 192,
        'g': [
            '#########..',
            '.#.#.#.#...',
            '.#.#.#.#...',
            '.#.#.#.###.',
            '.#.#.#.####',
            '.#.#.#.#..#',
            '.#.#.#.#..#',
            '.#.#.#.#..#',
            '###########',
        ],
    }
