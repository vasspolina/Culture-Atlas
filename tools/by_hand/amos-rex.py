"""Amos Rex, Mannerheimintie 22-24, Helsinki: the Lasipalatsi (Glass Palace) and the museum beneath its square.

Lasipalatsi: Viljo Revell, Heimo Riihimäki and Niilo Kokko, 1935-36, a white functionalist block put up as a temporary
building. Amos Rex: JKMM Architects (Asmo Jaaksi), built 2016-18, opened 30 August 2018. The galleries lie under
Lasipalatsinaukio, the square inside the block's bend. Above ground they show as five tiled mounds with tilted round
skylights. The 1936 clock chimney of the old bus station stands among them. The museum also uses the Lasipalatsi
building and its Bio Rex cinema.

No other hand drawing covers Lasipalatsi. Kiasma (kiasma-museum-of-contemporary-art.py) is the nearest, about 75 m north
across Mannerheiminaukio.

Sources: the outline and the split into wings are OpenStreetMap's: way 8035238 (Lasipalatsi), part 89401466 (the
three-storey Bio Rex wing on Simonkatu) and part 89401464 (the three-storey glazed restaurant block at the bend). The
five mounds are relations 8525159, 8525161 and 8535506, which a mapper traced from Helsinki's 2018 orthophoto. The
first of these joins three mounds in one ring; they are drawn here as three circles fitted to it. The clock chimney
is way 28775756. Photographs from Wikimedia Commons: "Mannerheimintie 22-24, Simonkatu 1. - Helsinki 2013 - G27518"
(aerial view from the south-east, before the mounds), "Lasipalatsi 2018.jpg" (the Café Java corner and the glazed
block), "Lasipalatsi ja Amos Rexin kattoikkunat.jpg" (mounds, the Bio Rex wall and the long wing from the square),
"Amos Rex aukio.jpg" (the mounds from under the colonnade), "Glass Palace Square and Amos Rex Helsinki Finland 01.jpg"
(the square and chimney from the west), "Lasipalatsi tower, Helsinki - DSC03806.JPG" (the chimney).
Published figures: Lasipalatsi has 2 storeys (Finnish Wikipedia). The largest mound is 9.45 m tall and 32.4 m across
(Azure magazine). The height is probably taken from the gallery floor, so its rise above the square is estimated here
at 5.5 m from the photographs. All other heights are estimates from the photographs: the two-storey wings 9 m, the
glazed block 12.5 m, the Bio Rex wing 14 m, the other mounds 3 to 4.5 m, the chimney about 22 m to its cap.
Each mound is drawn as stacked rings that narrow faster near the ground, giving its flared bell shape. The skylights
are left out.

The frame is h.site(0): `along` runs north and `out` runs east, in metres from the pin, which is OpenStreetMap's Amos Rex
node at the entrance in the Simonkatu wing.
"""

# OpenStreetMap way 8035238, Lasipalatsi, [lon, lat].
LASIPALATSI = [[24.9356314, 60.1704505], [24.9355665, 60.1705385], [24.9356755, 60.1705806], [24.9360486, 60.1707189],
               [24.9360367, 60.1707262], [24.9360817, 60.1707435], [24.9361225, 60.1707591], [24.9361346, 60.1707511],
               [24.9363191, 60.1708221], [24.9364904, 60.1707094], [24.9373965, 60.1701105], [24.9374355, 60.1700841],
               [24.937472, 60.1700598], [24.9375931, 60.1699772], [24.9373623, 60.169892], [24.9371716, 60.1698215],
               [24.9369999, 60.1697579], [24.9368152, 60.1696896], [24.9367427, 60.169738], [24.9366869, 60.1697753],
               [24.9368717, 60.1698437], [24.9370434, 60.1699072], [24.9372341, 60.1699778], [24.937264, 60.1699888],
               [24.9372324, 60.1700099], [24.9371941, 60.1700355], [24.9370389, 60.1701389], [24.9369468, 60.1701019],
               [24.9363733, 60.1704844], [24.9363054, 60.1704821], [24.9362533, 60.1704793], [24.9356314, 60.1704505]]
# Part 89401466: the Bio Rex wing on Simonkatu, three storeys.
BIO_REX = [[24.9361346, 60.1707511], [24.9362961, 60.1706518], [24.9365319, 60.1704944], [24.9363733, 60.1704844],
           [24.9363054, 60.1704821], [24.9362533, 60.1704793], [24.9356314, 60.1704505], [24.9355665, 60.1705385],
           [24.9356755, 60.1705806], [24.9360486, 60.1707189], [24.9360367, 60.1707262], [24.9360817, 60.1707435],
           [24.9361225, 60.1707591], [24.9361346, 60.1707511]]
# Part 89401464: the glazed restaurant block where the Mannerheimintie wing meets the south wing.
GLAZED = [[24.9371941, 60.1700355], [24.9373965, 60.1701105], [24.9374194, 60.170119], [24.9374952, 60.1700684],
          [24.937472, 60.1700598], [24.9374526, 60.1700526], [24.9372699, 60.1699849], [24.937264, 60.1699888],
          [24.9372324, 60.1700099], [24.9371941, 60.1700355]]

# The mounds: (along, out) of the centre, radius, height above the square, in metres.
MOUNDS = [(-80.6, 6.5, 15.8, 5.5),    # the largest, 32.4 m across (published)
          (-60.2, -14.8, 12.0, 4.5),
          (-42.6, -0.9, 8.5, 3.5),
          (-37.6, -14.1, 4.3, 3.0),
          (-46.0, -24.5, 4.0, 3.0)]
CHIMNEY = (-71.4, -5.3)


def draw(h):
    s = h.site(0)
    P = h.part
    parts = [P(LASIPALATSI, 0, 9.0, 0, 'flat'),
             P(BIO_REX, 0, 14.0, 0, 'flat'),
             P(GLAZED, 0, 12.5, 0, 'flat')]

    rings = [LASIPALATSI]
    for a, o, r, ht in MOUNDS:
        rings.append(s.circle(a, o, r, 28))
        n = 7 if r > 6 else 4
        for i in range(n):
            z0, z1 = ht * i / n, ht * (i + 1) / n
            rad = r if i == 0 else r * (1 - ((z0 + z1) / 2 / ht) ** (1 / 1.7))
            if i == n - 1:
                parts.append(P(s.circle(a, o, rad, 20), z0, z1, z1 - z0, 'cone'))
            else:
                parts.append(P(s.circle(a, o, rad, 28), z0, z1))

    a, o = CHIMNEY
    rings.append(s.circle(a, o, 3.3, 16))
    parts += [P(s.circle(a, o, 3.3, 20), 0, 1.6),         # the base of the spiral ramp
              P(s.circle(a, o, 1.7, 20), 0, 9.6),         # the lower drum
              P(s.circle(a, o, 2.1, 20), 9.6, 11.6),      # the clock collar
              P(s.circle(a, o, 1.0, 16), 11.6, 21.6),     # the shaft
              P(s.circle(a, o, 1.25, 16), 21.6, 22.2)]    # the cap

    return {
        'o': rings,
        'p': parts,
        'v': 60,
        'g': ['.....#.....',
              '.....#.....',
              '.....#.....',
              '.....#.....',
              '.....#.....',
              '....###....',
              '.....#.....',
              '.....#.....',
              '..#..#...#.',
              '.###.#..###',
              '###########'],
    }
