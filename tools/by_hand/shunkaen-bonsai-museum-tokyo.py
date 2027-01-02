"""Shunkaen Bonsai Museum, Niihori, Edogawa, Tokyo: the long two-storey Japanese house on the north side of the bonsai garden.
A tiled gable over the upper floor, a tiled lean-to roof over the wider ground floor, copper awnings along the garden, a
slightly taller and deeper west end, and a one-storey wing at the east.

Plan: the building's outline in Tokyo's open city model (PLATEAU, 2025), which fits the aerial picture of Japan's mapping
agency; the roof lines inside it are measured on that picture and on Esri's (Esri lies about 2 m west).
Heights: the city model gives one figure for the house, 9.0 m at its highest. The others are solved from two garden photographs
together (wabunka-lux.jp, livejapan.com) with that as the fixed height, good to about .5 m: main ridge 8.6, upper eaves 6.5,
foot of the upper floor 4.7, tiled eaves 3.5, awnings 2.4 at their edge.
Estimated: everything on the north side, which no photograph shows, and the east wing's heights (ridge 5.2, eaves 3.2).
Left out: the balcony, the gate, and the low planted sheds on the west and south of the garden (about 4 m in the city model).
`along` runs east (80 degrees), `out` runs south, to the garden.
"""


def draw(h):
    s = h.site(80, 35.7027, 139.8883)
    p = []

    def gable(a0, a1, back, ridge, front, eave, top):
        """A roof with its ridge running east and west."""
        p.append(h.part(s.box(a0, a1, back, front), eave - .2, eave))
        for o in back, front:
            p.append(s.slope([(a0, o), (a1, o)], [(a0, ridge), (a1, ridge)], eave + .02, top))
            p[-1][1] = eave

    def awning(a0, a1, o0, o1, z0, z1, n=4):
        """A thin sloping roof on the garden side, from z0 at o0 down to z1 at o1, in n strips."""
        for k in range(n):
            z = z0 + (z1 - z0) * (k + .5) / n
            p.append(h.part(s.box(a0, a1, o0 + (o1 - o0) * k / n, o0 + (o1 - o0) * (k + 1) / n), z - .15, z + .1))

    # Ground floor, with the tiled roof that runs out in front of the upper floor and past it at the east.
    p.append(h.part(s.box(-2.9, 18, -23.3, -14.6), 0, 3.3))
    p.append(h.part(s.box(-2.9, 19, -23.8, -13.5), 3.3, 3.5))
    p.append(s.slope([(-2.9, -13.5), (15.3, -13.5)], [(-2.9, -17.3), (15.3, -17.3)], 3.52, 4.75))
    p[-1][1] = 3.5
    for o in -13.5, -23.8:
        p.append(s.slope([(15.3, o), (19, o)], [(15.3, -19.9), (19, -19.9)], 3.52, 5.7 if o > -20 else 4.9))
        p[-1][1] = 3.5
    # Upper floor.
    p.append(h.part(s.box(-2.9, 15.3, -22.9, -17.3), 3.5, 6.3))
    gable(-2.9, 16, -23.5, -19.9, -16.5, 6.5, 8.6)

    # West end, a little taller and standing forward.
    p.append(h.part(s.box(-7.6, -2.9, -21.8, -15), 0, 6.7))
    gable(-8.4, -2.4, -22.4, -18.5, -14.3, 6.9, 9)

    # Copper awnings.
    awning(-8.3, -2.9, -15, -10.4, 3.3, 2.4)
    awning(-.9, 6.9, -14, -11, 3.3, 2.4)
    awning(6.9, 17.6, -14, -12.4, 3.1, 2.5, 2)

    # East wing, its ridge running north and south, joined to the house at the back.
    p.append(h.part(s.box(18, 21.4, -23.4, -18.8), 0, 3.2))
    p.append(h.part(s.box(21.4, 26.3, -21.5, -12), 0, 3))
    p.append(h.part(s.box(20.7, 26.9, -22, -10.9), 3, 3.2))
    for a in 20.7, 26.9:
        p.append(s.slope([(a, -22), (a, -10.9)], [(23.8, -22), (23.8, -10.9)], 3.22, 5.2))
        p[-1][1] = 3.2

    o = [s.ring([(-8.4, -22.4), (-2.9, -22.4), (-2.9, -23.8), (19, -23.8), (19, -23.4), (21.4, -23.4), (21.4, -22), (26.9, -22), (26.9, -10.9), (20.7, -10.9),
                 (20.7, -18.8), (19, -18.8), (19, -13.5), (17.6, -13.5), (17.6, -12.4), (6.9, -12.4), (6.9, -11), (-.9, -11), (-.9, -13.5), (-2.9, -13.5),
                 (-2.9, -10.4), (-8.4, -10.4)])]
    mark = ['...........',
            '.########..',
            '###########',
            '########.##',
            '########.##',
            '##.###...##',
            '##.......##']
    return {'o': o, 'p': p, 'v': 335, 'g': mark}
