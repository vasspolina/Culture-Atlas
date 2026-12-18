"""Pinacoteca di Brera, Milan: the Palazzo di Brera (Francesco Maria Richini from 1615, plan approved 1651; finished
by Giuseppe Piermarini 1778 to 1795, who gave it the Via Brera front; Specola, the astronomical observatory, from 1764).

The gallery fills the first floor of the palace, which it shares with the Accademia, the Biblioteca Braidense and the
Osservatorio. assets/buildings/pinacoteca-di-brera.json had matched the block north of Via Fiori Oscuri, across the
street; the palace is OpenStreetMap's multipolygon "Palazzo di Brera" (relation 178303), outer way and four courts,
kept here as they are mapped (tools/by_hand/mapped/ has no file; the rings are written out below). The pin, the
museum's node, lies on the palace, north-east of the Cortile d'onore.

Sources: the outline and courts from OpenStreetMap; Esri aerial imagery (the courts, the tiled hipped roofs, the
skylit gallery roofs, Schiaparelli's dome on the east range and the Specola's at the south-east corner; a third, small
round roof in the north court is left out, its height unknown); photographs on Wikimedia Commons (the Via Brera front
with its columned portal, the Piazzetta di Brera front, the Specola from the botanical garden with its round brick turrets). No heights are
published: the cornice at 22 m and the roofs 4 m high are estimated from the photographs (three storeys over a tall
ground floor); the Specola block at 31 m, its turrets at 34 m and its dome at 35 m, and Schiaparelli's dome (1873) at
31 m, are estimates too.

`along` runs north up Via Brera along the main front, from the palace's south-west corner on the Piazzetta di
Brera; `out` runs east, into the palace, to the botanical garden side. The Cortile d'onore lies between along 19 and
59, out 17 and 45.
"""

# OpenStreetMap relation 178303: the outer way 162797941 and its four courts, [lon, lat].
PALACE = [[9.1892717, 45.4723024], [9.1893701, 45.4719514], [9.1893817, 45.4719111], [9.1894194, 45.47178],
          [9.1894256, 45.4717581], [9.1894327, 45.4717378], [9.189463, 45.471634], [9.189556, 45.4713182],
          [9.1889847, 45.4712229], [9.1889711, 45.4712208], [9.1889493, 45.4712175], [9.1889421, 45.4712164],
          [9.1889073, 45.4713889], [9.188438, 45.4713345], [9.1884191, 45.471403], [9.188336, 45.4714052],
          [9.1883315, 45.471427], [9.188292, 45.4716088], [9.1882845, 45.4716432], [9.1878115, 45.4715965],
          [9.187739, 45.4719159], [9.1877323, 45.4719478], [9.1877264, 45.471973], [9.1876562, 45.4722879],
          [9.1885156, 45.4724327], [9.1885488, 45.4724385], [9.1885784, 45.4724437], [9.1891442, 45.472539],
          [9.1891725, 45.4725312], [9.1892101, 45.472471], [9.1891675, 45.4724625], [9.1889604, 45.4724247],
          [9.1889923, 45.4723062], [9.1891191, 45.4723254], [9.189131, 45.4722846], [9.1891595, 45.4722885],
          [9.1892717, 45.4723024]]
CORTILE_D_ONORE = [[9.187986, 45.4717872], [9.1879432, 45.4719719], [9.1879042, 45.4721385], [9.1882624, 45.4721817],
                   [9.188302, 45.4720124], [9.1883474, 45.4718301], [9.187986, 45.4717872]]
CORTILE_DELLA_MAGNOLIA = [[9.1890176, 45.4713488], [9.1891854, 45.4713728], [9.189198, 45.4713746], [9.1892105, 45.4713764],
                          [9.1893692, 45.4713991], [9.1893006, 45.4716383], [9.1891411, 45.4716179], [9.189157, 45.4715543],
                          [9.1891699, 45.4715558], [9.1891783, 45.4715221], [9.1891867, 45.4714883], [9.1890906, 45.4714762],
                          [9.1890863, 45.4714899], [9.1889885, 45.4714765], [9.1890132, 45.4713683], [9.1890148, 45.4713612],
                          [9.1890158, 45.4713569], [9.1890176, 45.4713488]]
NORTH_COURT = [[9.1885269, 45.4721896], [9.1884928, 45.4723437], [9.1885408, 45.472352], [9.188602, 45.4723626],
               [9.1887969, 45.4723963], [9.1888407, 45.4722286], [9.1885269, 45.4721896]]
MIDDLE_COURT = [[9.1889745, 45.4718248], [9.1889667, 45.4718657], [9.1890504, 45.4718778], [9.1890202, 45.4720102],
                [9.1887047, 45.4719753], [9.1887123, 45.4719386], [9.1886736, 45.4719335], [9.188656, 45.4720004],
                [9.1887085, 45.4720071], [9.1887222, 45.4720089], [9.1887359, 45.4720106], [9.1890439, 45.4720501],
                [9.1891013, 45.4718422], [9.1889745, 45.4718248]]


def draw(h):
    s = h.site(351, 45.4715965, 9.1878115)
    part = h.part
    rings = [PALACE, CORTILE_D_ONORE, NORTH_COURT, MIDDLE_COURT, CORTILE_DELLA_MAGNOLIA]
    p = [[rings, 0, 22.0, 0, '', None, 0]]

    def roof(a0, a1, o0, o1, top=26.0):
        p.append(part(s.box(a0, a1, o0, o1), 22.0, top, top - 22.0, 'hipped'))
    # The ranges round the Cortile d'onore: the Via Brera front, the south and north ranges, the east range with the
    # great staircase up to the gallery.
    roof(1, 78, 1, 17)
    roof(1, 19, 17, 45)
    roof(59, 78, 17, 45)
    roof(1, 78, 45, 57)
    # North range on Via Fiori Oscuri, the double range between the two north courts, the range south of them.
    roof(77, 84, 45, 119)
    roof(36, 56, 57, 120)
    roof(1, 35, 57, 72)
    # The skylit gallery rooms south of the east range, and the range along the botanical garden.
    roof(-35, 1, 45, 80, 25.0)
    roof(-53, -42, 81, 98)
    roof(-41, -14, 81, 89)
    # East range, along the gardens of the observatory, and the range between the magnolia court and the middle one.
    roof(-14, 60, 104, 124)
    roof(-52, -14, 117, 125)
    roof(-13, 10, 81, 104)
    # The Specola at the south-east corner: a taller block with round brick turrets and the observatory dome.
    p.append(part(s.box(-53, -42, 98, 127), 22.0, 31.0))
    for o in (98.5, 109, 117, 126.5):
        p.append(part(s.circle(-52.5, o, 2.0, 16), 0, 34.0))
    p.append(part(s.circle(-48, 113, 4.0, 24), 31.0, 35.0, 3.5, 'dome'))
    # Schiaparelli's dome on the east range.
    p.append(part(s.circle(-2, 117, 3.5, 24), 22.0, 31.0, 3.5, 'dome'))
    # Canova's Napoleon in the middle of the Cortile d'onore, on its pedestal.
    p.append(part(s.box(37.5, 40.5, 29.5, 32.5), 0, 4.0))
    p.append(part(s.box(38.4, 39.6, 30.4, 31.6), 4.0, 7.5))
    # Its mark: the Via Brera front, three storeys, with the columned portal and its balcony.
    mark = ['...........',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '###.....###',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Via Brera, looking east at the front.
    return {'o': rings, 'p': p, 'v': 81, 'g': mark}
