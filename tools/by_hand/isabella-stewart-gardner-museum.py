"""Isabella Stewart Gardner Museum, Boston (Fenway Court, Willard T. Sears for Isabella Stewart Gardner, 1898 to 1903;
new wing Renzo Piano Building Workshop, 2012).

There was no mapped file. OpenStreetMap (way 29650851, from the MassGIS footprints) draws the whole museum as one ring of
four levels: the palazzo at the north, the glass link, Piano's square wing and the long greenhouse building beside it.
Checked against Esri aerial imagery, that ring is right, and it is kept as the outline (the pin stands on the new wing).
Sources: the Boston Landmarks Commission study report (palace of four storeys, rectangular, hipped red tile roof, a gabled
glass skylight along it, a two-storey wing against the east side; the new building about fifty feet south, four storeys,
"slightly shorter"), Architectural Record (Calderwood Hall a 42 ft cube, the Special Exhibition Gallery 36 ft with a glazed
north wall, a glass-and-steel entrance shed and greenhouse on the Evans Way side), Wikimedia Commons photographs of the
palace from Palace Road and the Fenway corner, of its east side over the Monks Garden wall, and of the wing from Evans Way.
Published: palace 70 ft (21.3 m) high and new wing 59 ft (18 m) as reported, the link about 50 ft long; the plan is
MassGIS's. Estimated: the palace eaves at 16.5 m and tile ridge at 19.5 m, the skylight's place (from the aerial), the east
wing at 9.5 m, the split of the new wing into its copper volumes and lower glass parts, the greenhouse heights.
`along` runs north-north-east (26.3 degrees) along the palace's long side on Palace Road, toward its six-bay front on
the Fenway at along = 70.7; `out` runs east-south-east, toward Evans Way and the park. The new wing lies at along -24 to 7.
"""

OUTLINE = [[-71.0992316, 42.3384997], [-71.0989695, 42.3388929], [-71.0986975, 42.3387938], [-71.0987066, 42.3387801],
           [-71.0986332, 42.3387534], [-71.0988863, 42.3383738], [-71.098934, 42.3383911], [-71.0989629, 42.3384017],
           [-71.0990417, 42.3382834], [-71.0989081, 42.3382347], [-71.0989932, 42.338107], [-71.0989273, 42.338083],
           [-71.0988757, 42.3381604], [-71.0987758, 42.338124], [-71.0988466, 42.3380177], [-71.0991363, 42.3375832],
           [-71.0991486, 42.3375877], [-71.0991405, 42.3375998], [-71.0992649, 42.3376451], [-71.099071, 42.3379359],
           [-71.0990353, 42.3379229], [-71.0989626, 42.338032], [-71.0990262, 42.3380551], [-71.0990768, 42.3379792],
           [-71.0994564, 42.3381174], [-71.0993646, 42.3382552], [-71.0992862, 42.3383728], [-71.0991118, 42.3383093],
           [-71.0990331, 42.3384274], [-71.0992316, 42.3384997]]


def draw(h):
    s = h.site(26.3)
    part = h.part
    p = []
    # The palace: four storeys of buff brick to the eaves, the low hipped tile roof, and on it the gabled glass skylight
    # over the courtyard, standing above the tiles (hipped ends, as the east-side photograph shows).
    p.append(part(s.box(22.0, 70.7, -18.3, 6.6), 0, 19.5, 3.0, 'hipped'))
    p.append(part(s.box(36.5, 64.5, -11.0, -0.7), 17.5, 21.3, 3.3, 'hipped'))
    # The two-storey wing against its east side, its front in line with the palace's.
    p.append(part(s.box(22.0, 69.1, 6.6, 13.3), 0, 9.5))
    # The one-storey glass link south to the new wing.
    p.append(part(s.box(7.3, 22.0, -0.1, 6.3), 0, 4.5))
    # Piano's wing: a glass ground floor under copper volumes. Calderwood Hall (north-west) and the Special Exhibition
    # Gallery (north-east, its glazed north wall toward the palace) rise to the full 18 m either side of the central stair.
    p.append(part(s.box(-24.4, 7.3, -16.1, 18.6), 0, 5.5))
    p.append(part(s.box(-9.0, 7.3, -16.1, -1.5), 5.5, 18.0))
    p.append(part(s.box(-12.0, 7.3, 5.0, 18.6), 5.5, 18.0))
    p.append(part(s.box(-24.4, 7.3, -1.5, 5.0), 5.5, 16.5))
    # The lower south volumes: offices and labs to the west, the glass stair and walkways on the Evans Way side.
    p.append(part(s.box(-24.4, -9.0, -16.1, -1.5), 5.5, 14.5))
    p.append(part(s.box(-24.4, -12.0, 5.0, 18.6), 5.5, 14.5))
    # The entrance shed on Evans Way, in front of the wing.
    p.append(part(s.ring([(-8.6, 18.6), (1.1, 18.6), (1.1, 33.8), (-12.1, 33.8), (-12.1, 24.7), (-8.6, 24.7)]), 0, 5.0))
    # The greenhouse building: a red brick back to the west, and the long glass roof sloping down toward the park.
    p.append(part(s.box(-64.6, -28.5, 21.3, 24.6), 0, 8.5))
    gh = part(s.box(-66.0, -12.1, 24.6, 33.9), 0, 8.0, 4.0, 'skillion')
    gh[5] = 116.3
    p.append(gh)
    # Its mark: the palace's front on the Fenway, the skylight and chimneys over the tile roof, the door in the middle.
    mark = ['....###....',
            '.#.#####.#.',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.##.##.#.',
            '.####.####.']
    # Seen from the Fenway corner to the north-east: the palace's front and east side, the new wing beyond.
    return {'o': [OUTLINE], 'p': p, 'v': 230, 'g': mark}
