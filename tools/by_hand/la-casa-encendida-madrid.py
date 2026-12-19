"""La Casa Encendida, Ronda de Valencia 2, Madrid (Fernando Arbós y Tremanti, 1911-1913, for the Monte de Piedad;
restored for the cultural centre by Carlos Manzano, 1999-2002).

From the photographs on Wikimedia Commons (the front seen square-on from across the Ronda, "Casa Encendida (Madrid) 04.jpg";
the corner with Calle de Valencia, "La Casa Encendida, Madrid.jpg" and "La Casa Encendida - Ronda de Valencia - Madrid
01.jpg"; the roof terrace, "Madrid - 016.jpg"; the covered patio from above), Esri satellite imagery of the roof, and
OpenStreetMap's footprint (way 48761444, named La Casa Encendida, 5 levels), whose four corners match the block in the
imagery. Published: a neo-Mudéjar block of brick and granite round a central patio, four floors and a roof terrace,
a symmetrical front. Estimated from the square-on photograph, scaled by the 47.9 m frontage: the main cornice at 16 m and
its parapet at 17 m; the two corner pavilions, three bays (about 11.4 m) on each face, one attic storey higher, to 20.2 m
at the parapet with pinnacles to 21 m; the clock gable at the middle of the front to 19 m, its finial to 20.5 m.
From the imagery: low glazed roofs inside the corner pavilions' parapets, and the glazed pavilion of the terrace over the
patio, about 23 by 16 m, up to about the pavilions' cornice (19.4 m), with a wooden deck between it and the front.
`along` runs along the Ronda de Valencia from the corner with Calle de Valencia (east) to the corner with Calle del
Amparo; `out` runs from the front back into the block.
"""


def draw(h):
    C = [-3.6995392, 40.4060114]          # the corner of the Ronda with Calle de Valencia
    s = h.site(250, C[1], C[0])
    part = h.part
    # OpenStreetMap's footprint; its side walls lean a little off square to the front.
    o = [[-3.7002305, 40.4061297], [-3.7000645, 40.4061884], [-3.6999239, 40.4062382], [-3.6997221, 40.4063097],
         [-3.6996457, 40.4061851], [-3.6995392, 40.4060114], [-3.7000707, 40.4058644], [-3.7002305, 40.4061297]]

    def east(out):                         # the Calle de Valencia wall at a given out
        return 0.088 * out

    def west(out):                         # the Calle del Amparo wall
        return 47.93 + 0.081 * out

    def quad(a0, a1, o0, o1):              # a piece cut square at a0/a1, or flush with a side wall when given None
        e0 = east(o0) if a0 is None else a0
        e1 = east(o1) if a0 is None else a0
        w0 = west(o0) if a1 is None else a1
        w1 = west(o1) if a1 is None else a1
        return s.ring([(e0, o0), (w0, o0), (w1, o1), (e1, o1)])

    p = []
    # The block to the main cornice, the patio roofed over.
    p.append(part(o, 0, 16.0))
    # The parapet: along the front between the pavilions, and along both side streets behind them.
    p.append(part(quad(11.4, 36.5, 0, 0.5), 16.0, 17.0))
    for wall, inward, o1 in ((east, 0.5, 36.3), (west, -0.5, 32.2)):
        p.append(part(s.ring([(wall(11.0), 11.0), (wall(11.0) + inward, 11.0), (wall(o1) + inward, o1), (wall(o1), o1)]), 16.0, 17.0))
    # The corner pavilions: one attic storey over the cornice, a low glazed hipped roof inside the parapet,
    # pinnacles at the corners.
    for a0, a1, ea, wa in ((None, 11.4, None, 11.4), (36.5, None, 36.5, None)):
        p.append(part(quad(a0, a1, 0, 11.0), 16.0, 20.2))
        lo = east(1.0) + 1.0 if a0 is None else a0 + 1.0
        hi = west(1.0) - 1.0 if a1 is None else a1 - 1.0
        p.append(part(s.box(lo, hi, 1.0, 10.0), 19.6, 21.0, 1.4, 'pyramidal'))
        left = 0.0 if a0 is None else a0
        right = 11.4 if a0 is None else 47.93
        for pa, po in ((left, 0), (right - 0.9, 0), (east(10.1) if a0 is None else a0, 10.1),
                       (11.4 - 0.9 if a0 is None else west(10.1) - 0.9, 10.1)):
            p.append(part(s.box(pa, pa + 0.9, po, po + 0.9), 20.2, 21.0))
    # The clock gable at the middle of the front, facing the street, and its finial.
    p.append(part(s.box(21.65, 26.25, 0, 5.0), 16.0, 19.0, 2.0, 'gabled'))
    p.append(part(s.circle(23.95, 0.6, 0.5, 12), 18.6, 20.5, 1.2, 'cone'))
    # The glazed pavilion of the roof terrace over the patio.
    p.append(part(s.box(11.0, 34.0, 14.0, 30.0), 16.0, 19.4))

    # The mark: the front, two pavilions with pinnacles, the clock gable between them, three rows of windows.
    mark = ['#.#..#..#.#',
            '###..#..###',
            '###.###.###',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '##.##.##.##',
            '###########']
    # The front faces the Ronda to the south-southeast: the camera looks north-northwest at it.
    return {'o': [o], 'p': p, 'v': 340, 'g': mark}
