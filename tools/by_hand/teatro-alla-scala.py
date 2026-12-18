"""Teatro alla Scala, Milan (Giuseppe Piermarini, 1776 to 1778; side bodies Pietro Pestagalli, 1835; stage tower and
elliptical tower Mario Botta, 2002 to 2004; tower on Via Verdi Botta with Emilio Pizzi, 2021 to 2023).

There is no mapped file. OpenStreetMap maps the theatre as one multipolygon without heights (relation 6552704: outer
way 4999063, the court by Via Filodrammatici as the inner way 440457156), the portico as a roof (way 440457174) and the
Casino Ricordi as a part (way 440457158); their corners are kept here. Positions of the stage tower, the elliptical
tower, the tiled roofs and the portico are read from Esri World Imagery (Vantor, 16 August 2025) over a metre grid;
the massing and heights from photographs on Wikimedia Commons ("20110725 Milano La Scala 5507.jpg", "Teatro La Scala,
Milano - panoramio.jpg", "Teatro alla Scala, Milano - veduta laterale da piazza della Scala.jpg", "Teatro alla Scala -
52894556808.jpg") and the Italian Wikipedia article.
Published: the Via Verdi tower rises 36 to 38 m above ground (Artribune, AGI) and matches the stage tower's height, so
the stage tower is drawn at 38 m and the new tower at 36 m. Estimated from the photographs, with the facade's width
(38.6 m, OSM) as the scale: the portico's terrace 10 m, the facade's attic balustrade 24 m, the pediment's apex 26 m,
the auditorium's ridge 32 m, the elliptical tower 35 m (a little below the stage tower in every view from the square),
the Casino Ricordi's eaves 19 m, the service blocks 18 to 26 m. The 2023 tower stands on OpenStreetMap's footprint of
the building it replaced (way 44833378, the Sanpaolo palazzina); the aerial view shows a tall block there, but its
exact setback from the street is not visible.
`along` runs south-west along the facade on Piazza della Scala, from the corner of Via Verdi (along = 0) to Via
Filodrammatici; `out` runs north-west, from the facade (out = 0) back to the stage and Via Verdi's far end.
"""
import math

OUTER = [[9.1889555, 45.4672132], [9.1889882, 45.4671979], [9.1891602, 45.4671113], [9.1891799, 45.4671269],
         [9.1893456, 45.4672465], [9.1893932, 45.4672809], [9.1894046, 45.4672894], [9.1894913, 45.4672319],
         [9.1895237, 45.4672133], [9.1896235, 45.4672928], [9.1896905, 45.4673423], [9.1897611, 45.4673946],
         [9.1898617, 45.4674658], [9.1889469, 45.4680751], [9.18883, 45.4679931], [9.1887982, 45.4680117],
         [9.188688, 45.467931], [9.1886654, 45.4679411], [9.1886535, 45.4679301], [9.1885964, 45.4678762],
         [9.1886326, 45.4678521], [9.1885779, 45.4677964], [9.1886242, 45.4677738], [9.1886428, 45.4677942],
         [9.1886345, 45.4677971], [9.188654, 45.4678101], [9.188732, 45.4677571], [9.1886563, 45.4676854],
         [9.1886001, 45.46763], [9.1885297, 45.4675625], [9.188502, 45.4675782], [9.1884141, 45.4675006],
         [9.1884058, 45.4674932], [9.1889555, 45.4672132]]
COURT = [[9.1889482, 45.4673861], [9.1890729, 45.4673034], [9.1891306, 45.4673466], [9.1890045, 45.4674257],
         [9.1890005, 45.4674059], [9.1889911, 45.4673937], [9.188975, 45.467389], [9.1889482, 45.4673861]]
VIA_VERDI = [[9.1887848, 45.4681829], [9.1886077, 45.4680721], [9.1885674, 45.4681145], [9.188485, 45.4680755],
             [9.1885683, 45.4680152], [9.188557, 45.4680013], [9.1885941, 45.4679742], [9.1885988, 45.4679773],
             [9.1886654, 45.4679411], [9.188688, 45.467931], [9.1887982, 45.4680117], [9.18883, 45.4679931],
             [9.1889469, 45.4680751], [9.1889255, 45.4680897], [9.1887848, 45.4681829]]


def draw(h):
    s = h.site(223, 45.467466, 9.189862)     # the facade's corner on Via Verdi
    part = h.part
    p = []
    # Everything the theatre covers, round the court, to the service blocks' height.
    p.append([[OUTER, COURT], 0, 18.0, 0, '', None, 0])
    # The facade block on the square: attic balustrade at 24 m, its tiled hipped roof behind, the pediment in front.
    p.append(part(s.box(0, 38.6, 0, 14), 0, 27.5, 3.5, 'hipped'))
    p.append(part(s.box(11.5, 26.5, 0, 16), 21.5, 26.0, 4.5, 'gabled'))
    # The carriage portico with its terrace, and the two side bodies of 1835, a step further back.
    p.append(part(s.box(10.5, 28, -6.5, 0), 0, 10.0))
    p.append(part(s.box(1, 10.5, -3, 0), 0, 9.5))
    p.append(part(s.box(28, 37.5, -3, 0), 0, 9.5))
    # The auditorium under its great tiled roof.
    p.append(part(s.box(0, 39, 14, 48), 0, 32.0, 7.0, 'hipped'))
    # The stage house, and Botta's stage tower on the facade's axis.
    p.append(part(s.box(0, 39, 48, 70), 0, 26.0))
    p.append(part(s.box(7.5, 37.5, 48, 68), 0, 38.0))
    # The service blocks behind the stage, to Via Verdi's far end.
    p.append(part(s.ring([(0, 70), (-0.9, 98.5), (12, 98.9), (12.2, 102.2), (24.7, 102.3), (25, 104.4), (34, 103.4),
                          (34, 99.5), (41.5, 98.4), (40.8, 94), (36.3, 95.1), (36.5, 86.6), (41, 86), (41, 70)]), 0, 24.0))
    # The Casino Ricordi on the square and the wing along Via Filodrammatici, under pitched roofs.
    p.append(part(s.ring([(38.7, 12.7), (66.2, 13.1), (68.4, 29.5), (68.8, 32.6), (56.8, 34.2), (55.7, 26.6), (37.9, 26.1)]),
                  0, 23.0, 4.0, 'hipped'))
    p.append(part(s.ring([(61, 34), (68.8, 32.6), (75.3, 85.2), (67, 85.6)]), 0, 21.0, 3.0, 'gabled'))
    # The elliptical tower of dressing rooms, set back behind the Casino; its south-east end overhangs the court.
    p.append(part(s.ring([(55 + 12 * math.cos(math.pi * i / 18), 59 + 20.5 * math.sin(math.pi * i / 18)) for i in range(36)]), 18.0, 35.0))
    # The tower of 2023 on Via Verdi, behind the stage, to the stage tower's height.
    p.append([[VIA_VERDI], 0, 36.0, 0, '', None, 0])
    # Its mark: the facade from the square, arcade, pediment, and the two towers above it.
    mark = ['##.######..',
            '##.######..',
            '##.######..',
            '.....#.....',
            '....###....',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '##.#.#.#.##',
            '###########']
    # Seen from Piazza della Scala: the camera looks north-west at the facade.
    return {'o': [OUTER, COURT, VIA_VERDI], 'p': p, 'v': 313, 'g': mark}
