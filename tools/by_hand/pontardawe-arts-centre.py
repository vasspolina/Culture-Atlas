"""Pontardawe Arts Centre, Herbert Street, Pontardawe: a public hall of 1909, with a cinema added by Childs Sulzmann
Architects and opened in October 2025.

Three old parts stand side by side: on the square a brick and white block of three floors, half of it one tall gable; a
low gabled studio; and the theatre, a long hall whose front to Holly Street is a tall gable between two hipped corner
towers. The cinema is a plain clad box in the corner of the square, turned to follow Herbert Street, with lower rooms
between it and the old block.

Measured: heights of the old parts from the Welsh Government's 1 m lidar surface, above the square (32.9 m above sea):
gable 11.8 m, theatre ridge 12.4 m and front gable 12.7 m, towers 7.9 m, studio 8.1 m. OpenStreetMap maps no building
here: the plan is the architects' site plan in the council's artist brief, scaled to that lidar and laid on the aerial.
Estimated: the cinema's height (5.8 m) and its low rooms (3.2 m), from the architects' published views; no photograph of
the finished outside was found, and the newest aerial shows its foundations. The dormers, bay and porch from photographs.
Seen: the square side, the theatre front from both corners, part of the side to the south; the back from the air.

`along` runs along Holly Street from the square, east-north-east (bearing 62); `out` runs away from Holly Street.
"""


def draw(h):
    s = h.site(62, 51.71986, -3.85017)
    part, box, ring = h.part, s.box, s.ring
    p = []

    def roof(r, base, top, rise, shape, to=None, across=0):
        p.append([[r], base, top, rise, shape, to, across])

    def plan(*pts):
        """Corners read off the site plan (in its pixels)."""
        return ring([(32 + (x - 1310) / 22.2, -14.3 + (y - 118) / 22.2) for x, y in pts])

    # The block on the square: the gabled half, then the half with a hipped end, its dormers, bay and porch.
    roof(box(-7.2, 5.4, -1.1, 5.8), 0, 11.8, 3.2, 'gabled', 332)
    p.append(part(box(-5.6, 5.4, -9.3, -1.1), 0, 8.4))
    roof(ring([(-5.6, -9.3), (-5.6, -1.1), (.2, -1.1), (.2, -4)]), 8.4, 11.4, 3, 'skillion', 242)
    roof(ring([(5.4, -9.3), (5.4, -1.1), (.2, -1.1), (.2, -4)]), 8.4, 11.4, 3, 'skillion', 62)
    roof(ring([(-5.6, -9.3), (5.4, -9.3), (.2, -4)]), 8.4, 11.4, 3, 'skillion', 332)
    for o in (-7, -3.4):
        p.append(part(box(-5.6, -3.4, o - .9, o + .9), 8.4, 9.9))
    p.append(part(ring([(-5.6, -8), (-6.6, -7), (-6.6, -5), (-5.6, -4)]), 0, 6))
    roof(ring([(-5.6, -8), (-6.6, -7), (-6.6, -5), (-5.6, -4)]), 6, 6.9, .9, 'pyramidal')
    p.append(part(box(-7.4, -5.6, -3.5, -1.2), 0, 3.2))

    # The studio, lower and hipped towards Holly Street.
    p.append(part(plan((745, 218), (920, 218), (945, 250), (945, 690), (720, 690), (720, 245)), 0, 4.6))
    roof(box(5.7, 15.3, -4.6, 11.4), 4.6, 8.1, 3.5, 'gabled')

    # The theatre: hall, higher stage end, front gable with its piers, corner towers, the little store beside it.
    roof(box(15.6, 32, -10, 12.6), 0, 12.4, 5, 'gabled')
    roof(box(15.3, 31.6, 12.6, 18.2), 0, 12.5, 2.7, 'gabled', 62)
    roof(box(19.5, 27.5, -13.6, -10), 0, 12.7, 3, 'gabled', 62)
    for a in (19.4, 26.8):
        p.append(part(box(a, a + .8, -13.8, -12.6), 0, 10.9))
    for a0, a1 in ((15.3, 19.4), (27.6, 32)):
        p.append(part(box(a0, a1, -14.3, -9.9), 0, 6.5))
        roof(box(a0 - .4, a1 + .4, -14.7, -9.5), 6.5, 7.9, 1.2, 'hipped')
    roof(box(13.3, 15.3, -14.3, -10), 0, 4.3, 1.5, 'hipped')

    # The cinema and the lower rooms behind it.
    p.append(part(plan((330, 688), (505, 622), (612, 872), (440, 942)), 0, 5.8))
    p.append(part(plan((440, 565), (720, 565), (725, 760), (590, 812), (505, 622), (440, 647)), 0, 3.2))
    p.append(part(plan((590, 822), (645, 845), (662, 915), (462, 998), (440, 942), (612, 872)), 0, 3.6))

    outline = plan((440, 565), (440, 410), (478, 410), (478, 225), (720, 225), (745, 218), (895, 218), (895, 118), (1312, 118),
                   (1312, 840), (940, 840), (940, 690), (722, 690), (725, 760), (590, 812), (645, 845), (662, 915), (462, 998),
                   (440, 942), (330, 688), (440, 647))
    # The theatre front: the great arched window in its gable, between the two towers.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..##...##..',
            '..#..#..#..',
            '#####.#####',
            '#.##...##.#',
            '#.#######.#',
            '###########',
            '#.##.#.##.#',
            '#.####.##.#']
    return {'o': [outline], 'p': p, 'v': 105, 'g': mark}
