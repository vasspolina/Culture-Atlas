"""Museu da Chácara do Céu, Rua Murtinho Nobre 93, Santa Teresa, Rio de Janeiro: the house Raymundo Castro Maya had built
from 1954 to a design by Wladimir Alves de Souza (Rio Memórias), now a museum.

Two plain two-storey blocks and the hall between them make a court open to the garden; behind, a glass room with a
balcony stands on round columns over the drive; a taller brick-faced block closes the north-east end.

Measured: plan and north-east elevation, both from the scale drawings Ibram publishes in its museum register
(cadastro.museus.gov.br, item 284383): walls 8.9 m above the main floor, brick block 12.4 m, glass room 5.1 m, drive
2.4 m below. Placed on the building's outline in OpenStreetMap and an Esri satellite picture. Estimated from Flickr
photographs of the garden front and of the drive: the height of the side gallery (4.2 m) and its terrace rail, and which
part of the end block is the tall one. The garden lies one storey above the drive; the drawing stands on flat ground at
the level of the drive, with a strip of the lawn raised in front. The modern annexe on the slope below is left out:
no photograph of its walls was found.

`along` runs north-east with the garden front, `out` runs south-east, from the garden to the drive.
"""


def draw(h):
    s = h.site(54.5, -22.918062, -43.183007)
    P = h.part
    K = 37.8        # pixels of the published plan to the metre

    def b(x0, x1, y0, y1):
        return s.box((x0 - 125) / K, (x1 - 125) / K, (y0 - 511) / K, (y1 - 511) / K)

    F = 2.4         # the main floor, above the drive
    T = F + 8.9
    p = [
        # the raised lawn: the court and a strip before the front
        P(b(-20, 1274, -110, 0), 0, F), P(b(379, 663, 0, 304), 0, F), P(b(-20, 125, 0, 57), 0, F), P(b(917, 1274, 0, 128), 0, F),
        # south-west wing, north-east wing, the hall between and its continuation to the end wall
        P(b(125, 379, 0, 511), 0, T), P(b(663, 917, 0, 304), 0, T), P(b(379, 917, 304, 511), 0, T),
        P(b(917, 1117, 128, 511), 0, T),
        # the end block, faced in brick, its inner part a storey higher
        P(b(1060, 1274, 128, 196), 0, T), P(b(1060, 1274, 196, 408), 0, F + 12.4),
        # the side gallery with a terrace on its roof
        P(b(0, 125, 57, 455), 0, F + 4.2),
        P(b(0, 4, 57, 455), F + 4.2, F + 5.1), P(b(0, 125, 57, 61), F + 4.2, F + 5.1), P(b(0, 125, 451, 455), F + 4.2, F + 5.1),
        # the glass room: floor slab with the balcony round it, the room, its roof slab
        P(b(382, 994, 511, 866), F - 0.1, F + 0.2),
        P(b(432, 945, 511, 808), F + 0.2, F + 3.7), P(b(425, 952, 511, 818), F + 3.7, F + 5.1),
        P(b(382, 994, 864, 866), F + 0.2, F + 1.2), P(b(382, 384, 511, 866), F + 0.2, F + 1.2), P(b(992, 994, 511, 866), F + 0.2, F + 1.2),
        # its columns
        *[P(s.circle((x - 125) / K, (800 - 511) / K, 0.25, 12), 0, F - 0.1) for x in (445, 565, 690, 810, 932)],
        # the awning over the court door, the first-floor balconies of the two wings
        P(b(420, 622, 250, 304), F + 2.6, F + 2.9),
        P(b(200, 302, -30, 0), F + 4.2, F + 5.2), P(b(740, 845, -30, 0), F + 4.2, F + 5.2),
    ]
    # Mark: the garden front, two blocks and the court between them.
    g = ['##.........',
         '##.........',
         '####...####',
         '###########',
         '#..#####..#',
         '#..#.#.#..#',
         '###########',
         '#..#...#..#',
         '#..#...#..#',
         '#..#...#..#']
    o = s.ring([((x - 125) / K, (y - 511) / K) for x, y in (
        (0, 57), (125, 57), (125, 0), (379, 0), (379, 304), (663, 304), (663, 0), (917, 0), (917, 128), (1274, 128), (1274, 408),
        (1117, 408), (1117, 511), (994, 511), (994, 866), (382, 866), (382, 511), (125, 511), (125, 455), (0, 455))])
    return {'o': [o], 'p': p, 'v': 145, 'g': g}
