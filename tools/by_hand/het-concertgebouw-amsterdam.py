"""Het Concertgebouw, Concertgebouwplein 10, Amsterdam (Adolf Leonard van Gendt, built 1883 to 1886, opened 11 April
1888; renovated 1985 to 1988 with a glass annex and new entrance by Pi de Bruijn).

The pin stands in Van Baerlestraat, about 80 m east of the hall. OpenStreetMap outlines the building (way 46696080,
named Concertgebouw, Wikidata Q849957) and splits it into twelve parts, mostly rectangles square to one axis: that
outline is kept, and the parts' positions are taken from it. Heights come from frontal photographs of the front on
Museumplein on Wikimedia Commons ("Concertgebouw in Amsterdam April 2015.jpg", "Amsterdam - Het Concertgebouw
(30299820055).jpg", "Batiment Royal Concert - Amsterdam (NL32) - 2024-11-25" 2 to 4, one of them from the north-east
corner) and an Esri aerial image. Published: the Grote Zaal 44 m by 28 m inside (Wikipedia), which matches the 28 m
by 46 m gabled part OpenStreetMap draws over it. Estimated, scaled by the 52.7 m width of the front: the cornice and
balustrade of the front and side ranges at 15.9 m; the portico's lower storey to 7.6 m, six columns to 15.5 m, its
entablature to 17.7 m and pediment to 23.6 m; the hall's walls to 19.5 m and the ridge to 26 m, with the gilded lyre
on its front gable to 29 m; the four corner towers 8 m square, walls to 19 m and slate mansards to 22.5 m (crests and
finials left off). The oval block at the back (13 m, its inner drum 24 m) keeps OpenStreetMap's rings and heights;
the glass gallery along the south side (14 m) is OpenStreetMap's; the low south strip and the south-west wing (5 m
and 9 m) are estimates from the aerial image.
`along` runs north-north-west along the front, from its south corner (0) to its north corner (52.7); `out` runs
east-north-east out of the front towards Museumplein, so the front is at out = 0 and the building at negative out.
"""


def draw(h):
    s = h.site(336.5, 52.3561821, 4.8796586)       # the front's south corner, at the foot of the south tower
    part = h.part
    p = []
    # The main body: the front range, the north side range and the back, under the balustrade at 15.9 m.
    p.append(part(s.box(10.6, 52.8, -53.0, 0), 0, 15.9))
    p.append(part(s.box(7.5, 10.6, -8.0, 0), 0, 15.9))
    p.append(part(s.box(10.6, 41.7, -64.2, -53.0), 0, 14.0))
    # The Grote Zaal: tall brick walls and a long gabled roof, its gable standing above the portico.
    p.append(part(s.box(11.8, 40.4, -49.7, -4.0), 0, 26.0, 6.5, 'gabled'))
    # The gilded lyre on the hall's front gable.
    p.append(part(s.box(25.4, 26.9, -4.6, -3.6), 26.0, 29.0))
    # The portico on Museumplein: a solid lower storey with three arches, six columns (paired at the ends), the
    # entablature with the name, and the sculpted pediment.
    p.append(part(s.box(17.5, 34.7, 0, 3.2), 0, 7.6))
    for a in (16.4, 18.4, 22.6, 26.8, 31.1, 33.8):
        p.append(part(s.circle(a, 2.2, 0.55, 12), 7.6, 15.5))
    p.append(part(s.box(17.0, 35.2, -1.0, 3.2), 15.5, 17.7))
    ped = part(s.box(17.0, 35.2, -2.0, 3.2), 17.7, 23.6, 5.9, 'gabled')
    ped[6] = 1                                      # the ridge runs back from the front, across the long side
    p.append(ped)
    # The four corner towers, with slate mansards.
    for a0, a1, o0, o1 in ((0, 7.5, -8.0, 0), (44.7, 52.7, -7.6, 0), (0.1, 7.6, -53.5, -45.5), (44.7, 52.8, -53.2, -45.2)):
        p.append(part(s.box(a0, a1, o0, o1), 0, 19.0))
        p.append(part(s.box(a0 + 0.3, a1 - 0.3, o0 + 0.3, o1 - 0.3), 19.0, 22.5, 3.5, 'mansard'))
    # Two low bays on the north side.
    p.append(part(s.box(52.7, 55.0, -14.8, -6.7), 0, 5.0))
    p.append(part(s.box(52.8, 55.1, -45.2, -37.1), 0, 5.0))
    # Pi de Bruijn's glass gallery along the south side, with a low glazed strip in front of it.
    p.append(part(s.box(0, 10.6, -64.4, -8.0), 0, 14.0, 4.0, 'gabled'))
    p.append(part(s.box(-3.5, 0, -51.7, -3.1), 0, 5.0))
    # The south-west wing at the back, flat-roofed, and the small block at the north-west corner.
    p.append(part(s.ring([(-3.4, -51.7), (-14.5, -73.2), (0.2, -80.4), (0.3, -73.6), (11.3, -73.5), (11.3, -64.4),
                          (0, -64.4), (0, -51.7)]), 0, 9.0))
    p.append(part(s.box(39.5, 46.2, -71.2, -53.0), 0, 11.0))
    # The oval block at the back: a low ring and a taller drum with a shallow dome, as OpenStreetMap draws them.
    oval_out = [(10.7, -64.4), (12.9, -69.9), (16.8, -74.7), (23.5, -77.1), (29.7, -77.1), (36.3, -74.4), (40.5, -70.1),
                (41.7, -64.2), (40.2, -58.0), (36.2, -53.5), (29.9, -51.1), (23.1, -51.1), (16.7, -53.8), (12.5, -58.3)]
    p.append(part(s.ring(oval_out), 0, 13.0, 2.0, 'dome'))
    oval_in = [(37.2, -64.3), (36.1, -60.8), (33.6, -57.7), (29.6, -55.7), (23.5, -55.8), (19.6, -57.5), (16.4, -60.9),
               (15.5, -64.3), (16.5, -67.7), (19.4, -71.2), (23.6, -72.8), (29.1, -73.0), (34.0, -71.0), (36.4, -67.7)]
    p.append(part(s.ring(oval_in), 13.0, 24.0, 3.0, 'dome'))
    # The ground it covers, as OpenStreetMap outlines it (the oval's curve simplified).
    o = s.ring([(7.5, 0.0), (0.0, 0.0), (0.0, -7.9), (-3.5, -3.1), (-3.4, -51.7), (-8.8, -62.0), (-14.5, -73.2),
                (-8.9, -75.9), (0.2, -80.4), (0.3, -73.7), (5.9, -73.6), (11.3, -73.5), (11.3, -71.3), (13.9, -71.2),
                (16.8, -74.7), (23.5, -77.1), (29.7, -77.1), (36.3, -74.4), (39.5, -71.2), (45.9, -71.2), (45.9, -65.0),
                (46.3, -65.0), (46.2, -53.2), (52.8, -53.2), (52.8, -45.2), (55.1, -45.2), (55.1, -37.1), (52.8, -37.1),
                (52.7, -14.8), (55.0, -14.8), (54.9, -6.7), (52.7, -6.7), (52.7, 0.3), (44.7, 0.4), (44.7, -0.1),
                (34.8, -0.2), (34.7, 4.0), (17.5, 4.1), (17.5, -0.3), (7.6, -0.4)])
    # Its mark: the lyre on the gable, the pediment between the two towers, the columns of the front.
    mark = ['.....#.....',
            '....###....',
            '.#.#####.#.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Museumplein, as in the photographs: the camera looks west-south-west at the front.
    return {'o': [o], 'p': p, 'v': 246, 'g': mark}
