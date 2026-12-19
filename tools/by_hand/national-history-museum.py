"""National History Museum, Tirana (built 1978 to 1981, opened 28 October 1981; mosaic "The Albanians", 1980).

A stone-clad block of about 91 by 65 m around a courtyard on the north-west side of Skanderbeg Square. Two windowed end
wings, each about 21 m wide, frame a raised middle block whose front is the mosaic, 40 m long and 11 m high (published,
Wikipedia), carried on six square columns over the glazed entrance hall. The ground floor is set back under a 3 m
overhang on the outer faces.

Sources: OpenStreetMap (outline, courtyard, the 3 m overhang, the raised middle block and the six columns, all kept here
as mapped); Wikimedia Commons photographs: the front from the square (Museum Tirana 2018, Tirana Historical museum
Albania 2018.2), the front from the south-east at night (Tirana, museo nazionale di storia, 01), the building from the
Clock Tower (Skanderbeg Square from Clock Tower of Tirana), and the courtyard (cortile 01); Esri World Imagery, which
shows the middle block as a separate, lighter roof from the front to the courtyard. Published: the mosaic's 40 by 11 m.
Estimated from the photographs, scaled on the mosaic: end wings 21.5 m, middle block and mosaic top 24.5 m, mosaic
bottom 12.5 m, overhang underside 6 m, entrance platform 1.2 m. The column positions in the photographs match the
mapped ones to within a metre.

`along` runs east-north-east along the main front, from its west corner; `out` runs south-south-east, towards the
square, from the front wall (the back wall is at out = -65). The courtyard lies between along 21 and 70, out -53 and -21.
"""


def draw(h):
    s = h.site(78.08, 41.329049, 19.81665)
    part = h.part
    p = []
    WING, MID, UNDER = 21.5, 24.5, 6.0

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The end wings and the back range: upper floors to the outer faces, ground floor set back 3 m beneath.
    for a0, a1, o0, o1, g in ((0, 21.1, -65, 0, (3, 21.1, -62, -3)),
                              (70.2, 90.6, -65, 0, (70.2, 87.5, -62, -3)),
                              (21.1, 70.2, -65, -53.3, (21.1, 70.2, -62, -53.3))):
        box(a0, a1, o0, o1, UNDER, WING)
        box(*g, 0, UNDER)
    # The glazed links between the end wings and the middle block, set back from the front.
    box(21.1, 28.1, -21.2, -3, 0, WING)
    box(65.3, 70.2, -21.2, -3, 0, WING)
    # The middle block, raised above the wings: the entrance hall behind its glass wall, the upper front above it.
    box(28.1, 65.3, -22.9, -3, 0, MID)
    box(28.1, 65.3, -3, -1, UNDER, MID)
    # The mosaic, 40 by 11 m, standing forward on six columns.
    box(26.4, 66.4, -1, 2.2, 12.5, MID)
    for a in (34.1, 38.8, 43.8, 48.5, 53.6, 58.8):
        box(a - 0.55, a + 0.55, -0.9, 2.2, 0, 12.5)
    # The entrance platform and its steps, in front of the middle.
    box(20, 74, -3, 9, 0, 1.2)

    outline = [s.ring([(0.2, -65.0), (90.6, -65.0), (90.5, -25.7), (89.3, -25.7), (89.3, -21.3), (90.5, -21.3),
                       (90.6, 0), (65.3, 0), (65.3, 2.2), (28.1, 2.2), (28.1, 0), (0, 0), (0, -21.2), (1.5, -21.1),
                       (1.5, -26.1), (0.1, -26.0)]),
               s.ring([(21.1, -53.3), (70.2, -53.4), (70.2, -21.3), (21.1, -21.2)])]
    # Its mark: the two wings and the mosaic raised between them on its columns.
    mark = ['..#######..',
            '..#.#.#.#..',
            '###.###.###',
            '#.#######.#',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '###########']
    # The front faces the square, south-south-east: the camera looks north-north-west.
    return {'o': outline, 'p': p, 'v': 348, 'g': mark}
