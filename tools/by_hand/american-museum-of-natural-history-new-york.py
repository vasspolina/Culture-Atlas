"""American Museum of Natural History, Manhattan Square, New York (Vaux and Mould, 1877; 77th Street range J. C. Cady,
1889 to 1900; Theodore Roosevelt Memorial J. R. Pope, 1936; Rose Center Polshek Partnership, 2000; Gilder Center
Studio Gang, 2023).

OpenStreetMap outlines the whole complex well (one ring, with the corner towers, the Roosevelt Memorial's column piers
and the curved Gilder front), but stands it at a single 46 m. Here the outline is kept and the complex is built up in
wings from aerial views (Esri and Google imagery over the mapped outline) and photographs on Wikimedia Commons: the
77th Street front ("South facade of the American Museum of Natural History, November 2018.jpg", "AMNH building West
77th.jpg"), the Central Park West entrance ("AmericanMuseumOfNaturalHistory2020FrontEntrance.jpg", "American Museum of
Natural History, NYC (2012).jpg"), the Rose Center ("Hayden Planetarium outside.jpg") and the Gilder Center ("Gilder
Center from Theodore Roosevelt Park, 2023.png").
Published: the 77th Street front about 700 ft long with round corner towers 150 ft (45.7 m) tall; the Roosevelt
Memorial's arch 60 ft, its hall 67 by 120 ft with a vault 100 ft high; the 1877 building 199 by 66 ft; the Hayden
Sphere 87 ft (26.5 m) across in a glass cube of about 120 ft. Estimated from the photographs: the brownstone ranges'
walls (26 m) and roofs, the memorial's attic (33 m), the cube's place (about 40 m square, 37 m high, its north face on
the mapped north edge), the sphere's height, the Gilder Center (27 m), the inner wings and halls.
The glass of the cube is left out, so the sphere shows inside its frame, as it does in the photographs.
`along` runs west-north-west along the streets, from Central Park West (along = -95) to Columbus Avenue (along = 98);
`out` runs north-north-east, from the 77th Street front (out = -66) to 81st Street (out = 113).
"""


