"""The Bass, 2100 Collins Avenue, Miami Beach: the John Collins Memorial Library (Russell Pancoast, 1930-1934, coral
stone Art Deco, museum since 1964), with Arata Isozaki's galleries toward Park Avenue (2001-2002) and David Gauld's
infill with Isozaki (2017).

From Wikimedia Commons photographs of the east front on Collins Park ("Bass Museum.jpg", "Miami Beach - Bass Museum
of Art Building.jpg", "... entrance.jpg", "Bass Museum South Beach (12956989905).jpg": two square stone towers either
side of a recessed portico with three openings and carved panels, a taller attic behind the portico, lower wings set
back on both sides, a broad flight of steps), from Esri World Imagery seen from above, and from OpenStreetMap, whose
outline (way 483322279, "Bass Museum of Art", height 16.4 m) matches the aerial view and is kept as it is; every part
below takes its corners from it. Published: the Isozaki expansion of 16,000 sq ft (2002) and four galleries of
4,100 sq ft added in 2017; the outline's 16.4 m, taken as the tall Isozaki gallery block, the one that casts the long
shadow. Estimated from the photographs (door height for scale): towers 10 m, attic 9.3 m, portico front 7 m, wings
6.5-6.8 m; the 2017 and rear blocks 9 m and the Isozaki entrance wing 9 m, from the aerial view only. Which later
block is 2001 and which 2017 is inferred from where the sources put them (Isozaki's toward Park Avenue). The open
court behind the north tower is left open, as the outline maps it.
`along` runs north-northeast along the front (bearing 20); `out` runs east-southeast toward Collins Park; the front
is at out = +24 to +26, Park Avenue behind at out = -35.
"""


def draw(h):
    s = h.site(20)
    part = h.part
    p = []
    # Pancoast's library: the east front on Collins Park.
    p.append(part(s.box(-8.0, 8.0, 14.5, 25.2), 0, 7.0))          # portico, three openings
    p.append(part(s.box(-8.0, 8.0, 14.5, 23.0), 0, 9.3))          # attic behind it
    p.append(part(s.box(-16.0, -8.0, 14.5, 26.2), 0, 10.0))       # south tower
    p.append(part(s.box(8.0, 16.0, 14.5, 26.2), 0, 10.0))         # north tower
    p.append(part(s.box(-20.6, -16.0, 14.5, 25.6), 0, 6.8))       # wing beside each tower
    p.append(part(s.box(16.0, 20.9, 14.5, 24.4), 0, 6.8))
    p.append(part(s.box(-2.8, 2.8, 25.2, 27.4), 0, 0.9))          # the steps
    p.append(part(s.box(-38.7, -20.6, 14.6, 23.9), 0, 6.5))       # long south wing
    p.append(part(s.box(-20.7, -0.6, 1.7, 14.5), 0, 8.0))         # galleries behind the south half
    p.append(part(s.box(24.4, 35.0, 1.8, 7.7), 0, 6.5))           # north wing, set back
    # The middle: 2017 galleries and the connections between old and new.
    p.append(part(s.box(-13.0, 24.4, -11.3, 1.7), 0, 9.0))
    p.append(part(s.box(13.0, 24.4, 1.0, 7.8), 0, 9.0))
    # Isozaki's 2001 galleries toward Park Avenue: the tall block, a little skew to the old building, and the
    # entrance wing reaching west to the avenue.
    p.append(part(s.ring([(2.4, -11.2), (1.1, -19.2), (39.6, -27.0), (42.0, -15.2), (24.1, -11.6)]), 0, 16.4))
    p.append(part(s.box(-12.9, -4.3, -28.6, -11.1), 0, 9.0))
    p.append(part(s.box(-16.3, -12.9, -27.6, -24.5), 0, 4.0))
    # The ground the building covers, as OpenStreetMap outlines it.
    o = s.ring([(24.1, -11.6), (24.6, 1.8), (34.9, 1.8), (35.1, 7.6), (13.0, 7.9), (13.0, 0.5), (-0.3, 0.7),
                (-0.7, 11.7), (2.5, 11.8), (3.0, 12.1), (2.9, 14.5), (20.5, 14.5), (20.9, 24.4), (2.8, 24.5),
                (2.8, 27.1), (0.8, 27.4), (-2.8, 27.4), (-2.8, 26.1), (-15.3, 25.8), (-15.3, 26.4), (-20.2, 26.3),
                (-20.6, 25.8), (-20.5, 24.1), (-38.8, 23.9), (-38.6, 14.6), (-20.6, 14.6), (-20.7, 11.8),
                (-19.8, 11.8), (-19.7, 1.6), (-17.0, 1.8), (-13.1, 2.1), (-12.9, -24.5), (-16.2, -24.5),
                (-16.3, -27.5), (-13.1, -27.7), (-12.9, -28.6), (-4.3, -28.6), (-4.4, -11.1), (2.4, -11.2),
                (1.1, -19.2), (39.6, -27.0), (42.0, -15.2)])
    # Its mark: the two towers and the attic between them, the portico's three openings, the low wings, the steps.
    mark = ['.##.....##.',
            '.#########.',
            '.#########.',
            '###.#.#.###',
            '###.#.#.###',
            '###########',
            '..#######..']
    # Seen from Collins Park: the camera looks west-northwest at the stone front.
    return {'o': [o], 'p': p, 'v': 290, 'g': mark}
