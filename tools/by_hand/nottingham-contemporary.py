"""Nottingham Contemporary, Weekday Cross, Lace Market, Nottingham (Caruso St John, competition 2004, opened 14 November
2009; engineers Arup). Four galleries lit by 132 rooflights, over 3,000 m2, much of it sunk into the sandstone cliff
between High Pavement and the old railway cutting now taken by the tram on Middle Hill.

From OpenStreetMap's outline (way 110666108, named and tagged with the building's Wikidata item; kept as it is) and
the architects' own drawings on carusostjohn.com: site and roof plan, ground floor plan, west, north and south
elevations, cross and long sections (levels +34.66, +38.5, +45.48, +46.45 are marked on them), and their photographs
from Weekday Cross, from High Pavement at dusk and from the Canal Street side to the south. The plan is a long wedge:
a straight west wall over Middle Hill, a short north end on Weekday Cross, a long diagonal face to High Pavement, a
lobby corner at the upper yard, then the Garner's Hill steps running down its south-east side to the lower yard. The
whole is a low galleried block (roof about +44.5, scalloped green precast parapets to +45.5, +46.5 at the north end),
with two tall boxes clad in gold anodised aluminium standing out of it: Gallery 3's single-rooflit hall in the north
(to about +50.2) and the plant room or roof monitor over the middle of the plan (to about +52.8). Heights here are
measured from the ground floor, +38.5, the level of Weekday Cross and High Pavement; scaled from the drawings, they
are estimates to within about half a metre. The ground falls about two metres along Middle Hill and the south end
stands about nine metres above the lower yard; that drop is not drawn. The rooflight coffers, the lift overrun and
the plant on the low roof are left out. `along` runs north up the west wall from its south-west corner (bearing
356.3); `out` runs east, into the building, towards Garner's Hill and High Pavement.
"""


def draw(h):
    s = h.site(356.3, 52.9508244, -1.146087)
    part = h.part
    # OpenStreetMap's outline, in this frame (it matches the architects' plan).
    edge = [(0.0, 0.0), (-0.7, 9.0), (-1.0, 12.3), (8.3, 16.2), (17.4, 21.1), (18.1, 21.8), (28.6, 28.1), (28.0, 36.5),
            (35.8, 38.9), (55.7, 13.6), (56.5, 0.0), (34.9, -0.4), (12.1, -0.7)]
    outline = s.ring(edge)
    p = []
    # The low block: galleries 1, 4, 5 and 6, reception, education, all under one roof at about +44.5.
    p.append(part(outline, 0, 6.0))
    # The scalloped precast parapets standing above that roof along the street faces.
    p.append(part(s.ring([(0.0, 0.0), (56.5, 0.0), (56.5, 1.0), (0.0, 1.0)]), 0, 7.0))              # west, over Middle Hill
    p.append(part(s.ring([(54.9, 0.0), (56.5, 0.0), (55.7, 13.6), (54.7, 13.4)]), 0, 8.0))          # north end, Weekday Cross
    p.append(part(s.ring([(55.7, 13.6), (35.8, 38.9), (35.1, 38.1), (54.8, 13.2)]), 0, 7.0))        # High Pavement
    p.append(part(s.ring([(0.0, 0.0), (12.1, -0.7), (12.1, 0.8), (0.0, 1.0)]), 0, 7.0))             # south end, over the lower yard
    p.append(part(s.ring([(0.0, 0.0), (-1.0, 12.3), (0.0, 12.3), (0.8, 0.5)]), 0, 7.0))
    # Gallery 3: the tall single-rooflit hall in the north, its window on Weekday Cross, about +50.2.
    p.append(part(s.box(37.5, 51.6, 0.0, 11.0), 0, 11.7))
    # The roof monitor and plant room over the middle of the plan, by Garner's Hill: the tallest box, about +52.8.
    p.append(part(s.ring([(20.0, 14.0), (30.2, 14.0), (30.2, 27.6), (28.4, 27.6), (20.0, 22.6)]), 0, 14.3))
    # Gallery 3's one big rooflight, a low square lantern in the middle of its roof.
    p.append(part(s.box(41.5, 44.7, 4.0, 8.2), 11.7, 12.5))
    # The fields of rooflight coffers over galleries 1, 4 and 5, a low step on the roof (from the roof plan).
    p.append(part(s.ring([(52.5, 12.5), (52.5, 17.5), (40.0, 33.5), (37.0, 33.5), (37.0, 12.5)]), 6.0, 6.4))
    p.append(part(s.box(16.5, 34.0, 2.0, 13.5), 6.0, 6.4))
    p.append(part(s.ring([(1.0, 6.5), (15.0, 6.5), (15.0, 17.5), (8.5, 15.0), (1.0, 11.5)]), 6.0, 6.4))
    # Plant on the monitor's roof.
    p.append(part(s.box(24.0, 26.5, 18.0, 21.0), 14.3, 15.3))
    # Its mark: the long scalloped wall with the two boxes standing out of the roof.
    mark = ['......####.',
            '.###..####.',
            '.###..####.',
            '.###..####.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen as in the photographs from Weekday Cross and High Pavement: the camera looks south-west at the long face.
    return {'o': [outline], 'p': p, 'v': 215, 'g': mark}
