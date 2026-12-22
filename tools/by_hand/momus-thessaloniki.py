"""MOMus, Thessaloniki: the Lazariston Monastery (Moni Lazariston), Kolokotroni 21-27, Stavroupoli.

MOMus is a group of museums in several buildings. The record's pin (40.666, 22.936) is a rounded point about 0.9 km
north-east of the monastery and stands on no MOMus building; the monastery is drawn because it houses the group's
Museum of Modern Art (Costakis Collection, the former State Museum of Contemporary Art, founded 1997) and OpenStreetMap
puts the museum's own point inside it. The port warehouses (Photography, Contemporary Art at B1) are 2.7 km south.

The monastery was begun in 1886 by the Lazarist (Vincentian) fathers as a seminary; its planned west wing was never
built, and the complex was restored and extended for Thessaloniki's year as European Capital of Culture (1996-97).
Only the historic L is drawn: the long east wing and the north wing with its taller crenellated pavilion. The 1997
west wing (the State Theatre's stages, with the curved auditorium) is a separate modern building and is left out.

Sources: OpenStreetMap way 178602215 and its building parts (levels: east wing 3, north wing 2, pavilion 3, courtyard
annex untagged), whose rectangular plan matches Esri aerial imagery; two photographs on blog.thessaloniki.travel
(a night view from the south over the courtyard, a concert view of the east wing's courtyard face). Plan dimensions
are from the mapped outline. Heights are estimated from the photographs: tall storeys of about 4.5 m, so the
three-storey parts reach eaves at about 14 m under hipped tile roofs with dormers, the two-storey north wing about
10 m. No published heights were found.

Frame: origin at the outer north-east corner of the L; `along` runs 204 degrees (south-south-west, down the east
wing); `out` runs to its right, 294 degrees (west-north-west, along the north wing).
"""


def draw(h):
    s = h.site(204, 40.6581829, 22.931714)
    P = h.part
    parts = [
        # east wing, three storeys, hipped tile roof; the south end has a pedimented gable
        P(s.box(0, 45, 0, 15), 0, 19, 5, 'hipped'),
        # north wing between the corner and the pavilion, two storeys, hipped roof
        P(s.box(0, 9, 15, 44.7), 0, 14, 4, 'hipped'),
        # low annex in the courtyard at the foot of the north wing (terrace with steps)
        P(s.box(9, 16.8, 15, 44.2), 0, 4.5),
        # west pavilion of the north wing, three storeys, crenellated stepped gable to the courtyard
        P(s.box(-8.8, 9, 44.7, 63.2), 0, 19, 4, 'gabled'),
        # lower range north of the pavilion's west half
        P(s.box(-8.8, -0.3, 63.2, 71.4), 0, 9),
        # the pavilion's stepped gable, raised above its courtyard face in three steps
        P(s.box(7.6, 9, 46, 62), 14, 16),
        P(s.box(7.6, 9, 49, 59), 14, 17.5),
        P(s.box(7.6, 9, 52, 56), 14, 19.5),
        # pediment over the east wing's south end
        P(s.box(43.6, 45, 3.5, 11.5), 14, 17.5),
    ]
    # dormers on the east wing's courtyard roof slope
    parts += [P(s.box(a, a + 1.8, 12.2, 13.8), 13.5, 16) for a in (8, 16, 24, 32)]
    o = [s.ring([(44.9, 15.0), (44.9, 0.2), (0, 0), (-0.2, 44.7), (-8.8, 44.6), (-8.9, 71.3), (-0.4, 71.4),
                 (-0.3, 63.2), (8.8, 63.4), (9.0, 44.2), (16.8, 44.2), (16.8, 14.8), (44.9, 15.0)])]
    g = [
        '..#......#.',
        '.###....###',
        '.###...####',
        '.###...#..#',
        '.########.#',
        '.#.#.#.##.#',
        '.########.#',
        '###########',
    ]
    # camera looks north-north-east from the courtyard side, onto the pavilion and the east wing's courtyard face
    return {'o': o, 'p': parts, 'v': 24, 'g': g}
