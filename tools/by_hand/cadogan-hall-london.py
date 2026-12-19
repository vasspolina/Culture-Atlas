"""Cadogan Hall, 5 Sloane Terrace, Chelsea: the former First Church of Christ, Scientist (Robert Fellowes Chisholm,
built 1904 to 1907 in a free Byzantine style, Portland stone; a concert hall since 2004, converted by Paul Davis and
Partners; Grade II listed).

A long stone hall between two streets, its fronts on Sloane Terrace (south) and Wilbraham Place (north), each with an
arcade at the foot and tall paired round-headed windows above, under a cornice and a corbelled parapet set with small
domed pinnacles. At the east end of the Sloane Terrace front stands the square bell tower (the clock on its south
face), with a belfry stage of triple openings, a corbelled-out balustrade with rounded corners, a set-back octagonal
drum and a cupola; east of the tower a narrow stone bay meets the brick mansions. At the west end of the Wilbraham
Place front a lower block with grouped windows stands at the corner. Read from photographs: the south front from Sloane
Terrace (three views, e-architect.com, Adrian Welch, 2008), the north front from Wilbraham Place (e-architect.com,
2011), and a view along the street with the tower beyond the front (Tim Glover, via victorianweb.org); the tower's
form as Cherry and Pevsner describe it.

Published: nothing in metres. The outline is OpenStreetMap's (way 95437784, named Cadogan Hall): a block 42.4 m long
and 25.5 m deep with a light well cut into the west end; it is right and is kept as it is. Estimated from the
photographs, against cars, doors and the storeys of the neighbouring houses: the cornice of both fronts at 17 m and the
parapet to 18.5 m; the north-west block at 15 m; a low gabled roof over the hall rising to 21.5 m (dark grey behind the
parapets, its pitch a guess); the tower about 7 m square, its shaft to 31 m, the balustrade to 32.3 m, the drum to
35.5 m and the cupola to 38.5 m, about two and a quarter times the front, as the perspective-corrected view shows.
The tower's place along the front (the last 11.6 m but for the narrow east bay) is read from the photographs.

`along` runs east by north (bearing 79.4) along the Sloane Terrace front, from its south-west corner; `out` runs
south of that, so the Sloane Terrace front is at out = 0 and the Wilbraham Place front at out = -25.5. The pin stands
on Sloane Terrace about 6 m south of the front.
"""

CORNICE = 17.0
PARAPET = 18.5


def draw(h):
    s = h.site(79.4, 51.4936541, -0.157509)
    part = h.part
    outline = s.ring([(0.2, -25.5), (36.9, -25.5), (36.9, -23.1), (42.4, -23.1), (42.4, 0.0), (0.0, 0.0),
                      (0.0, -5.6), (4.4, -5.5), (4.4, -19.5), (0.2, -19.5)])
    p = []
    # The hall to the cornice, all but the lower north-west block.
    p.append(part(s.ring([(0.0, 0.0), (42.4, 0.0), (42.4, -23.1), (36.9, -23.1), (36.9, -25.5), (9.0, -25.5),
                          (9.0, -17.5), (4.4, -17.5), (4.4, -5.5), (0.0, -5.6)]), 0, CORNICE))
    # The north-west block on Wilbraham Place, lower than the hall.
    p.append(part(s.ring([(0.2, -25.5), (9.0, -25.5), (9.0, -17.5), (4.4, -17.5), (4.4, -19.5), (0.2, -19.5)]),
                  0, 15.0))
    # The corbelled parapets of the two fronts, and the hall's low roof behind them.
    p.append(part(s.box(0.0, 30.8, -0.6, 0.0), CORNICE, PARAPET))
    p.append(part(s.box(9.0, 36.9, -25.5, -24.9), CORNICE, PARAPET))
    p.append(part(s.box(6.0, 36.5, -24.0, -1.5), CORNICE, 21.5, 4.5, 'gabled'))
    # The bell tower at the east end of the Sloane Terrace front.
    ta, to = 34.3, -3.5           # its middle
    p.append(part(s.box(30.8, 37.8, -7.0, 0.0), 0, 31.0))
    p.append(part(s.circle(ta, to, 4.0, 8), 31.0, 32.3))      # the corbelled-out balustrade
    p.append(part(s.circle(ta, to, 2.4, 8), 32.3, 35.5))      # the octagonal drum
    p.append(part(s.circle(ta, to, 2.4, 16), 35.5, 38.5, 3.0, 'dome'))
    p.append(part(s.circle(ta, to, 0.3, 8), 38.5, 40.0, 1.5, 'cone'))
    return {'o': [outline], 'p': p, 'v': 345,
            'g': ['........#..',
                  '.......###.',
                  '......#####',
                  '.......#.#.',
                  '#.#.#.#####',
                  '###########',
                  '#.#.#.#####',
                  '###########',
                  '##.##.#####',
                  '#..#..##.##',
                  '#..#..##.##']}
