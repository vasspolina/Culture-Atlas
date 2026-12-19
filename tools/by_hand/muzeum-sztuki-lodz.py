"""Muzeum Sztuki in Lodz, ms1: the palace of Maurycy Poznanski, ul. Wieckowskiego 36 (probably Adolf Zeligson, 1896 to
1900; rear wing, orangery and outbuilding by Zeligson, 1902 to 1903; restored 2012).

The record covers two sites, ms1 and ms2 (a mill in Manufaktura, ul. Ogrodowa 19, 800 m to the north-west). This file
draws ms1: OpenStreetMap gives the museum's own Wikidata item (Q1141934) to the palace, and it is the museum's seat
and the home of Strzeminski's Neoplastic Room. The pin (51.7765, 19.4522) lies on ul. Legionow, between the two sites
and on neither; the palace stands at 51.7717, 19.4481, on the corner of Wieckowskiego and Gdanska.

The outline is OpenStreetMap's (way 104292250), simplified to half a metre, and it matches the 2020s aerial view: the
palace block on the street corner, a narrow strip running south from its west end, and the two-storey wing running
west-south-west along the garden. The palace is a neo-Renaissance block of three storeys on a high plinth, with an
attic frieze of oval windows, a balustrade, obelisks on the corners and figure groups over the middle of each street
front (photographs from Wieckowskiego, Gdanska and the crossing, Wikimedia Commons; heritage register, zabytek.pl).
No height is published: 21.3 m to the top of the balustrade is estimated from the storeys in the photographs
(plinth 1.5 m, three floors of about 5.3 m, attic and cornice 3.8 m), the obelisks 4 m above it. The rear strip
(15 m) and the garden wing (9 m, two storeys per the register) are estimates from the aerial view.

`along` runs east along the Wieckowskiego front from its west end (0) to the Gdanska corner (39.4); `out` runs south,
into the block, to the garden wing (out = 26 to 43).
"""


def draw(h):
    s = h.site(81.2, 51.7718678, 19.4478499)
    part = h.part
    # OpenStreetMap's outline, corner by corner, clockwise from the west end of the garden wing.
    outline = s.ring([(-45.9, 35.4), (-44.6, 42.9), (-41.1, 42.3), (-40.2, 41.4), (-29.8, 39.7), (-29.6, 40.7),
                      (-27.4, 39.8), (-27.4, 42.1), (-25.2, 43.6), (-22.3, 42.5), (-21.3, 40.8), (-22.1, 38.7),
                      (2.4, 34.0), (3.2, 33.5), (3.2, 32.2), (7.4, 32.4), (8.5, 31.6), (8.4, 29.1), (7.3, 28.2),
                      (6.3, 28.3), (6.2, 22.7), (5.3, 22.3), (5.2, 19.6), (6.6, 17.5), (13.2, 17.5), (13.7, 19.3),
                      (16.7, 19.5), (17.8, 18.8), (18.0, 14.0), (22.3, 14.3), (22.0, 18.9), (22.7, 19.6),
                      (38.7, 20.3), (39.4, 0.0), (0.0, 0.0), (-0.2, 25.7)])
    p = []
    # The palace block on the corner, to the top of the balustrade, with the small light well on its garden side.
    block = s.ring([(0.0, 0.0), (39.4, 0.0), (38.7, 20.3), (22.7, 19.6), (22.0, 18.9), (22.3, 14.3), (18.0, 14.0),
                    (17.8, 18.8), (16.7, 19.5), (13.7, 19.3), (13.2, 17.5), (6.6, 17.5), (5.2, 19.6), (0.0, 19.6)])
    p.append(part(block, 0, 21.3))
    # The main cornice, standing a little proud of the street fronts under the attic.
    p.append(part(s.ring([(-0.3, -0.6), (40.0, -0.6), (39.3, 20.6), (36.0, 20.5), (36.0, 19.9), (0.0, 19.9), (-0.3, 19.9)]),
                  18.4, 19.0))
    # The strip running south from the west end of the palace, to the garden wing.
    p.append(part(s.ring([(0.0, 19.6), (5.2, 19.6), (5.3, 22.3), (6.2, 22.7), (6.3, 28.3), (7.3, 28.2), (8.4, 29.1),
                          (8.5, 31.6), (7.4, 32.4), (3.2, 32.2), (3.2, 33.5), (2.4, 34.0), (-0.1, 34.5), (-0.2, 25.7)]),
                  0, 15.0))
    # The two-storey wing along the garden, and the low stair and terrace block on its garden side.
    p.append(part(s.ring([(-45.9, 35.4), (-0.2, 25.7), (-0.1, 34.5), (-22.1, 38.7), (-29.8, 39.7), (-40.2, 41.4),
                          (-41.1, 42.3), (-44.6, 42.9)]), 0, 9.0))
    p.append(part(s.ring([(-29.8, 39.7), (-22.1, 38.7), (-21.3, 40.8), (-22.3, 42.5), (-25.2, 43.6), (-27.4, 42.1),
                          (-27.4, 39.8), (-29.6, 40.7)]), 0, 5.0))
    # Obelisks on the four corners of the palace's roof.
    for a, o in ((0.7, 0.7), (38.7, 0.7), (38.1, 19.6), (0.7, 18.9)):
        p.append(part(s.circle(a, o, 0.6, 8), 21.3, 25.3, 4.0, 'cone'))
    # The figure groups over the middle of the Wieckowskiego front and of the Gdanska front.
    p.append(part(s.box(18.2, 21.2, 0.3, 1.8), 21.3, 24.3, 1.0, 'hipped'))
    p.append(part(s.box(37.2, 38.7, 8.6, 11.6), 21.3, 24.3, 1.0, 'hipped'))
    # Its mark: the palace front with its obelisks, figures, balustrade and three rows of arched windows.
    mark = ['#....#....#',
            '#...###...#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # From the crossing of Wieckowskiego and Gdanska, looking south-west: the long front on the right, Gdanska on the left.
    return {'o': [outline], 'p': p, 'v': 205, 'g': mark}
