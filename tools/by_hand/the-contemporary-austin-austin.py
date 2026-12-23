"""The Contemporary Austin, Jones Center on Congress Avenue, 700 Congress Avenue at West 7th Street, Austin.

The record is a museum with two sites. By the organisation rule it is drawn as the building it occupies downtown,
which the address names: the Jones Center. Laguna Gloria, the other site, is a villa in a sculpture park and is not
drawn here. The building dates from about 1921. LTL Architects (Lewis Tsurumaki Lewis) remodelled it as Arthouse in
2010 and again for The Contemporary Austin in 2016. The 2016 work added the Moody Rooftop canopy, a thin perforated
aluminium roof standing on slender posts above the roof deck and reaching out past the Congress Avenue front.

Sources: OpenStreetMap way 929864020 ("The Contemporary Austin - Jones Center", 700 Congress Avenue, wikidata
Q4797628). Its outline is used here as mapped: about 49 m along 7th Street and 14 m on Congress Avenue. LTL
Architects' published section (1404_Section2) gives the levels: roof deck 39'-2" (11.9 m), concrete parapet 42'-4"
(12.9 m), canopy underside 61'-10" (18.9 m), canopy top 64'-6" (19.7 m). LTL also gives the canopy as 23 ft above
the deck. Photographs seen: LTL's 2016 views from the corner of Congress and 7th (1404_Contamporary-Web_02 and _13,
LTL_ContemporAry-Austin_03) and the 2010 dusk aerial on ArchDaily (ltl_arthouse1045b_03).
Estimated from the photographs: the canopy's extent (from about a fifth of the way along the 7th Street side to
about 2.5 m past the Congress front, 1 m past the 7th Street wall), the glazed ground floor set back under the
white box at the corner, the clad penthouse at the north end of the Congress front, the darker raised back wall at
the west end, and where the posts stand.

Frame: origin at the building's south-west corner on 7th Street. `along` runs east along 7th Street to Congress
Avenue (bearing 108). `out` runs to its right, so the building lies at out = 0 to -14 and the street is at out > 0.
"""

ORIGIN = (30.2692806, -97.7430881)   # lat, lon: the south-west corner, on 7th Street

OUTLINE = [[-97.7430428, 30.2694003], [-97.7430881, 30.2692806], [-97.7426045, 30.269144], [-97.7425631, 30.2692531],
           [-97.7425591, 30.2692637], [-97.742973, 30.2693806], [-97.7430428, 30.2694003]]


def draw(h):
    part = h.part
    s = h.site(108.1, *ORIGIN)
    plan = [s.of(p) for p in OUTLINE[:-1]]
    p = []
    # The white box as mapped: the ground floor and mezzanine under a flat roof deck, parapet at 12.9 m.
    p.append(part(s.ring(plan), 4.3, 12.9))
    # The ground floor: the walls along 7th Street to the west, glazed and set back under the box at the corner.
    p.append(part(s.ring([(0, 0), (34, -0.0), (34, -14.0), (0, -14.0)]), 0, 4.3))
    p.append(part(s.ring([(34, -1.2), (47.6, -1.2), (47.6, -13.8), (34, -13.8)]), 0, 4.3))
    # The raised back wall at the west end, clad dark, and the penthouse at the north end of the Congress front.
    p.append(part(s.box(0.5, 5.5, -13.5, -0.5), 12.9, 15.5))
    p.append(part(s.box(43.0, 48.0, -13.5, -9.0), 12.9, 18.6))
    # The posts that carry the canopy, along both long sides of the deck.
    for a in (12.0, 22.0, 32.0, 42.0):
        p.append(part(s.box(a, a + 0.4, -0.9, -0.5), 12.9, 18.9))
        p.append(part(s.box(a, a + 0.4, -13.2, -12.8), 12.9, 18.9))
    # The Moody Rooftop canopy: a thin plate from 18.9 to 19.7 m, reaching out past the Congress front.
    p.append(part(s.box(10.0, 51.0, -15.0, 1.0), 18.9, 19.7))
    # Its mark: the canopy over the letters and the white box, the glazed corner below.
    mark = ['...........',
            '.##########',
            '..#.#.#.#..',
            '..########.',
            '..#######..',
            '..#######..',
            '..#####.##.',
            '..#####.##.',
            '..#######..',
            '..##.......',
            '..##.......']
    # Seen from the corner of Congress and 7th, as in the photographs: the camera looks north-west.
    return {'o': [OUTLINE], 'p': p, 'v': 320, 'g': mark}
