"""Museo Bagatti Valsecchi, Milan: the Neo-Renaissance town house of the brothers Fausto and Giuseppe Bagatti Valsecchi, 1880s.

The house runs through the block from via Santo Spirito 10 to via Gesu' 5, round two courtyards. Its signature is on the
via Santo Spirito side: a loggia of three arches on coupled columns, over an open portico, joins two taller brick wings and
carries a terrace with a balustrade and two statues.

Measured: the outline and both courts from OpenStreetMap; which roofs are tiled, flat or terraced from Esri's aerial picture.
Seen in photographs: the loggia, and the first court from two sides (Flickr, dilei.it). The street front on via Gesu' was
found in no open photograph: that end is drawn from above only, as plain walls.
Estimated: every height. The storeys are scaled from the court (a stone ground floor of about 6 m, two brick floors over
it), and the roofs further back are set level with them.

`along` runs north-east with the two streets; `out` runs south-east, from via Santo Spirito to via Gesu'.
"""


def draw(h):
    s = h.site(53, 45.469686, 9.19469)
    part = h.part
    g, t, e = 6.0, 12.4, 16.5         # top of the stone storey, the terrace, the eaves of the wings
    west = [(-19.2, -17.5), (-5.0, -17.8), (-4.8, -8.1), (-3.9, 0.6), (-7.9, 0.3), (-19.6, -0.8), (-19.9, -5.2), (-17.8, -5.0)]
    east = [(4.2, -17.9), (19.3, -18.2), (19.5, -9.3), (4.7, -8.7)]
    link = [(4.7, -8.7), (19.5, -9.3), (19.7, -5.3), (14.3, -4.9), (15.0, 1.0), (5.5, 1.7)]
    mid = [(-7.8, 1.9), (15.0, 1.0), (19.5, 0.9), (20.1, 7.4), (12.8, 7.9), (13.0, 15.2), (-6.0, 15.8), (-6.0, 9.3), (-7.7, 9.3)]
    p = [part(s.ring(west), 0, e - 0.9),
         part(s.ring([(-19.6, -18.2), (-4.5, -18.5), (-4.2, -8.1), (-3.4, 0.6), (-7.9, 0.3), (-19.6, -0.8), (-19.9, -5.2), (-18.0, -5.0)]), e - 0.9, e),
         part(s.ring([(-19.6, -18.2), (-4.5, -18.5), (-3.6, 0.4), (-18.4, -0.6)]), e, e + 2.6, 2.6, 'hipped'),
         part(s.ring(east), 0, e - 0.9),
         part(s.ring([(3.7, -18.6), (19.3, -18.9), (19.5, -9.0), (4.2, -8.4)]), e - 0.9, e),
         [[s.ring([(3.7, -18.6), (19.3, -18.9), (19.5, -9.0), (4.2, -8.4)])], e, e + 2.4, 2.4, 'gabled', 53, 0],
         part(s.ring(link), 0, 14.5),
         part(s.ring(mid), 0, e - 0.6),
         part(s.ring([(-7.8, 1.9), (13.4, 1.0), (13.0, 15.2), (-6.0, 15.8)]), e - 0.6, e + 1.8, 2.4, 'hipped'),
         # Round the second court: a narrow range on each side, the front on via Gesu' with its set-back attic.
         part(s.ring([(-6.0, 15.8), (-2.1, 15.6), (-1.7, 27.2), (-5.9, 27.4)]), 0, 15.0),
         part(s.ring([(8.0, 15.3), (13.0, 15.2), (13.4, 26.2), (8.5, 26.4)]), 0, 13.5),
         part(s.ring([(-5.9, 27.4), (13.4, 26.2), (13.7, 36.7), (-5.9, 37.9)]), 0, 15.5),
         [[s.ring([(-5.9, 30.4), (13.5, 29.2), (13.7, 37.0), (-5.9, 38.2)])], 15.5, 17.6, 2.1, 'gabled', 53, 0],
         part(s.ring([(-3.5, 27.6), (11.5, 26.7), (11.6, 30.0), (-3.4, 30.9)]), 15.5, 18.4)]
    # The portico and the loggia over it, open to the street and to the court.
    o0, o1 = -16.6, -8.3
    p += [part(s.box(-5.0, 4.5, o0, o1), g - 1.2, g + 0.3),
          part(s.box(-5.0, 4.6, o1, o1 + 1.4), g - 0.4, g + 1.1),           # the balcony on the court
          part(s.box(-5.0, 4.5, o0, o1), 10.6, t),
          part(s.box(-5.0, 4.5, o0 - 0.3, o0 + 0.1), t, t + 1.0), part(s.box(-5.0, 4.5, o1 - 0.1, o1 + 0.3), t, t + 1.0)]
    for o in (o0 + 0.4, o1 - 0.4):
        for a in (-4.4, -1.9, 1.4, 3.9):
            p.append(part(s.circle(a, o, 0.4, 10), 0, g - 1.2))
        for a in (-4.6, -2.0, -1.3, 0.8, 1.5, 4.1):
            p.append(part(s.circle(a, o, 0.24, 8), g + 0.3, 9.4))
        for a, w in ((-4.6, 0.4), (-1.65, 0.75), (1.15, 0.75), (4.1, 0.4)):   # the springing of the arches
            p.append(part(s.box(a - w, a + w, o - 0.35, o + 0.35), 9.4, 10.6))
    for a in (-1.65, 1.15):
        p.append(part(s.circle(a, o1 + 0.1, 0.35, 8), t + 1.0, t + 3.0))
    ring = s.ring([(-19.2, -17.5), (-5.0, -17.8), (4.2, -17.9), (19.3, -18.2), (19.7, -5.3), (14.3, -4.9), (15.0, 1.0), (19.5, 0.9), (20.1, 7.4),
                   (12.8, 7.9), (13.7, 36.7), (3.2, 37.4), (-5.9, 37.9), (-6.0, 9.3), (-7.7, 9.3), (-7.9, 0.0), (-19.6, -0.8), (-19.9, -5.2), (-17.8, -5.0)])
    # Its mark: the loggia of three arches between the two wings, statues on the terrace, the portico below.
    mark = ['##.......##',
            '##.#...#.##',
            '##.#...#.##',
            '###########',
            '###########',
            '##..#.#..##',
            '##.##.##.##',
            '##.##.##.##',
            '###########',
            '##.##.##.##',
            '##.##.##.##']
    # From via Santo Spirito, over the loggia into the court.
    return {'o': [ring], 'p': p, 'v': 150, 'g': mark}
