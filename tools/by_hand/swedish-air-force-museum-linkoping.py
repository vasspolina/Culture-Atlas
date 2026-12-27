"""Flygvapenmuseum, the Swedish Air Force Museum, Malmen, Linkoping (first hall 1984, second hall 1989; the hangar-shaped
hall, glazed entrance and library wing by White arkitekter, reopened 2010).

Four volumes on the south side of Carl Cederstroms gata: the hangar-shaped hall of 2010 under a barrel roof, its arched
end and aircraft door to the street; the glazed entrance beside it; the long black box that carries the museum's name
(library, restaurant, lecture hall); and behind a narrow court the two halls of the 1980s, one bent shed 152 m long.

Sources: the building in OpenStreetMap (way 192498113 and its four parts) for every plan position; White arkitekter's
entrance plan in TIFF 3/2008 (fht.nu) for which volume is which; two street photographs of 2012 (Flickr 7023582191 and
7023581673); an aerial view (Esri World Imagery) for the roofs, the ridge line of the old halls and the restaurant bay.
Added to OpenStreetMap: heights (it has none), the restaurant bay, the aircraft door.

No height is published. Estimated: the black box 9.5 m (against its doors in the photograph), the barrel hall 10.2 m at
the eaves and 14.5 m at the crown (against the box, corrected for perspective; its shadow agrees), the glazed entrance
9.2 m, the old halls 6.7 m at the eaves and 11.5 m at the ridge (from their shadow and slope; the least certain).

`along` runs east, `out` runs south, away from the street; both from the record's pin, which stands on the building.
"""


def draw(h):
    s = h.site(90)
    part = h.part

    def slope(pts, base, top, roof, down):
        q = part(s.ring(pts), base, top, roof, 'skillion')
        q[5] = down
        return q

    p = []
    # The hangar-shaped hall: a barrel from the street to the back, and its aircraft door, 36 m wide, a little proud.
    p.append(part(s.ring([(-52.6, -28.0), (-4.6, -27.3), (-6.0, 43.1), (-53.8, 42.6)]), 0, 14.5, 4.3, 'round'))
    p.append(part(s.box(-46.5, -10.5, -28.6, -27.6), 0, 7.6))
    # The glazed entrance between the halls.
    p.append(part(s.ring([(-4.6, -27.0), (5.5, -26.8), (4.6, 14.3), (-5.4, 14.1)]), 0, 9.2))
    # The black box with the museum's name, and the restaurant's low bay in the court.
    p.append(part(s.ring([(5.5, -27.2), (76.1, -25.9), (75.9, -11.0), (5.1, -11.6)]), 0, 9.5))
    p.append(part(s.box(25.5, 52.7, -11.4, -4.6), 0, 4.2))
    # The halls of 1984 and 1989: one low gabled shed, bent where they meet, each slope drawn on its own.
    west_n, west_s = [(4.9, 0.3), (76.5, 1.1), (78.8, 20.9), (4.3, 20.4)], [(4.3, 20.4), (78.8, 20.9), (80.9, 38.5), (3.9, 37.2)]
    east_n, east_s = [(76.5, 1.1), (148.0, -14.5), (152.2, 5.0), (78.8, 20.9)], [(78.8, 20.9), (152.2, 5.0), (156.0, 22.1), (80.9, 38.5)]
    p += [slope(west_n, 0, 11.5, 4.8, 0), slope(west_s, 0, 11.5, 4.0, 180),
          slope(east_n, 0, 11.5, 4.8, 348), slope(east_s, 0, 11.5, 4.0, 168)]
    outline = s.ring([(-52.6, -28.0), (-4.6, -27.3), (76.1, -25.9), (75.9, -11.0), (52.7, -11.2), (52.7, -4.6),
                      (25.5, -4.6), (25.5, -11.4), (5.1, -11.6), (4.9, 0.3), (76.5, 1.1), (148.0, -14.5), (156.0, 22.1),
                      (80.9, 38.5), (3.9, 37.2), (4.6, 14.3), (-5.4, 14.1), (-6.0, 43.1), (-53.8, 42.6)])
    # Its mark: the arched front with the aircraft door (seen from the street, on the right) beside the flat black box.
    mark = ['.......##..',
            '......####.',
            '.....######',
            '###########',
            '#####.....#',
            '#.#.#.....#',
            '#####.....#']
    return {'o': [outline], 'p': p, 'v': 165, 'g': mark}
