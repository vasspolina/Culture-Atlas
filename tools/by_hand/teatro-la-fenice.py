"""Teatro La Fenice, Venice (Giannantonio Selva, 1790 to 1792; rebuilt after the fire of 1836 by Tommaso and Giovanni
Battista Meduna, 1837; rebuilt after the fire of 1996 to Aldo Rossi's project, "com'era, dov'era", 1997 to 2003).

There is no mapped file. OpenStreetMap maps the theatre in detail as building way 813451645 ("Teatro La Fenice") with
thirteen building parts (ways 813451642 to 813451657) that carry heights and roofs; the outline and every part are kept
here as OpenStreetMap maps them (copied from the API on 18 December 2026). Going back from Campo San Fantin: Selva's
entrance block (eaves 18.75 m, roof to 22.75 m), the foyer and Sale Apollinee (ridge 25.75 m), the auditorium under two
gabled roofs (26 m), and the stage house at the west end (ridge 35.6 m) with its lean-to annexes (31.4 m) above the
Rio de la Fenice. The heights are OpenStreetMap's; none is published. They agree with the longitudinal section
"Gran Teatro La Fenice" on Wikimedia Commons, where the stage house rises to about twice the entrance block's cornice
and the auditorium's roof to about 1.4 times it, and with photographs on Commons ("Teatro La Fenice 01.jpg",
"Teatro La Fenice (6907668215).jpg", "La fenice venezia rear side.JPG"), where the facade on the campo reads about as
high as it is wide (21 m, OSM) under a flat cornice.
Added from the photographs, with estimated sizes: the portico of four columns before the entrance (7 m, about 1.5 m
out from the wall), the balcony it carries, and the flight of steps down to the campo.

`along` runs south-south-east along the facade on Campo San Fantin, from its north corner (along = 0) to its south
corner (21 m); `out` runs west-south-west, from the facade (out = 0) back through the theatre to the stage (79 m).
The record's pin (45.43371, 12.33386) lies on the entrance block.
"""

OUTLINE = [[12.333482, 45.433673], [12.333465, 45.433704], [12.333873, 45.433812], [12.333968, 45.433634],
           [12.333711, 45.433567], [12.333741, 45.433515], [12.333643, 45.433489], [12.333632, 45.433447],
           [12.333657, 45.433441], [12.333666, 45.433426], [12.333664, 45.433409], [12.333648, 45.433383],
           [12.333166, 45.433254], [12.333103, 45.433273], [12.332976, 45.433464], [12.333222, 45.433547],
           [12.3332, 45.43358], [12.333207, 45.433661], [12.33333, 45.43365], [12.333337, 45.43364],
           [12.333381, 45.433655], [12.33339, 45.433642], [12.333482, 45.433673]]

