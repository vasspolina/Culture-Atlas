"""State Tretyakov Gallery, Lavrushinsky Lane 10, Moscow (halls added round P. M. Tretyakov's house 1873 to 1892, A. S.
Kaminsky; the street front 1902 to 1904 from Viktor Vasnetsov's design, executed by V. N. Bashkirov; the Shchusev building
to the north, 1936; reconstruction 1986 to 1995).

There is no mapped file for this record. OpenStreetMap (API, Dec 2026) maps the gallery as two multipolygons: relation
1907261 (named Tretyakov Gallery, 4 levels: the old halls and the Vasnetsov front) and relation 1907269 to its north (4
levels, unnamed: the Shchusev building). Checked against Esri aerial imagery, both outlines are right, and they are
used here as the walls; neither carries a height. The Engineering building (1989, Lavrushinsky 12) to the south and the
church of St Nicholas in Tolmachi are separate buildings and are left out.

The aerial view shows the halls under long glazed gabled skylights running with the lane: four long rows over the old
halls, seven shorter ones over the north block, cross skylights behind the street front. Each is drawn as a glass
gable where the aerial shows it. The street front is drawn from the main Wikimedia Commons photograph
(Moscow_05-2012_TretyakovGallery.jpg, looking west from the forecourt): the red wall to its parapet, the entrance porch
with three gables, the central tower with the kokoshnik arch and St George, and the two small glass lanterns behind.

No height is published. All heights are estimates, scaled in the photograph from the porch, whose width the mapped
outline gives (14 m): parapet about 11.5 m, tower 13.5 m to the top of the arch, porch gables 6 and 7.2 m, skylight
ridges about 3 m above the walls. Skylight positions are read off the aerial view, to a metre or two.

`along` runs north-north-west (338 degrees) up Lavrushinsky Lane, with the street front; `out` runs east-north-east,
from the halls toward the lane. The street front stands at out = -7, the porch reaching out = -3; the pin is on the
forecourt just in front of the porch.
"""


def draw(h):
    s = h.site(338)
    part = h.part

    def glass(a0, a1, o0, o1, wall, ridge, across=0):
        # a glazed gabled skylight standing on the roof; across = 1 turns the ridge to the short side
        return [[s.box(a0, a1, o0, o1)], wall, ridge, ridge - wall, 'gabled', None, across]

    # The old halls and the Vasnetsov block (OSM relation 1907261), with the porch cut away.
    halls = s.ring([(-10.8, -65.4), (38.7, -65.3), (36.7, -21.2), (17.2, -22.1), (16.4, -6.2), (11.6, -6.4),
                    (-2.4, -7.0), (-7.6, -7.3), (-6.9, -21.7), (-10.0, -21.9), (-10.3, -30.2), (-12.4, -30.1)])
    # The low set-back bay south of the street front.
    bay = s.ring([(-6.9, -21.7), (-16.8, -22.2), (-16.4, -30.3), (-10.3, -30.2), (-10.0, -21.9)])
    # The Shchusev building to the north (OSM relation 1907269).
    north = s.ring([(38.7, -65.3), (36.7, -21.2), (35.8, -1.7), (80.5, -0.4), (80.6, -4.6), (80.8, -15.3), (81.4, -38.3),
                    (83.0, -38.3), (82.6, -54.7), (88.8, -54.5), (88.5, -67.7)])
    outline = [s.ring([(-10.8, -65.4), (88.5, -67.7), (88.8, -54.5), (82.6, -54.7), (83.0, -38.3), (81.4, -38.3),
                       (80.8, -15.3), (80.6, -4.6), (80.5, -0.4), (35.8, -1.7), (36.7, -21.2), (17.2, -22.1),
                       (16.4, -6.2), (11.6, -6.4), (11.4, -3.0), (8.8, -3.1), (-2.6, -3.7), (-2.4, -7.0),
                       (-7.6, -7.3), (-6.9, -21.7), (-16.8, -22.2), (-16.4, -30.3), (-12.4, -30.1)])]

    wall = 11.5
    p = [part(halls, 0, wall), part(bay, 0, 10.0), part(north, 0, wall)]

    # Skylights over the old halls: four long rows running with the lane, one beside the forecourt bay.
    for o0, o1 in ((-63.5, -57.0), (-54.5, -47.5), (-46.0, -40.5), (-40.0, -32.5)):
        p.append(glass(-8.5, 45.0, o0, o1, wall, 14.5))
    p.append(glass(14.0, 36.0, -29.5, -22.5, wall, 14.0))
    # Cross skylights behind the street front.
    p.append(glass(9.0, 14.0, -30.5, -12.0, wall, 14.0, 1))
    p.append(glass(-3.0, 5.0, -31.0, -14.0, wall, 14.0, 1))
    # The two glass lanterns either side of the tower, seen over the parapet from the forecourt.
    for a0 in (-2.2, 7.0):
        p.append(part(s.box(a0, a0 + 4.2, -15.0, -9.5), wall, 15.0, 3.5, 'hipped'))

    # Over the north block: four short rows to the west, three long ones to the east, a cross band to the south.
    for o0, o1 in ((-56.0, -50.5), (-49.5, -44.0), (-42.5, -37.0), (-35.5, -30.0)):
        p.append(glass(51.0, 70.5, o0, o1, wall, 14.0))
    for o0, o1, a1 in ((-27.0, -21.0, 75.0), (-18.0, -12.0, 80.0), (-9.0, -3.5, 80.0)):
        p.append(glass(48.5, a1, o0, o1, wall, 14.5))
    p.append(glass(38.0, 45.0, -29.0, -19.0, wall, 13.8, 1))
    p.append(glass(38.0, 45.0, -17.0, -5.0, wall, 13.8, 1))

    # The Vasnetsov front: the central tower with its kokoshnik arch, in the plane of the wall.
    p.append(part(s.box(2.4, 6.4, -9.5, -6.2), 0, 11.6))
    p.append([[s.box(2.4, 6.4, -9.5, -6.2)], 11.6, 13.6, 2.0, 'gabled', None, 1])
    # The porch: a high middle gable and two lower ones, all facing the forecourt.
    p.append([[s.box(0.7, 8.1, -7.0, -3.2)], 0, 7.2, 2.9, 'gabled', None, 1])
    p.append(part(s.box(-2.6, 0.7, -7.0, -3.4), 0, 6.0, 2.0, 'gabled'))
    p.append(part(s.box(8.1, 11.4, -7.0, -3.2), 0, 6.0, 2.0, 'gabled'))

    # Its mark: the street front, the arch over the tower between the two glass lanterns, the three-gabled porch.
    mark = ['.....#.....',
            '....###....',
            '.#..#.#..#.',
            '###.###.###',
            '###########',
            '#...#.#...#',
            '#..#####..#',
            '#.#.....#.#',
            '###.###.###',
            '###.#.#.###',
            '###########']
    # Seen from the forecourt on Lavrushinsky Lane, looking west-south-west at the Vasnetsov front.
    return {'o': outline, 'p': p, 'v': 248, 'g': mark}
