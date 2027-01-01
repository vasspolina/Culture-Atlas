"""Booth Western Art Museum, 501 North Museum Drive, Cartersville (opened 2003, enlarged 2009): flat-roofed blocks
faced in Bulgarian limestone, two tall storeys, with glass set into the angles of the entrance court on the north-east
side; the 2009 block lies to the south and east, with two lower projections and a loading dock on its south side.

Plan and heights are measured from the Georgia laser scan of 2018 (GA_Statewide_B2): every main roof stands 12.5 m
above the entrance court, the two south projections 6.5 m, the dock 3.7 m. OpenStreetMap's outline (way 426693407,
which names the museum) has the same shape but lies about 7 m further west than the scan; the drawing follows the
scan. Photographs of the entrance court with the museum's sculptures (exploregeorgia.org, Alamy, roadtrippers) show
the same stone blocks at one height. Roof plant and the glass itself are not drawn.
`along` runs east, `out` runs south, from a point inside the building (34.168357, -84.796270).
"""


def draw(h):
    s = h.site(90, 34.168357, -84.796270)
    part, box = h.part, s.box
    main = [(-40, -40.5), (0, -40.5), (0, -20.5), (18.5, -20.5), (18.5, -5.5), (48.5, -5.5), (48.5, -3.5), (55, -3.5), (55, 5),
            (61.7, 5), (61.7, 40.5), (47.5, 40.5), (47.5, 28), (0, 28), (0, 19.5), (-8.3, 19.5), (-8.3, 4), (-41, 4), (-41, -6),
            (-48, -20), (-48, -33.5), (-40, -33.5)]
    p = [part(s.ring(main), 0, 12.5),
         part(s.ring([(-8.3, 19.5), (0, 19.5), (0, 28), (15.5, 28), (15.5, 40.5), (0, 40.5), (0, 29), (-8.3, 29)]), 0, 6.5),
         part(box(32, 46.5, 28, 40.5), 0, 6.5),
         part(box(-14.5, -8.3, 18.5, 30), 0, 3.7)]
    o = s.ring(main[:13] + [(46.5, 28), (46.5, 40.5), (32, 40.5), (32, 28), (15.5, 28), (15.5, 40.5), (0, 40.5), (0, 30),
                            (-14.5, 30), (-14.5, 18.5), (-8.3, 18.5)] + main[16:])
    mark = ['...........',
            '...........',
            '######.....',
            '######.....',
            '#.####.####',
            '#.####.#..#',
            '######.#..#',
            '#.####.#..#',
            '#.####.#..#',
            '###########',
            '...........']
    return {'o': [o], 'p': p, 'v': 225, 'g': mark}
