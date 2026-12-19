"""Opera della Metropolitana di Siena: the Cathedral of Santa Maria Assunta, with the Duomo Nuovo, Piazza del Duomo,
Siena (nave and dome mid 13th century; facade lower half Giovanni Pisano, 1284 to 1297, upper half after 1376;
campanile 1313; the choir extended over the Baptistery in 1316 to 1317; the Duomo Nuovo begun 1339 and left unfinished
after the plague of 1348).

The Opera is the cathedral's fabbriceria. The pin stands on the crossing, and the record names the cathedral complex
and the Museo dell'Opera (Piazza Duomo 8). The museum fills the walled-up right aisle of the unfinished Duomo Nuovo,
whose nave was to use the present church as its transept. So the model is the cathedral, plus what was built of the
Duomo Nuovo: the museum, the Facciatone (the end wall, with the viewing terrace on top) and the two open arches on
the side of Piazza del Duomo. The nave between them was never built and is now Piazza Jacopo della Quercia; it is
left open.

Sources: OpenStreetMap way 418912842 (the cathedral, with Wikidata Q282554) and its many building parts. The outline
matches the Esri World Imagery aerial and the plan "Duomo di Siena. Ground plan of the present church" (Commons). It is
kept here, simplified to 0.7 m. For the Duomo Nuovo the sources are OpenStreetMap's museum parts (420227997), the
Facciatone terrace (way 1328188276) and the piers of the walled arcade. The mapped heights are not used: they put the
dome cross at 56.8 m and the nave ridge at 35.6 m, and the facade starts 8 m above the steps. Photographs seen
(Commons): "Duomo di Siena (02296p)" (the facade straight on), "Duomo di Siena-9635" and "-9636" (facade, south side
and campanile from the piazza), "Duomo Siena Italia" and "Siena-152-vom Turm-Dom-1979-gje" (from the Torre del
Mangia: choir, dome, campanile, and the museum roof), "Facciatone and Museo - Duomo - Siena 2016" and "Unfinished
nave of Siena Cathedral".

Published (it.wikipedia): length 89.4 m, width 24.37 m across the naves and 54.48 m at the crossing, and the dome
48 m high including the cross. The campanile is quoted at 77 m. Estimated, all heights above the cathedral floor and
the piazza:
- facade: scaled from the straight-on photograph against its 27.6 m width. Portal zone 17 m, corner towers 25 m
  (pinnacles 29 m), the central gable 36.5 m.
- nave and choir: eaves about 23 m and ridge 27 m, aisles 17 m. These come from the photographs from the piazza (the
  aisle cornice is 0.47 of the facade's height) and from the Mangia.
- dome: the drum's gallery reaches 25.5 m and the dome 37 m. The lantern rises to 46.5 m and the cross to 48 m,
  scaled in the Mangia photograph from the published 48 m and the 22 m dome.
- campanile: in the same photograph the campanile stands at almost the same distance as the dome, and its 13 m
  diagonal width gives the scale. Shaft 57.5 m, corner pinnacles 65.5 m, spire 68.5 m. The quoted 77 m is
  presumably measured from lower ground, with the cross.
- Duomo Nuovo: the museum's eaves are 18 m and its ridge 22 m. The Facciatone is 30.5 m, and its lower part at the
  end of the left aisle is 21 m. These follow the photographs' ratios (museum eaves 0.58 of the Facciatone, its
  lower part 0.7) and the museum roof seen level with the choir aisles from the Mangia. The two open arches stand at
  the cathedral's south-east corner, facing the piazza. The aerial cannot resolve them, so their spacing and their
  17 m are read from "Duomo di Siena-9636".
The Baptistery lies under the choir, one storey below the piazza on Piazza San Giovanni. The model starts at the
piazza, so it is not drawn.

Frame: h.site(36.5, 43.317505, 11.328600). `along` runs north-east along the nave from the facade (0) to the choir
end (90.5). `out` runs south-east, square to it; the nave's axis is at out = 6, and the Duomo Nuovo runs out from the
south transept (out 33.5) to the Facciatone (out 88 to 93). In metres.
"""

