"""Listasavn Foroya, the National Gallery of the Faroe Islands, Gundadalsvegur 9, Torshavn, at the north end of the
Vidarlundin park. Two builds joined in one black-stained timber complex: Listaskalin, the exhibition hall of 1970
(J.P. Gregoriussen), a plain black block with pent roofs and skylights, and the extension of 1993 (Niels F. Truelsen
with Gregoriussen), pavilions with saddle and pyramid roofs in the manner of Faroese boathouses (art.fo/building,
lex.dk). The extension and renovation contracted in March 2026 is not drawn.

Sources: the OpenStreetMap outline (way 44437182, 35 corners, which agrees with the aerial imagery to a metre or
two); Esri World Imagery at about 0.14 m a pixel, which shows three square pavilions down the west side, each with a
pyramid roof and a glass pyramid lantern, rows of east-west roof lights over the long east wing and the middle
block, and a north block turned about 17 degrees with several parallel gables; the Commons photograph
"Listasavn Foroya.jpg" (2010, the pyramid pavilions seen from the park, with a low glass-walled gabled wing); and a
1995 Faroese stamp showing the row of gables over a stone wall.

Published: none of the heights or dimensions. Plan positions are taken from the mapped outline. Estimated from the
photograph, scaled from a door: pavilion walls 6 m, pyramid roofs to 8.5 m, glass lanterns to 10 m; from the
imagery and the photograph: the east wing and middle block about 4.5 m with sawtooth roof lights, the north block
4 m at the eaves and 6.5 m at the ridges, the low links between the pavilions 3.5 m.

`along` runs north (bearing 0) and `out` east, from the pin, which stands on the north block (the entrance). The
north block has its own frame, `n`, turned to bearing 343 at its south-west corner.
"""

OUTLINE = [
    [-6.7808608, 62.0172355], [-6.7807222, 62.0172335], [-6.7807266, 62.0172172], [-6.7805491, 62.0172111],
    [-6.7805447, 62.0172528], [-6.7805036, 62.0172538], [-6.7804928, 62.0174549], [-6.7805469, 62.0174549],
    [-6.7805404, 62.0175321], [-6.7804928, 62.0175311], [-6.7804928, 62.0175717], [-6.7804322, 62.0175697],
    [-6.7804343, 62.0176204], [-6.7804863, 62.0176204], [-6.7804863, 62.0176682], [-6.7803564, 62.0176966],
    [-6.7804062, 62.0177748], [-6.7803326, 62.0177901], [-6.7803802, 62.017851], [-6.7804603, 62.0178378],
    [-6.7805296, 62.0179485], [-6.7807634, 62.017913], [-6.7806378, 62.01772], [-6.7808197, 62.0176966],
    [-6.7808283, 62.0175575], [-6.7809301, 62.0175615], [-6.7809409, 62.0174732], [-6.7808608, 62.0174722],
    [-6.7808608, 62.0174386], [-6.7809041, 62.0174417], [-6.7808976, 62.0173584], [-6.7808153, 62.0173554],
    [-6.7808262, 62.0173239], [-6.7808694, 62.0173239], [-6.7808608, 62.0172355],
]


def draw(h):
    s = h.site(0)
    p = []

    # three pyramid pavilions of 1993 down the west side, each with a glass lantern
    for a0, a1, o0, o1 in [(-29.5, -19.5, -20.5, -9.5), (-42.3, -32.6, -18.8, -8.3), (-55.8, -45.8, -17.0, -6.5)]:
        p.append(h.part(s.box(a0, a1, o0, o1), 0, 8.5, 2.5, 'pyramidal'))
        ac, oc = (a0 + a1) / 2, (o0 + o1) / 2
        p.append(h.part(s.box(ac - 1.8, ac + 1.8, oc - 1.8, oc + 1.8), 8.2, 10.0, 1.7, 'pyramidal'))
    # low links between the pavilions
    p.append(h.part(s.box(-32.6, -29.5, -17.5, -8.0), 0, 3.5))
    p.append(h.part(s.box(-45.8, -42.3, -16.5, -7.5), 0, 3.5))

    # the long east wing and the middle block: rows of east-west roof lights (sawtooth)
    a = -58.0
    while a < -6.0:
        a1 = min(a + 4.3, -6.0)
        if a1 <= -19.5:
            o0, o1 = -8.0, (2.1 if a < -53.8 else 2.7)
        else:
            o0, o1 = -14.8, (5.7 if -18.6 < a1 <= -13.0 else 3.0)
        p.append(h.part(s.box(a, a1, o0, o1), 0, 4.5, 1.2, 'skillion'))
        a = a1

    # the north block, turned, with parallel gables (ridges running east-north-east)
    sw = s.at(-1.9, -4.9)
    n = h.site(343, sw[1], sw[0])
    p.append(h.part(n.box(-7.5, 0.0, 0.0, 13.2), 0, 4.0))
    for i in range(5):
        p.append(h.part(n.box(i * 4.52, (i + 1) * 4.52, 0.0, 13.0), 0, 6.5, 2.5, 'gabled'))
    # the low wing on its east side
    p.append(h.part(n.box(2.5, 10.0, 12.5, 17.3), 0, 3.5))

    mark = [
        '.#...#...#.',
        '###.###.###',
        '###########',
        '###########',
        '###########',
        '###########',
    ]
    return {'o': [OUTLINE], 'p': p, 'v': 70, 'g': mark}
