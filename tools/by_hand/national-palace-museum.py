"""National Palace Museum, Taipei, main building (Huang Baoyu, 1964 to 1965; extended 1967, 1970, 1984 and 1996;
renovated 2002 to 2007).

OpenStreetMap outlines the main building (way 203799171, "Main building of the National Palace Museum") with no
height. Sources: that outline; Esri satellite imagery of the site; the view from the hill to the south-east
(Wikimedia Commons, "NationalPalace_MuseumFrontView.jpg"); the Wikipedia article for the architect and dates. No
heights are published: every height here is estimated from that photograph, scaled by the facade's mapped length
(about 9 px to the metre) and checked against people on the plaza.
The building steps up its hill in terraces: at the front, grand stairs climb from the axial avenue to a lower plaza (the
roof of the entrance level, about 6 m); a glazed storey under the upper plaza (about 12 m); then the long cream-walled
block with a green-tiled eave, about 20 m, with an end pavilion at each side. On its roof stand the four-storey hall
under a hip-and-gable roof (ridge about 33.5 m) and two small square pavilions behind it (about 31 m). Heights are
measured from the avenue at the foot of the stairs; the rear floors are cut into the hill. Plan positions come from the
mapped outline and the satellite view (the roofs there lean about 6 m west, which is corrected).
`along` runs east-north-east along the facade, from the frontage's middle; `out` runs south-south-east, toward the
avenue and the Zhishan Road gate. The main facade stands at out = -24, the upper plaza's edge at out = 2, the stairs at
out = 40 to 49.
"""


def draw(h):
    s = h.site(64.8, 25.101957, 121.548685)
    part = h.part
    p = []
    # The entrance level: the lower plaza's podium, its narrower front terrace, and the grand stairs down to the avenue.
    p.append(part(s.box(-62, 65, 2, 19), 0, 6.0))
    p.append(part(s.box(-28, 28, 19, 40), 0, 6.0))
    for i, z in enumerate((4.5, 3.0, 1.5)):
        p.append(part(s.box(-20, 20, 40 + 3 * i, 43 + 3 * i), 0, z))
    # The glazed storey under the upper plaza.
    p.append(part(s.box(-47, 47, -23, 2), 0, 12.0))
    # The main block: the long front bar with its side wings, and the block behind, walls to 19.5 m.
    front_bar = s.box(-67.4, 68.2, -44, -23)
    rear = s.ring([(-38.9, -44), (40.2, -44), (40.4, -68.4), (29.1, -68.7), (29.1, -81.2), (9.1, -81.2), (9.1, -68),
                   (-8.6, -67.9), (-8.6, -75.3), (-28.2, -75.3), (-28.3, -69.8), (-38.9, -69.8)])
    p.append(part(front_bar, 0, 19.5))
    p.append(part(rear, 0, 19.5))
    # The green-tiled eave that runs round the top of the walls.
    p.append(part(s.box(-68.4, 69.2, -45, -22), 18.6, 20.5))
    p.append(part(s.box(-39.9, 41.2, -69.5, -44), 18.6, 20.5))
    # The two end pavilions, standing forward of the facade: a lower block, a recessed upper storey and a tiled roof.
    for a0, a1 in ((-63.4, -46.8), (46.6, 62.6)):
        p.append(part(s.box(a0, a1, -23, 9.0), 0, 17.0))
        p.append(part(s.box(a0 - 0.8, a1 + 0.8, -23.8, 9.8), 16.0, 18.0))
        p.append(part(s.box(a0 + 1.5, a1 - 1.5, -10, 5), 18.0, 23.0))
        p.append(part(s.box(a0 + 0.3, a1 - 0.3, -11.2, 6.2), 22.8, 27.5, 4.7, 'hipped'))
    # On the roof: the raised strips either side of the hall, with tiled eaves.
    for a0, a1 in ((-25, -14), (14, 25)):
        p.append(part(s.box(a0, a1, -57, -32), 20.5, 22.5))
        p.append(part(s.box(a0 - 0.8, a1 + 0.8, -57.8, -31.2), 21.8, 23.0))
    # The hall at the top (the fourth floor): its balustraded terrace, walls, and hip-and-gable roof.
    p.append(part(s.box(-14, 14, -58, -30), 20.5, 22.2))
    p.append(part(s.box(-11.5, 11.5, -55, -33), 22.2, 27.5))
    p.append(part(s.box(-14, 14, -57.5, -30.5), 27.3, 33.5, 6.2, 'hipped'))
    # The two small square pavilions behind it.
    for a in (-32, 32):
        p.append(part(s.box(a - 6, a + 6, -50, -38), 20.5, 22.0))
        p.append(part(s.box(a - 4, a + 4, -48, -40), 22.0, 26.3))
        p.append(part(s.box(a - 5.8, a + 5.8, -49.8, -38.2), 26.1, 30.8, 4.7, 'pyramidal'))
    # The ground it covers: the mapped outline, with the entrance podium and stairs added in front.
    o = s.ring([(-28.2, -75.3), (-8.6, -75.3), (-8.6, -67.9), (9.1, -68), (9.1, -81.2), (29.1, -81.2), (29.1, -68.7),
                (40.4, -68.4), (40.2, -42.6), (68.2, -42.7), (68.2, -25.1), (62.6, -25.1), (62.6, 2), (65, 2), (65, 19),
                (28, 19), (28, 40), (20, 40), (20, 49), (-20, 49), (-20, 40), (-28, 40), (-28, 19), (-62, 19),
                (-62, 2.5), (-63.4, 2.5), (-63.4, -23), (-67.4, -23), (-67.4, -44.1), (-38.9, -44.1), (-38.9, -69.8),
                (-28.3, -69.8)])
    # Its mark: the hall's roof between the two small pavilions, the long tiled eave, the facade's door, the stairs.
    mark = ['....###....',
            '.#.#####.#.',
            '###.#.#.###',
            '.#.#####.#.',
            '###########',
            '#.#.....#.#',
            '#.#..#..#.#',
            '###########',
            '..#######..',
            '.#########.']
    # Seen from the avenue, looking north-north-west up the stairs at the facade.
    return {'o': [o], 'p': p, 'v': 335, 'g': mark}