LAT, LON, BEARING = 43.317505, 11.328600, 36.5

# The cathedral's ground outline (OpenStreetMap way 418912842, simplified), as (along, out).
OUTLINE = [(-0.9, 7.5), (-3.1, 9.8), (-0.7, 11.5), (-0.7, 15.2), (-2.9, 17.1), (-1.1, 17.4), (-1.4, 19.9),
           (30.9, 20.1), (31.0, 27.5), (41.0, 27.3), (41.0, 33.7), (65.6, 33.1), (65.6, 35.3), (68.1, 35.3),
           (68.8, 33.3), (67.9, 26.6), (74.8, 26.6), (74.3, 20.4), (90.5, 20.5), (89.3, -8.6), (84.2, -5.2),
           (77.7, -5.2), (72.0, -10.3), (66.0, -10.4), (65.9, -17.5), (62.1, -20.7), (43.3, -20.3), (40.3, -21.7),
           (37.7, -21.7), (37.9, -7.8), (30.3, -7.7), (30.3, -9.6), (29.3, -8.5), (25.5, -7.9), (-2.3, -7.9),
           (-1.9, -5.4), (-3.6, -5.0), (-1.2, -3.3), (-1.1, 0.4), (-3.4, 2.2), (-0.6, 4.4)]
# The museum in the Duomo Nuovo's right aisle (OpenStreetMap 420227997): the aisle, and its wider first bays.
MUSEUM = [(48.8, 33.2), (61.7, 33.2), (65.2, 90.8), (51.9, 91.8)]
MUSEUM_BAYS = [(61.7, 33.2), (68.0, 33.1), (69.2, 58.9), (63.3, 59.2)]

DOME = (48.05, 6.05)    # centre of the dome and lantern (along, out)


