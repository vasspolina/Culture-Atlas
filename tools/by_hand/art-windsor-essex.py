"""Art Windsor-Essex (the Art Gallery of Windsor until 2022), 401 Riverside Drive West, Windsor, Ontario. Built for
the gallery in 2001 to the design of Moriyama & Teshima, on the riverfront facing Detroit; the gallery keeps the upper
floors and the City of Windsor's Chimczuk Museum has had the ground floor since 2016.

Two three-storey blocks of pale stone with a tall curved blade of glass between them, which holds the stairs and stands
above both roofs; the blade is a bow in plan, its curved side to the west, and shows as a glass prow at the north end
(to the river) and at the south end (over the entrance). Sources: OpenStreetMap way 672180365 (named Art Gallery of
Windsor, 401 Riverside Drive; used as the outline), Esri aerial imagery for the blade and the two blocks, and
photographs from the south-west with the entrance and from the river side with the banners CHIMCZUK MUSEUM and AGW
(artwindsoressex.ca home and history pages, doorsopenontario.on.ca).

Published: three storeys, 2001, the architects. From the outline and the aerial picture: the plan. Read from the
entrance photograph against the doors (about 2.3 m): the stone blocks about 15 m, the glass blade about 20 m; the
blade's shadow in the aerial picture is about a third longer than the blocks', which agrees. The walled roof terraces
at the two ends of the west block and the plant rooms on the east roof are left out.

`along` runs east and `out` south from the record's pin, which is on the building.
"""


def draw(h):
    s = h.site(90)
    part = h.part
    arc = [(-8.5, -37.0), (-12.0, -30.0), (-15.5, -20.0), (-17.5, -10.0), (-18.5, 0.0), (-19.5, 12.0), (-20.0, 22.0)]
    chord = [(-16.5, 19.0), (-13.0, 5.0), (-9.5, -10.0), (-5.5, -26.0), (-4.0, -31.0)]
    p = []
    # The west block, its east side under the blade.
    p.append(part(s.ring([(-26.3, -30.0), (-12.0, -28.0), (-17.0, -5.0), (-19.0, 12.5), (-23.2, 12.2), (-33.1, 10.0)]), 0, 15))
    # The east block, with the wing beside the entrance.
    p.append(part(s.ring([(-5.5, -29.3), (8.4, -28.2), (8.2, -23.5), (11.7, -22.2), (23.4, 10.3), (0.9, 17.2), (-1.0, 16.8),
                          (-1.5, 20.0), (-11.7, 18.2), (-15.0, 17.0), (-12.0, 5.0), (-8.5, -10.0), (-5.0, -26.0)]), 0, 15))
    # The glass blade.
    p.append(part(s.ring(arc + chord), 0, 20))
    o = s.ring([(-26.3, -30.0), (-33.1, 10.0), (-23.2, 12.2), (-20.0, 22.0), (-16.5, 19.0), (-11.7, 18.2), (-1.5, 20.0),
                (-1.0, 16.8), (0.9, 17.2), (23.4, 10.3), (11.7, -22.2), (8.2, -23.5), (8.4, -28.2), (-5.5, -29.3),
                (-8.5, -37.0), (-12.0, -30.0)])
    g = [
        '......#....',
        '.....##....',
        '....###....',
        '...#.##....',
        '####.######',
        '####.######',
        '####.##.#.#',
        '####.##.#.#',
        '####.######',
        '####.#.####',
        '####.#.####',
    ]
    return {'o': [o], 'p': p, 'v': 40, 'g': g}
