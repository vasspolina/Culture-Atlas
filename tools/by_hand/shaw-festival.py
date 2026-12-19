"""Shaw Festival: the Festival Theatre, 10 Queen's Parade, Niagara-on-the-Lake (Ronald Thom, opened 1973; production
and studio wing added to the southwest later).

The Shaw Festival runs three theatres; the record's pin and address are the Festival Theatre's, so that is the building
drawn here. OpenStreetMap maps it as one flat outline (way 66322632, "Shaw Festival Theatre"), which fits the Bing
aerial view closely and is kept as the outline. Sources: Bing and Esri aerial views, which show two flat brick boxes
standing out of a broad hipped shingle roof; the Commons photographs "Shaw Festival Theatre - Niagara-on-the-Lake, ON.jpg"
(2020, from Queen's Parade at Picton Street) and its 2026 companion, and "Shaw Festival Theater (10157156763).jpg"
(2013), which show a single-storey brick base, the shingle hip with a small glass lantern at its top, and stepped
brick boxes behind it.
Published: architect, date, 856 seats. Measured from the aerial view: the two boxes (23 by 15.5 m with a dozen roof
hatches, taken as the fly tower; 22 by 22 m behind it, the auditorium). Estimated: the fly tower's 21.5 m (from the
2020 photograph's angles), the shingle roof's 5 m eave and 12 m top, the auditorium's 16.5 m, and the southwest wing's
5 and 8 m.
`along` runs southeast across the end that faces Queen's Parade, from the outline's north corner; `out` runs
southwest down the building's length, to the production wing.
"""

OUTLINE = [(0.0, 0.0), (12.7, -0.3), (12.8, 4.1), (23.5, 3.9), (23.3, -1.4), (26.0, -1.4), (26.1, 0.5), (33.2, 0.2),
           (33.4, 4.2), (36.0, 4.1), (35.9, -0.8), (38.9, -0.9), (39.0, 0.4), (52.0, 0.2), (52.9, 31.9), (51.3, 31.9),
           (51.3, 32.6), (47.3, 32.7), (48.4, 73.8), (22.8, 74.4), (23.0, 80.0), (16.6, 80.2), (17.0, 96.1),
           (39.4, 95.5), (39.7, 106.4), (34.9, 106.6), (35.2, 115.5), (37.5, 115.5), (37.5, 117.5), (35.8, 117.5),
           (36.1, 125.7), (34.6, 125.7), (34.6, 126.9), (9.8, 127.6), (9.7, 126.4), (2.1, 126.5), (2.1, 125.9),
           (-1.0, 125.9), (-1.6, 100.4), (0.3, 100.3), (0.2, 96.4), (5.7, 96.3), (5.7, 93.0), (14.7, 92.8),
           (14.8, 91.9), (14.0, 91.9), (13.9, 88.2), (12.7, 88.2), (12.8, 89.8), (10.1, 89.8), (10.1, 88.5),
           (3.0, 88.6), (3.0, 84.9), (1.5, 84.9), (1.1, 70.5), (-0.8, 70.5), (-1.0, 64.3), (4.9, 64.1), (4.0, 31.2),
           (5.5, 31.1), (5.1, 12.5), (0.4, 12.7)]


def draw(h):
    s = h.site(126, 43.252591, -79.067516)
    part = h.part
    p = []
    # The theatre: single-storey brick walls under one broad hipped shingle roof.
    p.append(part(s.box(2, 50.5, 0, 74), 0, 12.0, 7.0, 'hipped'))
    # The fly tower, nearest Queen's Parade, and the auditorium behind it: plain brick boxes through the roof.
    p.append(part(s.box(14.5, 38.5, 25, 40), 0, 21.5))
    p.append(part(s.box(15.5, 38.5, 40, 62), 0, 16.5))
    # The small glass lantern at the top of the southwest hip.
    p.append(part(s.box(34, 37, 62, 65), 10.5, 12.5, 2.0, 'pyramidal'))
    # The low west wing, the courts and the production and studio wing to the southwest, flat-roofed.
    p.append(part(s.ring(OUTLINE[19:58] + [(4.9, 74.3)]), 0, 5.0))
    p.append(part(s.box(-1, 35, 101, 126.5), 0, 8.0))
    o = s.ring(OUTLINE)
    # Its mark: the fly tower and auditorium boxes above the shingle hip with its lantern, on the low brick base.
    mark = ['.#####.....',
            '.#####.....',
            '.#########.',
            '.#########.',
            '.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '...........',
            '###########']
    # Seen from Queen's Parade, as in the 2020 photograph: the camera looks south-southwest at the fly tower.
    return {'o': [o], 'p': p, 'v': 195, 'g': mark}
