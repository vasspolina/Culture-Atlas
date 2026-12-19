"""Opera national de Paris: its building here is the Palais Garnier (Charles Garnier, 1861 to 1875), the address in the
record. The company's other house, the Opera Bastille, is not drawn.

There is no mapped file for it. The outline is OpenStreetMap's way 54667456 ("Opera Garnier", wikidata Q187840), taken
from the OSM API and copied here. It matches the Esri satellite view: the front on the Place de l'Opera to the
south-south-east, the two round side pavilions (the Pavillon de l'Empereur to the west, the Pavillon des Abonnes to the
east) and the stepped rear block. OSM also maps the dome, the side domes and the stage house as building parts, but its
central block runs about 6 m past the front, so the parts are redrawn here, mostly at OSM's positions.
Published (fr.wikipedia, Dimensions, after Garnier's own book): main front 32.12 m high, the top of the stage roof
55.97 m above the place, the auditorium 31 m wide and 32 m deep, overall 155 to 173 m by 101 to 125 m. Estimated: the side
and rear wings at 26 m (OSM, and in proportion in the frontal photograph), the auditorium drum to 44 m and its copper
dome to 51 m with the crown to 54.5 m (OSM's figures, checked against the frontal photograph), the eaves of the stage
gable at 47 m and the gilded groups and Apollo above the roofline (measured on the photograph), the side pavilions'
drums 29 m and domes 36.5 m (OSM), and the low hipped roof over the grand staircase (seen from above, kept low because
the photograph shows nothing of it over the front). Views seen: the frontal photograph "Paris Opera full frontal
architecture, May 2009" (Wikimedia Commons) and the Esri satellite view.
`along` runs east-north-east across the front, from the rue Scribe side to the rue Halevy side; `out` runs
south-south-east, towards the Place de l'Opera. The building's axis lies at along = -5.4; the front stands between
out = 62 and 71.5, the dome's centre at out = 8.3, the stage house between out = -43 and -4.7, and the pin at 0, 0.
"""

OUTLINE = [[2.33235, 48.87148], [2.332346, 48.871479], [2.332349, 48.871474], [2.332342, 48.871473], [2.332347, 48.871465],
           [2.332303, 48.871456], [2.332298, 48.871462], [2.332249, 48.871453], [2.332252, 48.871447], [2.332212, 48.871439],
           [2.332209, 48.871446], [2.332196, 48.871448], [2.332191, 48.871455], [2.332138, 48.871445], [2.332141, 48.871442],
           [2.332135, 48.871438], [2.332098, 48.871431], [2.332092, 48.871437], [2.33204, 48.871427], [2.332039, 48.87142],
           [2.332006, 48.871414], [2.331999, 48.871419], [2.331946, 48.871409], [2.331944, 48.871403], [2.33191, 48.871396],
           [2.331905, 48.871402], [2.331852, 48.871392], [2.33185, 48.871385], [2.331821, 48.871379], [2.331813, 48.871386],
           [2.331761, 48.871375], [2.331757, 48.871354], [2.33172, 48.871347], [2.331714, 48.871352], [2.331661, 48.871341],
           [2.331663, 48.871337], [2.331621, 48.871328], [2.331616, 48.871337], [2.331611, 48.871336], [2.331608, 48.871342],
           [2.331602, 48.871341], [2.331574, 48.871408], [2.331512, 48.871394], [2.331343, 48.871786], [2.331297, 48.871777],
           [2.331302, 48.871764], [2.331282, 48.871761], [2.331283, 48.871757], [2.331202, 48.871741], [2.3312, 48.871746],
           [2.331182, 48.871742], [2.331172, 48.871766], [2.331185, 48.871768], [2.331164, 48.871814], [2.331135, 48.871814],
           [2.331099, 48.871831], [2.331074, 48.871852], [2.331064, 48.871871], [2.331062, 48.871899], [2.331073, 48.871919],
           [2.331096, 48.871941], [2.33111, 48.871945], [2.331087, 48.871991], [2.331076, 48.871989], [2.331067, 48.872011],
           [2.331084, 48.872015], [2.331082, 48.872019], [2.331163, 48.872035], [2.331165, 48.872032], [2.331182, 48.872035],
           [2.331186, 48.872022], [2.331238, 48.872032], [2.331059, 48.872434], [2.331138, 48.872449], [2.331132, 48.872461],
           [2.33114, 48.872462], [2.331113, 48.872519], [2.331167, 48.872632], [2.331314, 48.87266], [2.331318, 48.872652],
           [2.331313, 48.872651], [2.331346, 48.872576], [2.331595, 48.872623], [2.331561, 48.872699], [2.331554, 48.872705],
           [2.331706, 48.872731], [2.331835, 48.872657], [2.33186, 48.872595], [2.331868, 48.872596], [2.331873, 48.872584],
           [2.331949, 48.872598], [2.332118, 48.872195], [2.332162, 48.872205], [2.332155, 48.872219], [2.332183, 48.872224],
           [2.33219, 48.872218], [2.332246, 48.872228], [2.332246, 48.872236], [2.33227, 48.87224], [2.332281, 48.872216],
           [2.33226, 48.872205], [2.332274, 48.872173], [2.332285, 48.872175], [2.332299, 48.872171], [2.332301, 48.872158],
           [2.332341, 48.872146], [2.332353, 48.872153], [2.332366, 48.872147], [2.332381, 48.872132], [2.332367, 48.872127],
           [2.332379, 48.872097], [2.332397, 48.872097], [2.332391, 48.872068], [2.332372, 48.872071], [2.332352, 48.872047],
           [2.332362, 48.872037], [2.332349, 48.87203], [2.332351, 48.872026], [2.332338, 48.872023], [2.332352, 48.871991],
           [2.332366, 48.871994], [2.332368, 48.87199], [2.332382, 48.871993], [2.332394, 48.871965], [2.33236, 48.871958],
           [2.332354, 48.871959], [2.332353, 48.871965], [2.332298, 48.871955], [2.332299, 48.87195], [2.332272, 48.871943],
           [2.332264, 48.871958], [2.332225, 48.87195], [2.332393, 48.871559], [2.332367, 48.871554], [2.332365, 48.871557],
           [2.33232, 48.871549], [2.33235, 48.87148]]


