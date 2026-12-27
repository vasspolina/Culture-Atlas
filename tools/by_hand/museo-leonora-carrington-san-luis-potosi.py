"""Museo Leonora Carrington, San Luis Potosí: five square stone blocks round a patio with a circular balcony, in the
south-west corner of the former state penitentiary, now the Centro de las Artes.

The place is OpenStreetMap's (way 744748243, named and tagged as the museum); its ring runs round the blocks without telling them
apart. The blocks, the patio, its round opening and the two walled courts are measured on Esri's aerial picture, good to about
1 m, and agree with that ring. Photographs of the patio and the courts show rough stone cubes with arched windows on the
upper floor, a steel balcony at that floor running round the circle, and the swan-boat sculpture in a round pool. The height
(8.5 m) is the one OpenStreetMap gives the front range of the prison; the photographs, with a visitor against the wall, agree
with it to about 1 m. The balcony (4 m) is an estimate. The crenellated prison wall is drawn only where it closes the museum's
own courts, with the turret on its corner. Not drawn: the twin-towered gate and the eight cell wings, which are the rest of
the arts centre.

`along` runs down the prison's front wall to the south-south-east; `out` runs from it towards the Calzada de Guadalupe.
Zero is the middle of the museum.
"""


def draw(h):
    s = h.site(159, 22.138340, -100.970603)
    p = []
    box = lambda a0, a1, o0, o1, top, base=0: p.append(h.part(s.box(a0, a1, o0, o1), base, top))
    # The five blocks: north, east, west, south, south-east.
    for a0, a1, o0, o1, top in ((-30.9, -16.6, -2.1, 11.2, 8.5), (-12.6, 0.6, -24.0, -4.0, 8.5), (-12.6, 0.6, 12.2, 25.0, 8.5),
                                (4.7, 19.5, -2.7, 11.3, 8.5), (4.5, 18.0, -24.0, -4.5, 8.2)):
        box(a0, a1, o0, o1, top - 0.3)
        # Its parapet, a little proud of the wall.
        p.append([[s.box(a0 - 0.1, a1 + 0.1, o0 - 0.1, o1 + 0.1), s.box(a0 + 0.5, a1 - 0.5, o0 + 0.5, o1 - 0.5)], top - 0.5, top, 0, '', None, 0])
    # The patio: the balcony's deck with its round opening, the rail, the pool with the sculpture's base.
    ca, co = -7.6, 3.1
    p.append([[s.ring([(-16.5, 11.0), (-16.5, -4.0), (0.5, -4.0), (4.7, -2.7), (4.7, 11.0)]), s.circle(ca, co, 5.9)], 3.7, 4.1, 0, '', None, 0])
    p.append([[s.circle(ca, co, 6.05), s.circle(ca, co, 5.9)], 4.1, 5.1, 0, '', None, 0])
    p.append([[s.circle(ca, co, 3.2, 24), s.circle(ca, co, 2.9, 24)], 0, 0.4, 0, '', None, 0])
    p.append(h.part(s.circle(ca, co, 0.8, 16), 0, 1.0))
    # Posts under the deck.
    for a, o in ((-14.5, -2.5), (-0.8, -2.5), (-14.5, 9.5), (-0.8, 9.5)):
        p.append(h.part(s.circle(a, o, 0.25, 8), 0, 3.7))
    # The prison wall round the two courts, its merlons as one band, the corner turret.
    box(-31.5, 20.8, 25.0, 26.2, 6.9)
    box(-31.5, 20.8, 24.9, 26.4, 7.6, 6.9)
    box(19.6, 20.8, -24.0, 25.0, 6.9)
    box(19.6, 21.0, -24.0, 24.9, 7.6, 6.9)
    p.append(h.part(s.circle(20.5, 25.9, 1.3, 12), 0, 8.8))
    p.append(h.part(s.circle(20.5, 25.9, 1.6, 12), 8.8, 9.8))
    o = [s.ring([(-31.5, 26.4), (-31.5, -2.1), (-12.6, -2.1), (-12.6, -24.0), (21.0, -24.0), (21.0, 26.4)])]
    mark = ['####...####',
            '####...####',
            '#..#...#..#',
            '#..#...#..#',
            '###########',
            '####...####',
            '###..#..###',
            '##..###..##',
            '###.....###',
            '####...####']
    # Seen from the west, over the wall and the courts into the patio.
    return {'o': o, 'p': p, 'v': 50, 'g': mark}
