"""Penang State Museum and Art Gallery, Farquhar Street, George Town: the white building of the former Penang Free School.

Plan: OpenStreetMap's outline, which agrees with Esri's aerial once the lean of the walls in it is allowed for. Shapes:
seven photographs on Flickr of the street front (north-north-east), of its west end and from the east. Two storeys
under a hipped tile roof behind a parapet; a pavilion with paired columns and a scrolled pediment comes forward near
the middle, a low arched porch stands forward near the east end, the west end has a pediment of its own, and a small
round turret with a copper-coloured dome stands on the roof behind the pavilion. No height is published: all are
estimated from the photographs, the parapet about 12.5 m, the pediments 16.2 m, the dome's top 19.6 m.
`along` runs east-south-east with the street front (bearing 115.6), `out` runs away from the street, both from the pin.
"""


def draw(h):
    s = h.site(115.6, 5.4204818, 100.338525)
    part = h.part
    p = []
    # The hall: ground storey, a cornice between the storeys, upper storey, parapet, and the roof behind it.
    p.append(part(s.box(-21, 21, -9, 9.2), 0, 6.0))
    p.append(part(s.box(-21.4, 21.4, -9.4, 9.4), 6.0, 6.5))
    p.append(part(s.box(-21, 21, -9, 9.2), 6.5, 11.4))
    p.append(part(s.box(-21.5, 21.5, -9.5, 9.5), 11.4, 11.9))
    for b in ((-21, 21, -9, -8.4), (-21, 21, 8.6, 9.2), (-21, -20.4, -9, 9.2), (20.4, 21, -9, 9.2)):
        p.append(part(s.box(*b), 11.9, 12.6))
    p.append(part(s.box(-20, 20, -8, 8.2), 11.9, 15.0, 3.1, 'hipped'))
    # The pavilion toward the street, a little taller, with its paired columns at the corners.
    p.append(part(s.box(-7, 0.6, -16, -9), 0, 6.0))
    p.append(part(s.box(-7.6, 1.2, -16.6, -9), 6.0, 6.6))
    p.append(part(s.box(-7, 0.6, -16, -9), 6.6, 12.0))
    p.append(part(s.box(-7.7, 1.3, -16.7, -9), 12.0, 12.7))
    for a0, a1 in ((-7.6, -5.9), (-0.5, 1.2)):
        p.append(part(s.box(a0, a1, -16.6, -15.9), 0, 6.0))
        p.append(part(s.box(a0, a1, -16.6, -15.9), 6.6, 12.0))
        p.append(part(s.box(a0 + 0.2, a1 - 0.2, -16.5, -15.3), 12.7, 14.1))
    p.append(part(s.box(-7, 0.6, -15.4, -8), 12.0, 14.4, 2.0, 'gabled'))
    # Its pediment: a stepped, scrolled wall.
    p.append(part(s.box(-5.9, -0.5, -16.4, -15.6), 12.7, 14.4))
    p.append(part(s.box(-4.8, -1.6, -16.4, -15.6), 14.4, 15.5))
    p.append(part(s.box(-3.9, -2.5, -16.4, -15.6), 15.5, 16.2))
    # The pediment on the west end.
    p.append(part(s.box(-21.4, -20.6, -5.5, 5.7), 12.6, 13.7))
    p.append(part(s.box(-21.4, -20.6, -2.9, 3.1), 13.7, 15.2))
    p.append(part(s.box(-21.4, -20.6, -1.1, 1.3), 15.2, 16.2))
    # The porch: one storey, a balustrade round its flat top.
    p.append(part(s.box(12.1, 19.1, -15.9, -9), 0, 5.8))
    p.append(part(s.box(11.8, 19.4, -16.2, -9), 5.8, 6.2))
    for b in ((12, 19.2, -16, -15.6), (12, 12.4, -16, -9), (18.8, 19.2, -16, -9)):
        p.append(part(s.box(*b), 6.2, 7.1))
    # The turret and its dome.
    p.append(part(s.circle(-2.7, -0.4, 1.6, 20), 12.4, 17.6))
    p.append(part(s.circle(-2.7, -0.4, 1.8, 20), 17.6, 19.6, 2.0, 'dome'))
    outline = [(20.9, 9.3), (21.0, -8.2), (19.1, -8.2), (19.1, -15.8), (12.1, -15.9), (12.1, -8.6), (0.6, -8.6), (0.6, -16.3),
               (-7.0, -16.3), (-7.1, -9.5), (-21.0, -9.5), (-21.1, 9.1)]
    mark = ['....#......',
            '...###..#..',
            '...###..#..',
            '..#####....',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.##.##.#.#',
            '#.##.##.#.#']
    return {'o': [s.ring(outline)], 'p': p, 'v': 190, 'g': mark}
