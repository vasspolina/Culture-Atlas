"""COPE Visitor Centre, Vientiane: the single-storey white hall in the grounds of the Centre for Medical Rehabilitation
on Khouvieng Road, with the black COPE letters on its south wall, under a metal roof in three lengths whose middle one
stands higher, each gable closed by a swept Lao bargeboard.

Sources: visitors' photographs of the south front and west gable with the sign on the wall (tracesofwar.com,
globalsightseekers.com, worldtravelfamily.com, gody.vn, Alamy) and the Esri aerial picture, on which the plan (about
27 by 11.5 m) and the three roof lengths were measured; OpenStreetMap does not map the building. Nothing is published
about its size. The eaves (about 4.4 m) are read from the door in the photographs, a little over two doors high; the
ridges (7.4 and 8.2 m) follow from the roof's slope there, and the step at the east end is taken from the aerial
picture alone.
`along` runs east-north-east with the front (bearing 70), `out` runs south-south-east, to the forecourt.
"""


def draw(h):
    s = h.site(70, 17.957947, 102.620320)
    part, box = h.part, s.box

    p = []
    # Three lengths of one gabled roof, the ridge running with the building; the middle length stands higher.
    for a0, a1, eave, ridge in ((-13.5, -5.0, 4.4, 7.4), (-5.0, 5.0, 4.9, 8.2), (5.0, 13.5, 4.4, 7.4)):
        p.append(part(box(a0, a1, -5.7, 5.7), 0, eave))
        p.append(s.slope(((a0, -5.7), (a1, -5.7)), ((a0, 0), (a1, 0)), eave, ridge))
        p.append(s.slope(((a0, 5.7), (a1, 5.7)), ((a0, 0), (a1, 0)), eave, ridge))
    outline = box(-13.5, 13.5, -5.7, 5.7)
    # The long low wall with its door, under the roof that steps up in the middle.
    mark = ['...........',
            '...........',
            '...#####...',
            '..#######..',
            '###########',
            '###########',
            '#.........#',
            '#.##.###..#',
            '#.##......#',
            '#.##......#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 340, 'g': mark}