def draw(h):
    s = h.site(BEARING, LAT, LON)
    part = h.part
    p = []

    def across(ring, base, top, roof, shape='gabled'):
        """A gable whose ridge runs across the part's long side: a front gable on a thin wall."""
        return [[ring], base, top, roof, shape, None, 1]

    def skillion(ring, base, top, roof, facing):
        return [[ring], base, top, roof, 'skillion', facing, 1]

    # The raised parvis and the steps along the south side (OpenStreetMap, 1.7 m).
    p.append(part(s.box(-10.6, -0.6, -10.7, 28.6), 0, 1.5))
    p.append(part(s.box(-0.6, 30.4, 20.0, 29.5), 0, 1.5))

    # Facade, 27.6 m wide from out -7.9 to 19.7.
    p.append(part(s.box(-2.6, 1.0, -7.9, 19.7), 0, 17))                       # portal zone, three portals
    for o0, o1 in ((-7.9, -4.0), (15.8, 19.7)):                                 # corner towers and their pinnacles
        p.append(part(s.box(-2.6, 1.0, o0, o1), 0, 25))
        p.append(part(s.box(-2.1, 0.5, o0 + 0.5, o1 - 0.5), 25, 29, 4, 'pyramidal'))
    for o0, o1 in ((-4.0, -0.2), (11.8, 15.8)):                                 # side bays with small gables
        p.append(part(s.box(-1.4, 1.2, o0, o1), 0, 21))
        p.append(across(s.box(-1.4, 1.2, o0, o1), 21, 24.5, 3.5))
    p.append(part(s.box(-1.6, 1.4, -0.2, 11.8), 0, 27.2))                     # central block with the rose window
    p.append(across(s.box(-1.6, 1.4, -0.2, 11.8), 27.2, 36.5, 9.3))           # central gable
    for o0, o1 in ((-0.2, 1.4), (10.2, 11.8)):                                  # pinnacles flanking the gable
        p.append(part(s.box(-1.4, 1.2, o0, o1), 27.2, 35, 3, 'pyramidal'))

    # Nave: clerestory over the central nave, aisles either side.
    p.append(part(s.box(1.0, 38.5, -7.9, 20.0), 0, 17))
    p.append(part(s.box(1.0, 38.0, -1.0, 12.7), 0, 27, 4, 'gabled'))
    # Transept arms, at the aisles' height, and the corner at the campanile's foot.
    p.append(part(s.box(38.5, 66.0, -21.0, 33.5), 0, 17, 1.5, 'hipped'))
    p.append(part(s.box(31.0, 38.5, 20.0, 27.5), 0, 17))
    # Choir over the Baptistery: aisles, clerestory, and four pairs of flying buttresses.
    p.append(part(s.box(66.0, 90.4, -8.6, 20.5), 0, 16))
    p.append(part(s.box(58.0, 90.4, -1.0, 12.7), 0, 27, 4, 'gabled'))
    for a in (65.8, 72.9, 80.5, 88.1):
        p.append(skillion(s.box(a - 0.8, a + 0.8, -6.6, -1.0), 16, 22.5, 6.5, 306.5))
        p.append(skillion(s.box(a - 0.8, a + 0.8, 12.7, 18.3), 16, 22.5, 6.5, 126.5))

    # Dome over the hexagonal crossing: twelve-sided drum with its gallery, dome, lantern, cap and cross.
    a, o = DOME
    p.append(part(s.circle(a, o, 11.2, 12), 0, 25.5))
    p.append(part(s.circle(a, o, 11.6, 12), 25.5, 26.3))
    p.append(part(s.circle(a, o, 10.9, 24), 26.3, 37, 10.7, 'dome'))
    p.append(part(s.circle(a, o, 2.3, 8), 37, 43.5))
    p.append(part(s.circle(a, o, 2.6, 8), 43.5, 46.5, 3, 'cone'))
    p.append(part(s.box(a - 0.15, a + 0.15, o - 0.15, o + 0.15), 46.5, 48))

    # Campanile on the south side, 9.2 by 9.0 m, with its spire and four corner pinnacles.
    p.append(part(s.box(32.6, 41.8, 16.9, 25.9), 0, 57.5))
    p.append(part(s.box(33.6, 40.8, 18.0, 24.8), 57.5, 68.5, 11, 'pyramidal'))
    for a0, o0 in ((32.7, 17.1), (32.7, 24.4), (40.5, 17.1), (40.5, 24.4)):
        p.append(part(s.box(a0, a0 + 1.1, o0, o0 + 1.1), 57.5, 65.5, 4, 'pyramidal'))

    # Duomo Nuovo: the museum in its right aisle, the Facciatone, and the two open arches on the piazza side.
    museum = s.ring(MUSEUM)
    bays = s.ring(MUSEUM_BAYS)
    p.append(part(museum, 0, 22, 4, 'gabled'))
    p.append(part(bays, 0, 18))
    facciatone = s.box(38.0, 51.9, 87.8, 92.6)
    aisle_end = s.box(30.0, 38.0, 88.0, 92.4)
    p.append(part(facciatone, 0, 30.5))
    p.append(part(aisle_end, 0, 21))
    for o0 in (27.5, 40.5, 53.8):      # two equal arches from the cathedral's corner, as in the photographs
        p.append(part(s.box(30.3, 32.3, o0, o0 + 2.0), 0, 13))
    p.append(part(s.box(30.3, 32.3, 27.5, 55.8), 13, 17))

    outline = [s.ring(OUTLINE), museum, bays, facciatone, aisle_end]
    mark = [
        '.........#.',
        '........###',
        '...#....###',
        '..###...###',
        '#.###.#.###',
        '###.###.###',
        '#######.###',
        '#######.###',
        '#######.###',
        '#.#.#.#.###',
        '#.#.#.#####',
    ]
    return {'o': outline, 'p': p, 'v': 20, 'g': mark}
