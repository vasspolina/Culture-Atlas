"""Upper Belvedere, Vienna (Johann Lucas von Hildebrandt, 1717 to 1723, for Prince Eugene of Savoy).

The plan is OpenStreetMap's: fifteen parts, the three-storey middle, the two-storey wings, the four octagonal corner
pavilions and the porch on the pool side, inside an outline about 122 m long and 35 m deep; the city of Vienna's
survey agrees with it to 1 or 2 m. The heights are measured from the city's laser surface survey (Oberflaechenmodell,
open data, 0.5 m grid) and building model, above a ground at 37.0 m on the city's datum, halfway between the garden
side (about 1.4 m lower) and the forecourt on the pool side (about 1 m higher). Wings 14.7 m to the cornice and 19.1 m
to the flat top of the roof; the three-storey blocks 21 m and 27.4 m; the middle 21 m and 29.5 m; the corner pavilions
15 m with domes to 21.7 m; the open terraces between the pavilions at the two ends 5.5 m; the porch 15 m at the sides,
its ridge at 17.2 m, its curved gable at 19.4 m. Photographs of both long fronts and the city's aerial photograph show
the same roofs. Left out: the statues, the crest on the porch's gable (to about 24 m), the finials.
The Lower Belvedere and the stables beside the palace are not drawn.
`along` runs east-north-east with the long fronts; `out` runs south-south-east, to the pool; the garden and the Lower
Belvedere lie at negative `out`.
"""


def draw(h):
    m = h.mapped
    P = m['p']
    s = h.site(82)
    p = []

    def take(i, top, roof=0, shape='', across=0):
        p.append([P[i][0], 0, top, roof, shape, None, across])
    # The two-storey wings, their roofs sloping up to a flat top.
    take(9, 19.1, 4.4, 'mansard')
    take(10, 19.1, 4.4, 'mansard')
    # The three-storey blocks either side of the middle, under taller roofs of the same form.
    take(12, 27.4, 6.4, 'mansard')
    take(13, 27.4, 6.4, 'mansard')
    # The middle: the garden front's canted pavilion (the Marble Hall) under the highest roof, and the low neck behind it.
    take(11, 29.5, 8.5, 'hipped')
    take(6, 18.5)
    # The porch on the pool side, three arches, a low roof and a curved gable on its front.
    take(14, 17.2, 2.2, 'gabled', 1)
    p.append([[s.box(-3.8, 5.6, 16.4, 17.6)], 15.0, 19.4, 4.4, 'round', None, 1])
    # The four octagonal corner pavilions and their domes.
    for i in (2, 3, 4, 5):
        take(i, 21.7, 6.7, 'dome')
    # The terraces between the pavilions at each end, and the small porches on the garden side.
    take(7, 5.5)
    take(8, 5.5)
    take(0, 6.0)
    take(1, 6.0)
    # Its mark: the south front, domes at the ends, the roofs stepping up to the middle.
    mark = ['.....#.....',
            '..#######..',
            '..#######..',
            '.#.#####.#.',
            '###########',
            '#.#.###.#.#',
            '###########']
    # Seen across the pool, looking north-north-west at the south front.
    return {'o': m['o'], 'p': p, 'v': 352, 'g': mark}
