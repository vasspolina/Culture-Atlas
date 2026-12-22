"""Foam Fotografiemuseum Amsterdam, Keizersgracht 609-613, Amsterdam (no. 609 rebuilt as Museum Fodor by Cornelis
Outshoorn, 1861-63; nos. 611 and 613 older canal houses with neck gables; joined into one museum by Benthem Crouwel,
reopened 2002).

The record is a museum organisation; by the organisation rule it is drawn as the building it occupies. Foam's address
is no. 609, but the museum is three canal houses on the north bank of the Keizersgracht: no. 609, the former warehouse
Carel Joseph Fodor left to the city, rebuilt behind a three-bay sandstone front under a straight cornice and
balustrade, with a top-lit picture hall behind; and nos. 611 and 613 to the east, which Fodor also owned and which
Benthem Crouwel took into the museum route (English Wikipedia, the architects' project page, Dutch Wikipedia
"Keizersgracht 609"). Sources: the footprints of the three houses in the Dutch building register (BAG, through PDOK;
OpenStreetMap maps no. 609 only and leaves nos. 611 and 613 blank), and their heights and roof faces in 3DBAG
(LoD 1.3 and 2.2 models of the three BAG buildings), checked against an 1860s photograph along the canal on Wikimedia
Commons ("Keizersgracht 607 (ged.), 609, 611 enz.", the stone front of 609 beside the tall gables of 611 and 613).

Published (3DBAG, above the ground, rounded): no. 609 front house roof 17.2 to 21.5 m, picture hall glass roof 11.3 to
13.4 m; no. 611 front house eaves 15.0 m and ridge 20.5 m, low court 11.6 m, rear house 16.3 m; no. 613 front house
eaves 15.1 m and ridge 20.6 m, low court 11.4 m, rear house 16.3 m. The depths where front house, court and rear
house meet are taken from the 3DBAG roof pieces. Estimated: the cornice and balustrade band of no. 609 (17 to 18.3 m),
the neck gables of 611 and 613 (about 4 m wide, standing just above the ridge), and the rear roofs, drawn flat where
3DBAG shows a mix of flat and short sloping faces.

`along` runs west along the canal front (bearing 283) from the east front corner of no. 613; `out` runs north into the
block, away from the water. No. 613 is along 0 to 7.4, no. 611 along 7.4 to 14.8, no. 609 along 14.8 to 22.4.
"""

RING_613 = [(0.2, 20.6), (0.3, 28.9), (7.9, 28.8), (7.4, -0.1), (0.0, 0.0)]
RING_611 = [(7.9, 28.8), (15.2, 28.7), (14.8, -0.2), (7.4, -0.1)]
RING_609 = [(15.2, 28.7), (15.2, 29.2), (22.8, 29.1), (22.6, 18.6), (22.3, -0.1), (14.8, -0.2)]


def draw(h):
    s = h.site(283, 52.363925, 4.893531)
    part = h.part
    p = []

    # No. 609, Museum Fodor. The front house behind the sandstone front, its roof hipped back from the cornice.
    p.append(part(s.box(14.8, 22.3, 0, 8.2), 0, 21.5, 4.0, 'hipped'))
    p.append(part(s.box(14.8, 22.3, 0, 0.7), 16.8, 18.3))             # cornice and balustrade standing at the front
    p.append(part(s.box(14.8, 22.3, 8.2, 10.3), 0, 15.2))             # the link with the stair
    # The top-lit picture hall filling the rest of the plot, under a low glass roof whose ridge runs back from the canal.
    p.append(part(s.box(14.9, 22.6, 10.3, 29.1), 0, 13.4, 2.1, 'gabled'))

    # No. 611: front house with a ridge running back from the canal, a neck gable on the canal, a low court, a rear house.
    p.append(part(s.box(7.4, 14.8, 0, 12.5), 0, 20.5, 5.5, 'gabled'))
    p.append(part(s.box(9.1, 13.1, 0, 0.5), 15.0, 20.9))              # the neck gable
    p.append(part(s.box(7.5, 11.5, 12.5, 17.2), 0, 11.6))
    p.append(part(s.box(11.5, 15.0, 12.0, 17.2), 0, 16.3))
    p.append(part(s.box(7.6, 15.1, 17.2, 28.8), 0, 16.3))

    # No. 613: the same arrangement, the court on its west side.
    p.append(part(s.box(0, 7.4, 0, 13.6), 0, 20.6, 5.5, 'gabled'))
    p.append(part(s.box(1.7, 5.7, 0, 0.5), 15.1, 21.0))               # the neck gable
    p.append(part(s.box(3.0, 7.5, 13.6, 17.3), 0, 11.4))
    p.append(part(s.box(0.1, 3.0, 13.6, 17.3), 0, 16.3))
    p.append(part(s.box(0.2, 7.7, 17.3, 28.9), 0, 16.3))

    o = [s.ring(RING_613), s.ring(RING_611), s.ring(RING_609)]
    # Its mark: no. 609's stone front, three bays under the cornice and balustrade, the arched door in the middle.
    mark = ['.#.#.#.#.#.',
            '###########',
            '##.##.##.##',
            '##.##.##.##',
            '###########',
            '##.##.##.##',
            '##.##.##.##',
            '###########',
            '#.##...##.#',
            '#.#.....#.#',
            '#.#.....#.#']
    # Seen from across the Keizersgracht, from the Museum Van Loon side: the camera looks north-northeast at the fronts.
    return {'o': o, 'p': p, 'v': 13, 'g': mark}
