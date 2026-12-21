"""KW Institute for Contemporary Art (Kunst-Werke Berlin), Auguststrasse 69, Berlin-Mitte: a former margarine factory
taken over by Klaus Biesenbach and friends in 1991 and opened as KW in 1992. The record is the organisation; the
building it stands for is its house at Auguststrasse 69, the OpenStreetMap node that carries the record's name and
whose coordinates are the record's pin. The complex is drawn as it stands round its courtyard: the listed front
house on the street (second half of the 18th century), the side wings, the Gruenderzeit factory's five-storey
transverse building (Quergebaeude) at the back, Dan Graham's Cafe Bravo (two glass-and-steel cubes, one turned,
with Johanne Nalbach) in the courtyard, and the exhibition hall of about 400 square metres that Hans Duettmann
added behind the transverse building in the late 1990s. The white six-storey block east of the courtyard
(Auguststrasse 68 and the building behind it) is a neighbour and is not drawn.

Sources: OpenStreetMap ways 550667739 (Auguststrasse 69: the front house with both side wings, Baudenkmal
09035057), 24362543 (the transverse building, the rear of the east wing and the strip west of the courtyard),
80373918 and 80373919 (the two cubes of Cafe Bravo) and 165967541 (the hall), kept as the outline; their plans are
taken over, their storey counts (4, 4, 1) are not. German Wikipedia (front house 18th century, factory from the
Gruenderzeit, Duettmann's hall of 400 square metres at the Quergebaeude, about 2,000 square metres of exhibition
space on five floors). Esri World Imagery, zoom 19 (roofs: the front house's tiled roof with dormers, ridge along
the street; tiled gabled roofs on both wings; the transverse building's wide tiled roof with a row of skylights,
hipped where it turns into the east wing; a flat grey roof and a dark flat roof on the strip west of the
courtyard; the hall's dark flat roof with a square raised rooflight in its middle). Wikimedia Commons photographs:
"Berlin, Mitte, Auguststrasse 69, Wohnhaus, Kunst-Werke.jpg" and "161123 KW 0060 LQ.jpg" (the street front: eleven
bays, a stone plinth with basement windows, two tall storeys, a cornice, a tiled roof with five dormers),
"KW-Berlin Auguststr Innenhof.jpg" (the courtyard looking north: the west wing of two storeys with dormers on the
left, Cafe Bravo at the foot of a taller plain white block, the transverse building of five storeys behind with
skylights in its roof), "Cafe Bravo.jpg" (the two cubes, about one and a half times a person's reach high).

Published: the plan (the mapped outlines agree with the aerial). No heights are published. Estimates, from the
photographs by storey: front house eaves 10.5 m, ridge 15.5 m; west wing eaves 9 m, ridge 12.5 m; east wing
eaves 14 m, ridge 17.5 m at the front, rising to the transverse building's 19 m eaves and 23.5 m ridge at the
back; the white block west of the courtyard 20 m, the low strip in front of it 6 m; Cafe Bravo 4.5 m; the hall
8 m with its rooflight to 9.2 m. The hall's height is the least certain figure (the aerial shows its roof but no
photograph of it from outside was seen).

`along` runs east-north-east (bearing 73.55) along the street front, from its west corner (52.526715, 13.3948072);
`out` runs square to it, towards the street (south-south-east), so the complex lies at negative out: the front
house between out -11.7 and 0, the courtyard to about out -50, the transverse building to out -64, the hall to
out -88.
"""

FRONT_WING = [[13.3951814, 52.5267822], [13.3949477, 52.5270618], [13.394875, 52.5270436], [13.3949955, 52.5268839],
              [13.3950287, 52.5268901], [13.3950452, 52.5268683], [13.3949225, 52.5268456], [13.3948037, 52.5268237],
              [13.3946875, 52.5270128], [13.3946077, 52.5269974], [13.3947429, 52.5268062], [13.3948072, 52.526715],
              [13.3949777, 52.5267456], [13.3951814, 52.5267822]]