# OpenStreetMap's parts: (ring, base, top, roof height, roof shape).
MAPPED = [
    ([[12.333632, 45.433508], [12.333692, 45.433525], [12.333675, 45.433557], [12.333712, 45.433567],
      [12.333741, 45.433515], [12.333643, 45.433489], [12.333632, 45.433508]], 0, 9.0, 0, ''),
    ([[12.333632, 45.433447], [12.333643, 45.433489], [12.333632, 45.433508], [12.333692, 45.433525],
      [12.333675, 45.433557], [12.333603, 45.433539], [12.33354, 45.433652], [12.333222, 45.433547],
      [12.33338, 45.433309], [12.333552, 45.433357], [12.333597, 45.433397], [12.333632, 45.433447]], 0, 20.0, 0, ''),
    ([[12.333552, 45.433357], [12.333648, 45.433383], [12.333664, 45.433409], [12.333666, 45.433426],
      [12.333657, 45.433441], [12.333632, 45.433447], [12.333597, 45.433397], [12.333552, 45.433357]], 0, 18.0, 0, ''),
    ([[12.333222, 45.433547], [12.3332, 45.43358], [12.333207, 45.433661], [12.33333, 45.43365], [12.333337, 45.43364],
      [12.333381, 45.433655], [12.33339, 45.433642], [12.333523, 45.433684], [12.33354, 45.433652],
      [12.333222, 45.433547]], 0, 22.8, 0, ''),
    # The auditorium, under two gabled roofs.
    ([[12.333393, 45.433592], [12.333528, 45.433637], [12.333628, 45.433487], [12.333615, 45.433447],
      [12.333587, 45.433406], [12.333543, 45.43337], [12.333393, 45.433592]], 0, 26.0, 5.0, 'gabled'),
    ([[12.333393, 45.433592], [12.333543, 45.43337], [12.333374, 45.43332], [12.333228, 45.433538],
      [12.333393, 45.433592]], 0, 26.0, 5.0, 'gabled'),
    # The lean-to annexes round the stage house, over the Rio de la Fenice.
    ([[12.332998, 45.433432], [12.332976, 45.433464], [12.333018, 45.433478], [12.33304, 45.433445],
      [12.332998, 45.433432]], 0, 31.4, 3.4, 'skillion'),
    ([[12.333103, 45.433273], [12.333145, 45.433287], [12.333166, 45.433254], [12.333103, 45.433273]], 0, 31.4, 3.4,
     'skillion'),
    ([[12.33304, 45.433445], [12.333145, 45.433287], [12.333103, 45.433273], [12.332998, 45.433432],
      [12.33304, 45.433445]], 0, 31.4, 3.4, 'skillion'),
    # The stage house.
    ([[12.333222, 45.433547], [12.33338, 45.433309], [12.333166, 45.433254], [12.333018, 45.433478],
      [12.333222, 45.433547]], 0, 35.6, 7.6, 'gabled'),
    ([[12.333506, 45.433715], [12.333523, 45.433684], [12.333482, 45.433673], [12.333465, 45.433704],
      [12.333506, 45.433715]], 0, 22.8, 1.6, 'skillion'),
    # The foyer and Sale Apollinee, and Selva's entrance block on the campo.
    ([[12.333751, 45.43378], [12.333846, 45.433602], [12.333603, 45.433539], [12.333506, 45.433715],
      [12.333751, 45.43378]], 0, 25.8, 3.0, 'gabled'),
    ([[12.333968, 45.433634], [12.333846, 45.433602], [12.333751, 45.43378], [12.333873, 45.433812],
      [12.333968, 45.433634]], 0, 22.8, 4.0, 'skillion'),
]


def draw(h):
    s = h.site(160, 45.433812, 12.333873)     # the facade's north corner on Campo San Fantin
    part = h.part
    p = []
    for ring, base, top, roof, shape in MAPPED:
        p.append(part(ring, base, top, roof, shape))
    # OpenStreetMap's skillion directions, and the two auditorium roofs and the stage house's ridge across their parts.
    for i, d in {6: 289, 7: 199, 8: 245, 10: 250, 12: 70}.items():
        p[i][5] = d
    for i in (4, 5, 9):
        p[i][6] = 1
    # The flight of steps down to the campo, the portico of four columns, and the balcony it carries.
    p.append(part(s.box(4.0, 17.0, -3.5, 0), 0, 1.0))
    for a in (6.0, 9.0, 12.0, 15.0):
        p.append(part(s.box(a - 0.45, a + 0.45, -1.9, -1.0), 1.0, 7.0))
    p.append(part(s.box(5.0, 16.0, -2.4, 0), 7.0, 7.8))
    # Its mark: the facade on the campo, flat cornice, windows, balcony, four columns and the steps.
    mark = ['###########',
            '.#########.',
            '.##.###.##.',
            '.##.###.##.',
            '.#########.',
            '.#########.',
            '.##.#.#.##.',
            '.##.#.#.##.',
            '.##.#.#.##.',
            '..#######..',
            '###########']
    return {'o': [OUTLINE], 'p': p, 'v': 250, 'g': mark}