def draw(h):
    s = h.site(299)
    part = h.part
    outline = h.mapped['o']
    p = [[outline, 0, 4.0, 0, '', None, 0]]       # the plinth the whole complex stands on

    # The inside of the block, filled with galleries and halls to about 18 m.
    p.append(part(s.box(-77, 79, -46, 60), 0, 18.0))
    # The 1877 building (Vaux and Mould), hidden in the middle, running north from the 77th Street foyer.
    p.append(part(s.box(-2, 18, -34, 27), 0, 31.0, 7.0, 'hipped'))
    p.append(part(s.box(-12, 30, 27, 45), 0, 28.0, 5.0, 'hipped'))
    # The great hall in the eastern court, under its broad hipped roof, and the long hall in the western court.
    p.append(part(s.box(-52, -8, -42, -10), 0, 26.0, 9.0, 'hipped'))
    p.append(part(s.box(25, 65, -15, 5), 0, 24.0, 4.0, 'hipped'))

    # The 77th Street front (Cady): two long brownstone ranges under red hipped roofs ...
    p.append(part(s.box(-73, -16, -66, -46), 0, 34.0, 8.0, 'hipped'))
    p.append(part(s.box(17, 75, -66, -46), 0, 34.0, 8.0, 'hipped'))
    # ... the entrance pavilion between its two round towers, with its tall roof and two slender turrets ...
    p.append(part(s.box(-16, 17, -72, -42), 0, 37.0, 10.0, 'hipped'))
    for a in (-20.6, 22.6):
        p.append(part(s.circle(a, -72.4, 5.3, 20), 0, 40.0, 10.0, 'cone'))
    for a in (-8.5, 9.5):
        p.append(part(s.circle(a, -72.6, 1.4, 12), 0, 35.0, 4.0, 'cone'))
    # ... the end pavilions, each with an octagonal glass lantern, and the round corner towers, 150 ft.
    for a0, a1 in ((-95, -73), (75, 97.6)):
        p.append(part(s.box(a0, a1, -66, -44), 0, 36.0, 8.0, 'hipped'))
        p.append(part(s.circle((a0 + a1) / 2, -55, 3.5, 8), 33.0, 38.5, 3.0, 'pyramidal'))
    for a, o in ((-100.9, -71.6), (102.5, -71.2)):
        p.append(part(s.circle(a, o, 7.3, 24), 0, 45.7, 13.0, 'cone'))
    # The brownstone ranges that turn the corners up Central Park West and Columbus Avenue.
    p.append(part(s.box(-95, -77, -44, 3.6), 0, 34.0, 8.0, 'hipped'))
    p.append(part(s.box(79, 97.6, -42, 14), 0, 34.0, 8.0, 'hipped'))

    # The Theodore Roosevelt Memorial on Central Park West: the arch front with its attic, the four column piers that
    # stand forward of it, the lower wings either side, and the vaulted hall behind.
    p.append(part(s.box(-108.5, -88, 13.7, 50.9), 0, 33.0))
    for o0, o1 in ((14.9, 18.6), (22.3, 26.2), (37.7, 41.9), (45.3, 49.6)):
        p.append(part(s.box(-111.1, -108.5, o0, o1), 0, 25.0))
    p.append(part(s.box(-100.6, -80, 3.6, 13.7), 0, 22.0))
    p.append(part(s.box(-101.1, -80, 50.9, 61.1), 0, 22.0))
    p.append(part(s.box(-88, -64, 14, 51), 0, 37.0, 4.0, 'hipped'))
    # North of it on the avenue, the red-roofed range up to 81st Street.
    p.append(part(s.box(-95, -77, 61.1, 108), 0, 31.0, 7.0, 'hipped'))

    # The Rose Center on 81st Street: the halls behind, and the glass cube, drawn as its frame and roof, with the
    # Hayden Sphere inside it.
    p.append(part(s.box(-77, -26.8, 60, 73.4), 0, 18.0))
    p.append(part(s.box(-32.6, -26.8, 73.4, 111), 0, 9.0))
    ca0, ca1, co0, co1 = -72.6, -32.6, 73.4, 113.4
    p.append(part(s.box(ca0, ca1, co0, co1), 0, 3.0))
    for a, o in ((ca0, co0), (ca1 - 1.2, co0), (ca0, co1 - 1.2), (ca1 - 1.2, co1 - 1.2)):
        p.append(part(s.box(a, a + 1.2, o, o + 1.2), 3.0, 35.0))
    p.append(part(s.box(ca0, ca1, co0, co1), 35.0, 37.0))
    sa, so, r, zc = (ca0 + ca1) / 2, (co0 + co1) / 2, 13.25, 9.75
    for z0, z1 in ((3.0, 5.5), (5.5, 8.0), (8.0, zc)):
        zm = (z0 + z1) / 2
        p.append(part(s.circle(sa, so, (r * r - (zm - zc) ** 2) ** 0.5, 32), z0, z1))
    p.append(part(s.circle(sa, so, r, 32), zc, zc + r, r, 'dome'))

    # West of the cube: a long low wing and the terrace over the garage, then the north-west wing with its skylights.
    p.append(part(s.box(-26.8, 42.4, 60, 75), 0, 20.0))
    p.append(part(s.box(42.4, 77, 63.5, 95), 0, 21.0))
    p.append(part(s.box(42.4, 53, 95, 109.8), 0, 21.0))

    # The Gilder Center on Columbus Avenue, its curved front taken from the mapped outline.
    gilder = [(97.0, 14.4), (97.0, 19.6), (94.0, 21.7), (91.5, 23.7), (90.7, 25.9), (88.9, 28.4), (86.5, 29.3),
              (82.6, 29.7), (80.1, 30.7), (78.0, 32.2), (76.6, 35.3), (77.0, 37.6), (78.0, 40.0), (78.4, 43.1),
              (78.4, 46.5), (77.5, 48.9), (76.3, 50.0), (74.0, 51.0), (72.3, 52.2), (71.0, 53.4), (69.2, 54.4),
              (66.6, 55.3), (63.7, 56.1), (61.7, 57.6), (61.3, 59.2), (61.3, 63.5), (40.0, 63.5), (40.0, 14.4)]
    p.append(part(s.ring(gilder), 0, 27.0))

    # Its mark: the Roosevelt Memorial's front, the attic over four columns and the great arch.
    mark = ['..#######..',
            '..#######..',
            '###########',
            '.#.#####.#.',
            '.#.##.##.#.',
            '.#.#...#.#.',
            '.#.#...#.#.',
            '.#.#...#.#.',
            '###########']
    # Seen from Central Park West, looking west-north-west at the memorial, the Rose Center to its right.
    return {'o': outline, 'p': p, 'v': 299, 'g': mark}
