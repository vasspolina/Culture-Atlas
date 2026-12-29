"""Pitzhanger Manor & Gallery, Ealing: the house Sir John Soane rebuilt for himself from 1800, and the gallery beside it
(restored by Jestico + Whiles and Julian Harrap, reopened in 2019).

Three pieces in a row, seen from the drive on the east. In the middle Soane's front: four tall free-standing columns
before a flat brick wall, a parapet, and a raised attic block over the middle, repeated on the park side; a raised
roof light stands on the roof between the two. On the left George Dance's older two-storey brick wing under a hipped roof. On the
right, across a sunken yard closed by a garden wall, the single-storey gallery (once the public library) with three
glass pyramids on its flat roof. A conservatory as wide as Soane's house looks over the park.

Measured: the outlines (OpenStreetMap ways 43916258 and 691093299) and the roof levels (Environment Agency 1 m lidar,
moved 2.4 m east and 1 m north to fit the outlines), above the sunken yard; the drive is about 0.9 m higher. Estimated
from photographs of the front, the park side and two views from the air: the columns, their bases and the steps, the
parapet and attic blocks, the front of the gallery. The rooflights come from the satellite picture. The conservatory was
put back in the restoration; its height is an estimate. Statues, urns and chimneys are left out.

`along` runs from the park to the drive, to the east (bearing 82.5), `out` along the row to the south.
"""


def draw(h):
    s = h.site(82.5, 51.510992, -0.307108)
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    def rim(a0, a1, o0, o1, base, top, t=.4):
        p.append([[s.box(a0, a1, o0, o1), s.box(a0 + t, a1 - t, o0 + t, o1 - t)], base, top, 0, '', None, 0])

    # Soane's house: walls, parapet, the slopes of the roof and the raised roof light.
    box(-4.7, 7.5, 3.2, 16.3, 0, 10.8)
    rim(-4.7, 7.5, 3.2, 16.3, 10.8, 11.6)
    box(-4, 6.8, 3.9, 15.6, 10.8, 12.5, 1.7, 'hipped')
    box(-2.6, 4.6, 8.2, 12.6, 11, 14.1)
    # The raised attic blocks over the middle of both fronts.
    for a0, a1 in ((6.3, 7.5), (-4.7, -3.5)):
        box(a0, a1, 8, 11.6, 10.8, 12.7)
        box(a0 + .1, a1 - .1, 8.4, 11.2, 12.7, 13.2)
    # The four columns, each on its base and under its own piece of cornice.
    for o in (4, 7.9, 11.7, 15.5):
        box(7.5, 8.7, o - .6, o + .6, 0, 2.5)
        p.append(h.part(s.circle(8.1, o, .45, 12), 2.5, 7.2))
        box(7.5, 8.7, o - .6, o + .6, 7.2, 8.2)
    # The steps to the door.
    box(7.5, 9.9, 7.6, 12, 0, 1.3)
    box(7.5, 9.4, 7.9, 11.7, 1.3, 1.7)
    box(7.5, 8.9, 8.5, 11.1, 1.7, 2.1)
    # The conservatory on the park side.
    box(-7.2, -4.7, 3.2, 16.3, 0, 6.4)
    # The older wing.
    box(-3, 6, 16.3, 28.3, 0, 10.7)
    box(-3.2, 6.2, 16.3, 28.5, 10.7, 12.7, 2, 'hipped')
    # The gallery: walls, parapet, the front with its columns' block, the rooflights.
    box(-12.2, 6.9, -25.2, -4, 0, 7.1)
    rim(-12.2, 6.9, -25.2, -4, 7.1, 7.6)
    box(6.9, 8.1, -18.6, -11.2, 0, 7.5)
    box(-10.6, -5.6, -23.2, -19, 7.1, 8, .9, 'hipped')
    box(-10.6, -4.8, -17.4, -11.4, 7.1, 8.8, 1.7, 'pyramidal')
    box(-10.6, -5.6, -9.4, -5, 7.1, 8, .9, 'hipped')
    box(-2.4, 3.8, -16.2, -13.2, 7.1, 8, .7, 'gabled')
    # The garden wall between them.
    box(1, 1.7, -4, 3.2, 0, 2.6)

    outline = s.ring([(-12.2, -25.2), (6.9, -25.2), (6.9, -18.6), (8.1, -18.6), (8.1, -11.2), (6.9, -11.2), (6.9, -4), (1.7, -4), (1.7, 3.2),
                      (8.7, 3.2), (8.7, 16.3), (6, 16.3), (6, 28.3), (-3, 28.3), (-3, 16.3), (-7.2, 16.3), (-7.2, 3.2), (1, 3.2), (1, -4), (-12.2, -4)])
    # Soane's front: the attic block, the parapet, four columns with the door between the middle two.
    mark = ['....###....',
            '....###....',
            '###########',
            '#.........#',
            '###########',
            '#..#...#..#',
            '#..#...#..#',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '###########']
    # From the drive, a little from the left, so that the wing, the front and the gallery all show.
    return {'o': [outline], 'p': p, 'v': 278, 'g': mark}
