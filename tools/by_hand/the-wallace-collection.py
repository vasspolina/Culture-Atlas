"""The Wallace Collection, Hertford House, Manchester Square, London (built 1776 to 1788 as Manchester House for the
4th Duke of Manchester; remodelled for Sir Richard Wallace by Thomas Ambler, 1872 to 1882, who refaced it in red
brick, added storeys to the wings, the porte-cochere on the square and the top-lit galleries at the back; the inner
courtyard roofed in glass in 2000).

The house fills an island block on the north side of the square, between Spanish Place (west), George Street (north)
and Manchester Street (east), with a carriage drive in front. Sources: the OpenStreetMap outline of the block
(way 83488820, "The Wallace Collection"), which matches the aerial view and is kept as it is, porch included; an
oblique aerial view (Esri World Imagery), which shows the ranges round the glass-roofed court; and photographs on
Wikimedia Commons ("Wallace Collection across Manchester Square.jpg", "Hertford House Wallace Collection.jpg",
geograph 4780981 and 5349589): the front on the square, three storeys (a rusticated stone ground floor, two brick
floors) under a balustrade, a slate roof and chimneys behind it, the one-storey porch with a balcony and above it a
pedimented bay window; along Spanish Place the side of the front range at the same height, then the back ranges a
little lower.

Published: the dates and the plan of a house round a court. Plan positions come from the mapped outline (about 37.6 m
on the square by 57 m deep). Estimated from the photographs (the front about 2.2 times as wide as it is high to the
balustrade): the front range 17 m to the balustrade, its roof to 20.5 m, chimneys to 22.5 m, the porch 6.5 m, the bay
window to 12 m. Estimated from the aerial view: the front range 19 m deep, the side ranges about 5.5 and 7 m wide,
the north range (the Great Gallery, with its long roof light) 10 m deep; the back ranges 15.5 m, the court's glass
roof at 13.5 m.

`along` runs east-north-east (bearing 72.6) along the front on the square, from the west corner on Spanish Place
(along = 0) to Manchester Street (along = 37.6); `out` runs south-south-east, towards the square, so the front is at
out = 0, the porch reaches out = 6.5 and George Street is at out = -57. The pin stands on the court.
"""

FRONT = 17.0     # the front range to the balustrade
BACK = 15.5      # the ranges round the court
COURT = 13.5     # the court's glass roof


def draw(h):
    s = h.site(72.6, 51.517221, -0.1531823)
    part = h.part

    # The block's edges, from the mapped outline: they lean a little from square.
    def west(o):
        return -0.2 * o / 57.3

    def east(o):
        return 37.4 - 0.4 * o / 56.6

    def back(a):
        return -57.3 + 0.7 * a / 37.6

    def band(o0, o1):
        """The full width of the block between two depths."""
        return s.ring([(west(o0), o0), (east(o0), o0), (east(o1), o1), (west(o1), o1)])

    outline = s.ring([(0.0, 0.0), (15.4, 0.0), (15.4, 6.5), (21.0, 6.5), (20.9, 0.2), (37.4, 0.0), (37.8, -56.6),
                      (0.2, -57.3)])
    p = []
    # The front range on the square: three storeys under the balustrade, a hipped slate roof behind it.
    p.append(part(band(-19.0, 0.0), 0, FRONT))
    p.append(part(s.ring([(west(-18) + 1.2, -18.0), (east(-18) - 1.2, -18.0), (east(-1) - 1.2, -1.0),
                          (west(-1) + 1.2, -1.0)]), FRONT, 20.5, 3.5, 'hipped'))
    # Chimney stacks on the front range.
    for a in (3.5, 7.0, 15.0, 22.5, 34.0):
        p.append(part(s.box(a - 0.6, a + 0.6, -11.0, -8.5), FRONT, 22.5))
    # The porte-cochere with its balcony, and the pedimented bay window above it.
    p.append(part(s.box(15.4, 21.0, 0.0, 6.5), 0, 6.5))
    p.append(part(s.box(15.9, 20.5, 0.0, 1.6), 6.5, 12.0, 1.0, 'gabled'))
    # The side ranges round the court, along Spanish Place and Manchester Street.
    p.append(part(s.ring([(west(-47), -47.0), (5.5, -47.0), (5.5, -19.0), (west(-19), -19.0)]), 0, BACK))
    p.append(part(s.ring([(30.5, -47.0), (east(-47), -47.0), (east(-19), -19.0), (30.5, -19.0)]), 0, BACK))
    # The court under its glass roof.
    p.append(part(s.box(5.5, 30.5, -47.0, -19.0), 0, COURT))
    # The north range on George Street, the Great Gallery, with its long glazed roof light.
    p.append(part(s.ring([(0.2, back(0.2)), (37.8, back(37.8)), (east(-47), -47.0), (west(-47), -47.0)]), 0, BACK))
    p.append(part(s.box(5.0, 31.0, -54.5, -48.5), BACK, 17.5, 2.0, 'gabled'))

    g = [
        '.#..#..#.#.',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.###.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###.....###',
        '###.#.#.###',
        '###.#.#.###',
    ]
    return {'o': [outline], 'p': p, 'v': 343, 'g': g}
