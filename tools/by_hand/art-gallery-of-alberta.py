"""Art Gallery of Alberta, 2 Sir Winston Churchill Square, Edmonton: Randall Stout Architects' rebuilding (competition
won October 2005, built 2007 to 2010, opened 31 January 2010) of the 1969 gallery, about two thirds of which was kept
as the foundation and lower floors of the new one.

Sources: English Wikipedia (8,000 m2; the steel ribbon, 190 m long, set over the south-west entrance; the third-floor
terrace on the roof of the old Condell building), Canadian Consulting Engineer and trade press (the ribbon 31 by
190 m, 102 ft high), Wikimedia Commons photographs (the entrance at night from the south-west and from the steps, the
terrace with the ribbon in winter, the atrium inside), and Esri World Imagery at zoom 19, from which every footprint
here was traced. OpenStreetMap maps the gallery as one outline with no height (way 221525672, named, with its
Wikidata Q705545); the pin stands on it. Its outline is right in size and place, but cuts the south-west corner where
the curved glass atrium and the ribbon's lower sweep run out towards the corner of the square, so the outline here is
traced from the aerial view instead.
Drawn: the tall grey-stone gallery block across the north (estimated 23 m, a raised roof on it to 25.5 m), its lower
west end, the lower blocks behind it on the north, the low east wing and the terrace block on the south (estimated 11
to 13 m), the glass atrium in the south-west corner (estimated 16 m), and the ribbon: its lower sweep over the
entrance (12 to 15.5 m), the horn rising at its south tip (to 23 m), the west lobe and the great sail over the atrium,
stepped up to the published 31 m. Every height but the ribbon's 31 m is estimated from the photographs.
`along` runs east from the pin, `out` runs south; negative `out` is the north side, towards City Hall's block.
"""


def draw(h):
    s = h.site(90)
    part = h.part
    atrium = s.ring([(-28.2, 8.7), (-5.2, 8.7), (-4.8, 28.8), (-6.0, 32.9), (-12.3, 35.0), (-18.5, 32.1),
                     (-23.4, 27.9), (-26.8, 22.9), (-27.9, 18.3), (-27.2, 12.8)])
    canopy = s.ring([(-27.9, 14.0), (-28.6, 18.6), (-27.4, 23.3), (-23.6, 28.4), (-18.3, 33.0), (-14.0, 35.0),
                     (-14.0, 32.1), (-17.2, 30.4), (-21.5, 26.5), (-24.3, 21.8), (-25.0, 17.6), (-24.3, 14.0)])
    horn1 = s.ring([(-15.5, 29.7), (-10.1, 31.8), (-10.1, 35.7), (-14.0, 35.7), (-17.2, 33.6)])
    horn2 = s.ring([(-10.8, 29.7), (-4.8, 28.9), (-5.2, 33.6), (-8.3, 36.1), (-10.8, 35.7)])
    lobe = s.ring([(-26.1, 4.8), (-20.2, 2.7), (-14.0, 3.4), (-10.8, 8.3), (-11.4, 16.3), (-14.4, 22.2),
                   (-20.2, 21.7), (-24.7, 17.2), (-26.5, 11.0)])
    sail1 = s.ring([(-16.2, 7.5), (-8.7, 4.8), (2.0, 5.7), (10.8, 8.3), (15.1, 11.9), (13.0, 15.8), (5.5, 17.6),
                    (-1.6, 22.9), (-8.7, 24.7), (-14.0, 22.9), (-16.2, 16.3)])
    sail2 = s.ring([(-13.1, 8.3), (-6.9, 6.2), (2.0, 6.9), (8.2, 9.4), (9.4, 12.8), (3.7, 15.8), (-3.4, 20.8),
                    (-9.6, 21.7), (-12.6, 17.2)])
    sail3 = s.ring([(-10.1, 9.2), (-4.3, 7.5), (2.0, 8.7), (4.6, 11.9), (0.2, 15.8), (-5.2, 18.6), (-9.1, 16.9)])
    p = [part(s.box(-30.7, -22.9, -11.7, 6.7), 0, 17.0),       # the lower west end of the gallery block
         part(s.box(-22.9, 20.4, -11.4, 8.7), 0, 23.0),        # the grey-stone gallery block
         part(s.box(-21.7, 16.2, -7.6, 3.4), 23.0, 25.5),      # the raised roof on it
         part(s.box(-12.3, 9.9, -18.1, -11.4), 0, 14.0),       # lower blocks behind, on the north
         part(s.box(3.0, 17.0, -16.0, -9.9), 0, 17.0),
         part(s.box(20.6, 35.0, -6.9, 22.9), 0, 12.0),         # the east wing
         part(s.box(16.5, 25.9, 3.9, 27.4), 0, 13.0),
         part(s.box(-5.2, 18.3, 8.7, 28.8), 0, 11.0),          # the terrace block (the old Condell building)
         part(atrium, 0, 16.0),                                # the glass atrium in the south-west corner
         # the ribbon: its lower sweep over the entrance, the horn at its south tip, the west lobe, the sail
         part(canopy, 12.0, 15.5),
         part(horn1, 14.0, 18.0),
         part(horn2, 17.0, 23.0),
         part(lobe, 16.0, 25.0, 3.0, 'round'),
         part(sail1, 16.0, 21.0),
         part(sail2, 21.0, 27.0),
         part(sail3, 27.0, 31.0, 2.5, 'round')]
    outline = [s.ring([(-30.7, -11.7), (-12.3, -11.7), (-12.3, -18.1), (9.9, -18.1), (9.9, -16.0), (17.0, -16.0),
                       (17.0, -6.9), (35.0, -6.9), (35.0, 22.9), (25.9, 22.9), (25.9, 27.4), (18.3, 28.8),
                       (-4.8, 28.8), (-5.5, 33.6), (-8.7, 36.1), (-12.3, 36.1), (-18.5, 32.9), (-23.8, 28.4),
                       (-27.5, 23.3), (-28.8, 18.6), (-27.9, 13.7), (-28.2, 6.7), (-30.7, 6.7)])]
    # Its mark: the steel ribbon swirling up over the glass entrance between the two stone blocks.
    mark = ['....###....',
            '...#####...',
            '..##...##..',
            '##.#####.#.',
            '##..###.##.',
            '##.......##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    # Seen from the corner of Churchill Square, looking north-east at the entrance under the ribbon.
    return {'o': outline, 'p': p, 'v': 45, 'g': mark}
