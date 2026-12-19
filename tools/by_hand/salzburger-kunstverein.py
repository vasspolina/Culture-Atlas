"""Künstlerhaus Salzburg, Hellbrunner Straße 3: home of the Salzburger Kunstverein.

Hyazinth Michel, built 1884-1885 for the Kunstverein (which took it over on 1 August 1885); a Gründerzeit exhibition house
with a top-lit hall on the raised ground floor ringed by artists' studios. In 1971-1974 the hall ceiling was lowered for
six new studios; Café Cult added 1995-1999 (Elsa Prochazka), renovation finished 2001. The building is known from
Hellbrunner Straße (south-west): a red rendered front on a rusticated stone plinth, a three-bay centre risalit with a
columned portal, a broad flight of steps and a segmental arched attic with a lunette under the name, lower two-bay links,
and at each end a corner pavilion with an attic and a low hipped roof; behind them a dark glazed clerestory box rises over
the hall.

Sources: German Wikipedia (architect, dates, alterations); OpenStreetMap way 38050817 (outline, Q1797144) and the steps way
608446884; four Commons photographs (Künstlerhaus Salzburg 2014.jpg, Künstlerhaus Salzburg.JPG, Künstlerhaus, Salzburg
03.jpg and Künstlerhaus, Salzburg.jpg: the street front straight on, from the south-east and from the west). Published:
nothing in metres. Estimated from the straight-on photograph, scaled by the 14.2 m risalit OpenStreetMap gives: plinth
about 2.3 m; link cornices about 10 m; risalit outer bays about 12.6 m and the arched centre about 13.3 m; corner
pavilions about 11.8 m with roofs to 13.3 m; the clerestory box about 12.6 m; portal about 8.6 m. Estimated from the
photographs' bay counts: pavilions 9.2 m and links 5.2 m along the front, pavilions 11 m deep. Not seen in any
photograph: the rear (north-east), drawn at 10 m with a low roof, its canted projection from OpenStreetMap at 9.5 m.

Frame: `along` runs NW (bearing 307) from the south corner of the building, along the street front; `out` runs NE
(bearing 37) into the building, so the front and its steps lie at negative `out`. The outline is OpenStreetMap's.
"""


def draw(h):
    s = h.site(307, 47.796643, 13.054846)
    P = h.part
    p = [
        # the main block at link height, flat behind the parapet
        P(s.box(0, 43.2, 0, 25.2), 0, 10),
        # the rear half under a low roof, and the canted rear projection
        P(s.box(0, 43.2, 11, 25.2), 10, 11.4, 1.4, 'hipped'),
        P(s.ring([(7.2, 25.1), (36.1, 25.2), (32.7, 28.5), (10.4, 28.4)]), 0, 9.5, 1, 'hipped'),
        # corner pavilions with attics and low hipped roofs
        P(s.box(0, 9.2, 0, 11), 0, 13.3, 1.5, 'hipped'),
        P(s.box(34, 43.2, 0, 11), 0, 13.3, 1.5, 'hipped'),
        # the centre risalit, its arched centre attic and the columned portal
        P(s.box(14.4, 28.65, -3.5, 11), 0, 12.6),
        P(s.box(17.35, 25.75, -3.5, 8), 12.6, 13.3),
        P(s.box(19.1, 24, -4.9, -3.5), 0, 8.6),
        # the flight of steps up to the raised ground floor
        P(s.box(17.6, 25.5, -6.2, -4.9), 0, 1.8),
        P(s.box(17.3, 25.8, -8, -6.2), 0, 1.2),
        P(s.box(17, 26.1, -10.5, -8), 0, 0.6),
        # the glazed clerestory box over the hall
        P(s.box(9.6, 33.6, 7, 20), 0, 12.6),
    ]
    o = [s.ring([(0, 0), (14.4, 0), (14.4, -3.6), (17.3, -3.5), (17.4, -5.1), (25.8, -4.9), (25.7, -3.5), (28.7, -3.5),
                 (28.6, 0.3), (43, 0.3), (43.3, 25.2), (36.1, 25.2), (32.7, 28.5), (10.4, 28.4), (7.2, 25.1),
                 (0, 25)])]
    g = [
        '....###....',
        '...#####...',
        '##.#####.##',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '#####.#####',
        '####...####',
    ]
    return {'o': o, 'p': p, 'v': 37, 'g': g}
