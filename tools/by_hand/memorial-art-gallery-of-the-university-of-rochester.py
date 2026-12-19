"""Memorial Art Gallery of the University of Rochester, 500 University Avenue (John A. Gade with Claude Bragdon, 1913;
the Fountain Court addition, 1926; the rear wing that moved the entrance, 1968; the Vanden Brul Pavilion, 1987, which
joined the gallery to Cutler Union, the Gothic student union of 1933 with its clock tower, now part of the complex).

From the Wikimedia Commons photographs in the gallery's Wikipedia article (the 1913 front from University Avenue,
"main gallery west side" and "east side", "1968 entrance", "main entrance" and the two Cutler Union views), Esri World
Imagery over the site, and OpenStreetMap's outlines of the gallery (way 108277008) and Cutler Union (way 239239290),
which the imagery matches within a metre or two. The University's campus-history page gives the dates and that the
original front faces University Avenue. No height is published: all heights are estimates from the photographs (the
1913 cornice at about 11 m, the low 1968 wing about half of it, Cutler Union three storeys and an attic under a slate
roof, its tower about 2.4 times the ridge). The plan of the stone block (the 1913 front range and the 1926 range behind
it, 38.6 m by 44 m), its skylit gallery roofs, the raised box on the 1968 wing and the glass roof of the 1987 atrium
are measured on the imagery; the tower's place, behind the south gable of Cutler Union's west wing, is from the two
photographs and its shadow.

`along` runs east-south-east, parallel to University Avenue (bearing 112.8); `out` runs from the gallery towards the
avenue (south-south-west). The 1913 front is at out = 24.7, the stone block from along -82.2 to -43.6.
"""


def draw(h):
    s = h.site(112.8, 43.1577, -77.58829)
    part = h.part
    box = s.box
    p = []
    # The stone block. The 1913 front range (a little wider at the west) and the 1926 range behind it, under one cornice.
    p.append(part(box(-82.2, -43.6, 3.2, 24.7), 0, 11.0))
    p.append(part(box(-80.3, -43.6, -19.6, 3.2), 0, 11.0))
    # The raised attic over the front's middle section, round the arched loggia; the terrace and steps before it.
    p.append(part(box(-71.0, -55.0, 3.2, 24.7), 11.0, 12.3))
    p.append(part(box(-77.0, -49.0, 24.7, 29.5), 0, 1.5))
    # The gallery skylights: three long monitors on the 1926 range, the middle one (Fountain Court) standing highest,
    # and the skylit roofs round the 1913 range.
    p.append(part(box(-76.0, -66.0, -14.5, 4.0), 11.0, 13.6, 2.6, 'hipped'))
    p.append(part(box(-63.0, -52.0, -15.5, 5.0), 11.0, 18.0, 2.8, 'hipped'))
    p.append(part(box(-49.5, -43.6, -15.5, 4.0), 11.0, 13.4, 2.4, 'hipped'))
    p.append(part(box(-67.5, -51.5, 7.0, 16.0), 12.3, 14.4, 2.1, 'hipped'))
    p.append(part(box(-81.5, -76.5, 3.5, 23.5), 11.0, 12.8, 1.8, 'hipped'))
    p.append(part(box(-48.5, -43.6, 7.0, 24.0), 11.0, 12.8, 1.8, 'hipped'))
    # The 1968 wing: one low storey filling the ground east of the block, with its entrance canopy to the north drive
    # and a raised box on the roof.
    wing = [(-43.6, 12.2), (-21.6, 12.2), (-21.6, 23.6), (21.6, 23.6), (21.6, -19.5), (-43.6, -21.0)]
    p.append(part(s.ring(wing), 0, 6.0))
    p.append(part(box(-21.9, -12.3, -25.8, -19.4), 0, 4.0))
    p.append(part(box(-15.0, 15.0, -6.0, 11.0), 6.0, 10.0))
    # The 1987 Vanden Brul Pavilion: the atrium under its hipped glass roof, the link to Cutler Union and the porte-cochere
    # towards University Avenue.
    pav = [(21.6, 23.6), (32.6, 23.6), (41.8, 22.0), (58.2, 22.0), (58.2, 14.3), (49.0, 14.3), (49.0, 1.4), (58.8, 1.4),
           (58.8, -11.4), (21.6, -11.4)]
    p.append(part(s.ring(pav), 0, 7.5))
    p.append(part(box(26.5, 47.0, 1.5, 14.5), 7.5, 12.5, 5.0, 'hipped'))
    p.append(part(box(32.6, 41.8, 23.6, 34.4), 0, 4.5))
    # Cutler Union: the west wing (ridge running north to south, its gable to the avenue), the east wing (ridge running
    # east to west), and the clock tower between them.
    p.append(part(box(58.2, 77.6, -11.4, 34.0), 0, 17.5, 6.5, 'gabled'))
    p.append(part(box(77.6, 102.0, -2.6, 19.0), 0, 17.0, 6.0, 'gabled'))
    p.append(part(box(74.2, 77.6, -2.6, 19.0), 0, 11.0))
    ta, to = 73.5, 14.0
    p.append(part(box(ta - 4.3, ta + 4.3, to - 4.3, to + 4.3), 0, 33.0))
    p.append(part(box(ta - 3.5, ta + 3.5, to - 3.5, to + 3.5), 33.0, 39.0))
    p.append(part(s.circle(ta, to, 2.6, 8), 39.0, 45.0, 6.0, 'cone'))
    # The ground both buildings cover, as OpenStreetMap outlines them.
    mag = [(-80.2, -19.6), (-80.4, 3.2), (-82.2, 3.3), (-82.2, 24.7), (-43.6, 24.7), (-43.6, 12.2), (-21.6, 12.2),
           (-21.6, 23.6), (32.6, 23.6), (32.6, 34.4), (41.8, 34.4), (41.8, 22.0), (58.2, 22.0), (58.2, 14.3), (49.0, 14.3),
           (49.0, 1.4), (58.8, 1.4), (58.8, -11.4), (21.6, -11.4), (21.6, -19.5), (-12.2, -19.4), (-12.4, -25.8),
           (-21.9, -25.7), (-21.8, -20.8), (-80.2, -19.6)]
    cutler = [(58.8, -11.4), (74.2, -11.6), (74.2, -0.7), (91.2, -0.8), (91.2, -2.5), (102.0, -2.6), (102.1, 19.0),
              (77.5, 19.2), (77.6, 32.3), (70.1, 32.4), (70.1, 34.0), (58.4, 34.1), (58.2, 22.0), (58.2, 14.3),
              (49.0, 14.3), (49.0, 1.4), (58.8, 1.4)]
    o = [s.ring(mag[:-1]), s.ring(cutler)]
    # Its mark: the 1913 front, the raised attic over the arched loggia and its columns, on the terrace steps.
    mark = ['...#####...',
            '###########',
            '##..###..##',
            '##.#...#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '.#########.']
    # Seen from University Avenue, as in the photographs of the front: the camera looks north-north-east.
    return {'o': o, 'p': p, 'v': 23, 'g': mark}