def draw(h):
    s = h.site(74.1)
    part = h.part
    ax = -5.4
    # The whole building to the height of its side and rear wings.
    p = [[[OUTLINE], 0, 26.0, 0, '', None, 0]]
    # The central body, from the front to the back of the stage house.
    p.append(part(s.box(-34.8, 24.0, -43.0, 62.0), 0, 32.0))
    # The main front with its loggia, to the gilded cornice, and the corner pavilions a little forward.
    p.append(part(s.box(-33.8, 22.7, 62.0, 70.4), 0, 32.1))
    p.append(part(s.box(-33.8, -27.0, 62.0, 71.8), 0, 32.1))
    p.append(part(s.box(16.3, 22.7, 62.0, 71.4), 0, 32.1))
    # The gilded groups (Harmonie, Poesie) on their pedestals over the corner pavilions.
    for a in (-30.4, 19.5):
        p.append(part(s.box(a - 1.8, a + 1.8, 66.0, 69.6), 32.1, 34.0))
        p.append(part(s.box(a - 1.2, a + 1.2, 66.6, 69.0), 34.0, 41.0, 4.0, 'pyramidal'))
    # The low hipped roof over the grand staircase and the foyer.
    p.append(part(s.box(-33.0, 22.0, 27.0, 61.0), 32.0, 37.0, 5.0, 'hipped'))
    # The auditorium: the drum, the flattened copper dome, its crown and the group on top.
    p.append(part(s.circle(ax, 8.3, 18.0), 32.0, 44.0))
    p.append(part(s.circle(ax, 8.3, 17.5), 44.0, 51.0, 7.0, 'dome'))
    p.append(part(s.circle(ax, 8.3, 5.8), 50.0, 54.5))
    p.append(part(s.circle(ax, 8.3, 2.0), 54.5, 58.0, 2.0, 'cone'))
    # The stage house, its gable facing the front, the ridge running front to back; Apollo on the apex.
    p.append([[s.box(-34.6, 23.8, -43.0, -4.7)], 0, 56.0, 9.0, 'gabled', None, 1])
    p.append(part(s.box(ax - 1.0, ax + 1.0, -6.5, -4.5), 56.0, 62.0, 3.0, 'pyramidal'))
    # Pegasus groups on the back corners of the stage roof.
    for a in (-33.0, 22.2):
        p.append(part(s.box(a - 1.2, a + 1.2, -42.5, -40.0), 47.0, 51.5, 2.0, 'pyramidal'))
    # The two round side pavilions under their domes.
    for a in (-47.4, 37.3):
        p.append(part(s.circle(a, 3.3, 8.4), 0, 29.0))
        p.append(part(s.circle(a, 3.3, 7.8), 29.0, 36.5, 7.5, 'dome'))
    # Its mark: Apollo and the gable over the dome, the gilded groups, the cornice and the colonnade over the arches.
    mark = ['.....#.....',
            '....###....',
            '#.#######.#',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # From the Place de l'Opera, looking north-north-west at the front.
    return {'o': [OUTLINE], 'p': p, 'v': 344, 'g': mark}
