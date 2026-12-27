"""Museo Taller Luis Nishizawa, Nicolás Bravo Norte 305, Toluca: an old two-storey town house with a plain front, a small
curved crest in the middle of its parapet, and two courts, the front one under a glass roof.

From photographs of the street front (whichmuseum.com, Flickr), a press photograph of the glazed court (La Razón) and Esri World
Imagery from above. The outline, the courts, the skylight strip and the white roofs are measured on the aerial view;
OpenStreetMap does not map the house. The line of the north wall and how far the house runs back past the second court are
read from the roofs and could be wrong by some metres. No height is published: the front (9 m) is scaled from its door.
Its neighbour to the south is the Museo Felipe Santiago Gutiérrez, drawn in its own file in the same frame.
Metres east and north of 19.293347, -99.657911, the frame the three museums on this street share.
"""


def draw(h):
    s = h.site(90, 19.293347, -99.657911)
    part = h.part

    def ring(pts):                      # given as (east, north)
        return s.ring([(e, -n) for e, n in pts])

    def box(e0, e1, n0, n1):
        return s.box(e0, e1, -n1, -n0)

    WALL, ROOF = 8.9, 8.3
    p = [part(ring([(8.5, 17.3), (8.0, 36.7), (1.6, 36.8), (1.6, 17.6)]), 0, ROOF),        # the street range
         part(ring([(1.6, 31.4), (1.6, 36.8), (-29.4, 37.4), (-29.4, 31.4)]), 0, ROOF),    # the north range
         part(ring([(1.6, 17.6), (1.6, 22.2), (-29.4, 22.2), (-29.4, 19.6)]), 0, ROOF),    # the south range
         part(box(-16.2, -10.4, 22.2, 31.4), 0, ROOF),                                     # between the courts
         part(box(-31.5, -29.4, 19.6, 37.4), 0, ROOF)]                                     # behind the second court
    # The front court under its glass roof; the white roof over the east end of the second court.
    p += [part(box(-10.4, 1.6, 22.2, 31.4), 0, 8.6), [[box(-10.4, 1.6, 22.2, 26.8)], 8.6, 9.4, 0.8, 'skillion', 180, 0],
          [[box(-10.4, 1.6, 26.8, 31.4)], 8.6, 9.4, 0.8, 'skillion', 0, 0], part(box(-20.0, -16.2, 24.5, 31.4), 0, 7.6)]
    # The skylights in the roofs.
    for e, n in ((-1, 34.4), (-5.6, 34.4), (-10, 34.4), (-14.4, 34.4), (-19.4, 34.4), (4, 33.4), (4, 30), (4, 25), (-0.5, 20.6), (-5.5, 20.6), (-9.2, 20.6)):
        p.append(part(box(e - 0.8, e + 0.8, n - 0.8, n + 0.8), ROOF, 8.7))

    def x(n):                           # the front's line at a given north
        return 8.5 - (n - 17.3) * 0.5 / 19.4

    def front(n0, n1, lo, hi, d, back=0):       # something standing out from the front by d
        return part(ring([(x(n0) - back, n0), (x(n0) + d, n0), (x(n1) + d, n1), (x(n1) - back, n1)]), lo, hi)

    # The parapet with its cornice, and the crest in the middle, cut in steps.
    p += [front(17.3, 36.7, ROOF, WALL, 0, 0.5), front(17.3, 36.7, WALL, 9.05, 0.25, 0.5)]
    for half, lo, hi in ((2.0, 9.05, 9.4), (1.3, 9.4, 9.8), (0.6, 9.8, 10.1)):
        p.append(front(27 - half, 27 + half, lo, hi, 0.1, 0.4))
    # The plinth, the frames of the three balcony windows, the big door at the south end and the two windows below.
    p.append(front(17.3, 36.7, 0, 1.3, 0.08))
    for n in (20.6, 27.0, 33.2):
        p += [front(n - 0.9, n + 0.9, 5.1, 7.6, 0.15), front(n - 1.1, n + 1.1, 4.8, 5.1, 0.5)]
    p.append(front(18.7, 22.5, 0, 3.4, 0.2))
    for n in (27.0, 33.2):
        p.append(front(n - 0.8, n + 0.8, 1.5, 3.6, 0.15))
    o = [ring([(8.5, 17.3), (8.0, 36.7), (-31.5, 37.4), (-31.5, 19.6), (1.6, 17.6)]), box(-29.4, -20.0, 22.2, 31.4)]
    # Its mark: the crest over a plain front, three windows above, the big door to the left below.
    mark = ['.....#.....',
            '....###....',
            '###########',
            '##.##.##.##',
            '##.##.##.##',
            '###########',
            '#..########',
            '#..##.##.##',
            '#..########']
    # The front faces east; the photographs take it from the south: the camera looks west-northwest.
    return {'o': o, 'p': p, 'v': 295, 'g': mark}
