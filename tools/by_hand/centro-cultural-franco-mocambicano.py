"""Centro Cultural Franco-Mocambicano, Avenida Samora Machel 468, Maputo: the old Hotel Clube of 1896, a brick house with
verandas on both floors, restored from its ruins as the French-Mozambican centre and opened in 1995 (Club of Mozambique,
21 February 2025). No architect was found in a source.

Seen: Club of Mozambique's photograph of the street corner (two floors, the curved sheet skirt over the ground floor
veranda, the upper veranda's timber posts under a hipped roof), two Flickr photographs (the front across the avenue
through its trees, a gate at its middle; the ground floor veranda and garden), and Esri's satellite view, from which every roof was traced:
the hotel along the avenue on the north-west, the white roof of the hall in three bays, a second hipped block, two pavilions behind.

Measured: the outline, OpenStreetMap's (way 239868592), and the roof plan. Estimated: the hotel's upper floor (4.8 m), its
eave (8.2 m) and ridge (11.5 m), scaled from the people in the corner photograph; the hall and the blocks behind it,
which no street photograph shows, by their storeys and shadows alone. The small roofs at the north-east corner, where
the Mozambican-German centre is mapped, are left out.

`along` runs east-south-east, from the avenue into the block; `out` runs south-south-west, down the avenue.
"""


def draw(h):
    s = h.site(116)
    part = h.part
    p = []

    # The hotel: brick body, veranda floor, the flat sheet over the upper veranda, the hipped roof.
    p.append(part(s.box(-61.5, -40.0, -8.0, 11.0), 0, 8.2))
    p.append(part(s.box(-64.0, -46.0, -11.6, 14.4), 4.5, 4.9))
    p.append(part(s.box(-64.4, -45.6, -12.0, 14.8), 8.0, 8.6))
    p.append(part(s.box(-61.8, -48.0, -8.2, 11.2), 8.6, 11.5, 2.9, 'hipped'))
    p.append(part(s.box(-49.5, -37.0, -5.2, 11.2), 8.2, 11.0, 2.8, 'hipped'))
    # The veranda posts, on the garden side toward the square and along the avenue.
    for a in (-63.7, -59.3, -54.9, -50.5, -46.2):
        p.append(part(s.box(a - 0.2, a + 0.2, -11.5, -11.1), 0, 8.0))
    for o in (-6.7, -2.0, 2.7, 7.4, 12.0):
        p.append(part(s.box(-63.9, -63.5, o - 0.2, o + 0.2), 0, 8.0))
    # The curved sheet skirt over the ground floor veranda.
    p.append([[s.box(-66.2, -45.6, -13.8, -11.6)], 3.2, 4.8, 1.4, 'skillion', 26, 0])
    p.append([[s.box(-66.2, -64.0, -13.8, 16.6)], 3.2, 4.8, 1.4, 'skillion', 296, 0])
    p.append([[s.box(-66.2, -46.0, 14.4, 16.6)], 3.2, 4.8, 1.4, 'skillion', 206, 0])

    # The long low veranda along the garden front, joining the hotel to the rest.
    p.append([[s.box(-45.6, 3.5, -12.0, -7.0)], 3.0, 4.6, 1.4, 'skillion', 26, 0])
    p.append([[s.box(3.5, 19.0, -12.0, -8.8)], 3.0, 4.4, 1.2, 'skillion', 26, 0])

    # The hall: three bays of white sheet with a strip of rooflights along each.
    for i in range(3):
        o0 = -6.6 + 9.2 * i
        p.append(part(s.box(-35.9, -15.3, o0, o0 + 9.0), 0, 9.4 + 0.3 * i))
        p.append(part(s.box(-27.6, -23.6, o0 + 0.8, o0 + 8.2), 9.4 + 0.3 * i, 9.8 + 0.3 * i))

    # The green-roofed block east of the hall and the lean-to between them.
    p.append([[s.box(-15.3, -9.4, -6.8, 18.4)], 0, 7.0, 1.0, 'skillion', 296, 0])
    p.append(part(s.box(-9.6, 4.6, -8.6, 13.2), 0, 9.6, 2.8, 'hipped'))
    p.append(part(s.box(-7.0, 4.4, 13.2, 18.6), 0, 3.6))

    # The two pavilions by the back lane.
    p.append(part(s.ring([(11.4, 3.9), (19.1, -3.9), (31.2, 8.1), (23.0, 19.9), (17.0, 12.5)]), 0, 6.8, 2.6, 'hipped'))
    p.append(part(s.ring([(28.8, 0.2), (36.6, -6.4), (43.4, -1.6), (35.6, 6.6)]), 0, 6.0, 2.4, 'hipped'))

    mark = ['.....##....',
            '...######..',
            '.#########.',
            '###########',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '.#########.',
            '###########',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '###########']
    outline = s.ring([(-66.2, -13.8), (-45.6, -13.8), (-45.6, -12.0), (19.0, -12.0), (19.1, -3.9), (28.8, 0.2), (36.6, -6.4),
                      (43.4, -1.6), (35.6, 6.6), (23.0, 19.9), (4.4, 18.6), (-9.4, 18.6), (-15.3, 21.0), (-35.9, 21.0),
                      (-35.9, 11.2), (-46.0, 16.6), (-66.2, 16.6)])
    # From across the avenue, on the north-west: the hotel's veranda front, the garden side running off to the left.
    return {'o': [outline], 'p': p, 'v': 140, 'g': mark}
