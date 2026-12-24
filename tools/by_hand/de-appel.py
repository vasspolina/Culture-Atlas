"""De Appel, Amsterdam: Tempel, Tolstraat 160, Diamantbuurt (L.C. van der Vlugt of Brinkman & Van der Vlugt, built
1926 to 1929 as the temple of the Theosofische Vereniging; later cinema, library and mosque; rijksmonument 5737).

The record is an exhibition organisation; by the organisation rule it is drawn as the building it occupies. De Appel
left the former school at Schipluidenlaan 12 (Broedplaats Lely, Nieuw-West), where the record's pin and address still
are, and moved into the Tempel broedplaats in early 2024 (de Appel press release; OpenStreetMap names the building
'Tempel / de Appel'). This file draws the Tempel, about 4.8 km east of that pin.

The building is a quarter circle in plan (monument register): two straight concrete side walls meeting at a right
angle at the south, with large triangular glazed fields, and a closed curved front towards the Tolstraat to the north.
Esri World Imagery (zoom 19) shows the roof: a fan of green glazed panels between radial ribs over the inner part,
a flat pale band round it, a dark flat strip along the curved front which throws the longest shadow onto the forecourt
(the tallest part), small square blocks at the two ends of the curve and a small square box at the apex.

Sources: OpenStreetMap way 44451354 ('Tempel / de Appel', 3DBAG height 19.1 m, start date 1929), kept as the outline;
monumentenregister.cultureelerfgoed.nl, monument 5737 (quarter-circle plan, closed curved front, triangular side
windows); architectureguide.nl (architect, Tolstraat 154-160); Esri World Imagery (roof layout, radii read against the
OSM outline). No ground photograph was seen. Published: the outline and the 19.1 m maximum (3DBAG). Estimated: the
front strip to 19 m, the pale band 15 m, the glass fan rising in steps from about 9 m at the apex to 14 m, the corner
blocks 11 and 12 m, the apex box 11 m; radii 27.5 m (front), 24.5 m (inner edge of the front strip), 19 m (glass).

Frame: the site sits at the right-angle apex; `along` runs north, `out` east. Arc angles are compass bearings from
the apex: the west side wall runs out on about 294 degrees (-66), the east one on about 23.
"""

LAT, LON = 52.352421, 4.906482   # the apex
A0, A1 = -66, 23                 # the side walls, as bearings from the apex


def draw(h):
    s = h.site(0, LAT, LON)
    P = h.part
    o = [[[4.9066252, 52.352631], [4.9065002, 52.3524351], [4.9065208, 52.35243], [4.9064978, 52.3523972],
          [4.9064457, 52.3524099], [4.9064542, 52.3524229], [4.9061327, 52.3525029], [4.9060898, 52.352565],
          [4.9061288, 52.3525747], [4.9061466, 52.3525675], [4.9061584, 52.3525767], [4.9061774, 52.3525898],
          [4.9061909, 52.352598], [4.906205, 52.3526059], [4.9062196, 52.3526134], [4.9062427, 52.3526238],
          [4.9062586, 52.3526302], [4.9062754, 52.3526364], [4.9063104, 52.3526322], [4.9063051, 52.3526397],
          [4.9063333, 52.3526472], [4.9063386, 52.3526397], [4.9063577, 52.352645], [4.9063602, 52.3526578],
          [4.9063812, 52.3526614], [4.9063996, 52.3526639], [4.9064276, 52.3526665], [4.9064461, 52.3526676],
          [4.9064647, 52.3526682], [4.9064833, 52.3526683], [4.9065019, 52.3526679], [4.9065297, 52.3526662],
          [4.9065342, 52.3526788], [4.9065849, 52.3526922], [4.9066252, 52.352631]]]
    parts = [
        # the closed curved front, the tallest part
        P(s.arc(0, 0, 24.5, 27.5, A0, A1, 30), 0, 19),
        # the flat pale band inside it
        P(s.arc(0, 0, 19, 24.5, A0, A1, 30), 0, 15),
    ]
    # the glass fan, rising in steps from the apex towards the front
    for r0, r1, top in ((2.5, 7, 9), (7, 11, 10.5), (11, 15, 12), (15, 19, 14)):
        parts.append(P(s.arc(0, 0, r0, r1, A0, A1, 24), 0, top))
    parts += [
        # small blocks at the two ends of the curve and the box at the apex
        P(s.box(11, 17, -29, -24), 0, 11),             # west end
        P(s.box(23.5, 29.5, 3, 9.5), 0, 12),           # east end
        P(s.box(-3, 1.5, -2.5, 2), 0, 11),             # apex
    ]
    g = ['...........',
         '...#####...',
         '.##.....##.',
         '#.#######.#',
         '.#.#.#.#.#.',
         '..#.#.#.#..',
         '...#.#.#...',
         '....#.#....',
         '.....#.....',
         '...........',
         '...........']
    return {'o': o, 'p': parts, 'v': 180, 'g': g}