REAR = [[13.3949477, 52.5270618], [13.394875, 52.5270436], [13.3948573, 52.5270399], [13.3947651, 52.527168],
        [13.3947138, 52.5271803], [13.3946523, 52.5271633], [13.3946563, 52.527158], [13.3946205, 52.5271481],
        [13.3946165, 52.5271534], [13.3945928, 52.5271468], [13.3946325, 52.5270959], [13.3946372, 52.5270959],
        [13.394693, 52.5270965], [13.394695, 52.5270616], [13.3946572, 52.5270605], [13.394711, 52.5270468],
        [13.3946875, 52.5270128], [13.3946077, 52.5269974], [13.3944428, 52.5272304], [13.394753, 52.5273196],
        [13.3947724, 52.5272989], [13.3948164, 52.5272398], [13.3949477, 52.5270618]]
HALL = [[13.3947357, 52.5273403], [13.394753, 52.5273196], [13.3944428, 52.5272304], [13.3944284, 52.5272522],
        [13.3943918, 52.5272989], [13.3943207, 52.5273899], [13.3942989, 52.5274183], [13.3945867, 52.5275007],
        [13.3946045, 52.5274802], [13.3947357, 52.5273403]]
BRAVO_TURNED = [(1.6, -34.1), (4.2, -37.3), (1.1, -39.8), (-1.5, -36.6)]
BRAVO_SQUARE = [(-0.1, -40.1), (3.6, -39.2), (4.6, -42.9), (1.0, -43.9)]


def draw(h):
    s = h.site(73.55, 52.526715, 13.3948072)
    part = h.part
    p = []

    def gabled(pts, eave, ridge):
        r = s.ring(pts)
        p.append(part(r, 0, eave))
        p.append(part(r, eave, ridge, ridge - eave, 'gabled'))

    # The front house on Auguststrasse: plinth, two tall storeys, cornice, tiled roof with its ridge along the street.
    gabled([(0.0, 0.0), (26.4, 0.0), (24.4, -11.7), (-1.3, -11.0)], 10.5, 15.5)
    # The west wing: two storeys with dormers in a tiled roof, running back along the west side of the courtyard.
    gabled([(-1.3, -11.0), (3.2, -11.7), (1.6, -34.1), (-4.1, -34.0)], 9.0, 12.5)
    # The east wing, front half and back half, rising to the transverse building.
    gabled([(24.4, -11.7), (17.6, -14.4), (14.8, -33.8), (20.1, -34.3)], 14.0, 17.5)
    gabled([(20.1, -34.3), (14.8, -33.8), (13.5, -33.7), (11.5, -49.2), (17.1, -51.0), (17.1, -55.9)], 19.0, 23.5)
    # The transverse building of the factory: five storeys of galleries under a wide tiled roof with skylights.
    gabled([(-0.3, -50.2), (11.5, -49.2), (17.1, -51.0), (16.1, -63.0), (15.5, -65.6), (-7.4, -62.0), (-5.9, -50.4)],
           19.0, 23.5)
    # The strip west of the courtyard: a plain white block against the transverse building, a low part in front.
    p.append(part(s.ring([(-5.9, -50.4), (-0.3, -50.2), (0.7, -44.0), (1.0, -43.9), (-0.1, -42.0), (-5.1, -42.0)]),
                  0, 20.0))
    p.append(part(s.ring([(-5.1, -42.0), (-0.1, -42.0), (-0.1, -40.1), (1.1, -39.8), (-1.5, -36.6), (1.6, -34.1),
                          (-4.1, -34.0)]), 0, 6.0))
    # Cafe Bravo: Dan Graham's two glass cubes in the courtyard, one turned against the other.
    p.append(part(s.ring(BRAVO_TURNED), 0, 4.5))
    p.append(part(s.ring(BRAVO_SQUARE), 0, 4.5))
    # Hans Duettmann's exhibition hall behind the transverse building: one high flat-roofed storey, a square rooflight.
    p.append(part([HALL[i] for i in range(len(HALL))], 0, 8.0))
    p.append(part(s.box(-4.7, 7.3, -81.0, -69.0), 8.0, 9.2))
    return {
        'o': [FRONT_WING, REAR, HALL],
        'p': p,
        'v': 343.5,   # looking north-north-west at the street front on Auguststrasse
        'g': [
            '..#..#..#..',
            '..#..#..#..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#####.#####',
        ],
    }
