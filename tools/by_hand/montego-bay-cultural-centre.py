"""Montego Bay Cultural Centre (opened as the Civic Centre), Sam Sharpe Square, Montego Bay.

Rebuilt by the Urban Development Corporation on the ruin of the courthouse and vestry house begun in 1804 (Jamaica
Observer, 2001). Measured: the plan, from OpenStreetMap's outline: the front block on the square (23 x 31 m), the domed
block behind (15 x 17 m) and the link between; roof ridges and the dome's 10 m width from Esri World Imagery.
From photographs (Flickr, the square front with its north side, and the yard behind): the two pedimented pavilions with
a loggia between, the pediment in the middle of the side, the three-storey rear block with its ribbed dome and clock
lantern, and the stone stair tower. Estimated: heights, from people and doors. Left out: the garden pergolas in the yard.
`along` runs east to the square, `out` runs south, both from the pin.
"""


def draw(h):
    s = h.site(90)
    part = h.part
    B = lambda x0, x1, y0, y1: s.box(x0, x1, -y1, -y0)
    p = []
    # Front block: stone ground floor, boarded upper floor.
    p.append(part(B(32.9, 56.1, -15.2, 15.4), 0, 4.6))
    p.append(part(B(32.9, 53.6, -14.9, 15.1), 4.6, 9.2))
    p.append(part(B(53.6, 55.9, 6.2, 15.1), 4.6, 9.2))
    p.append(part(B(53.6, 55.9, -14.9, -6.0), 4.6, 9.2))
    # The loggia between the pavilions: rail, columns, beam.
    p.append(part(B(55.5, 55.8, -6.0, 6.2), 4.6, 5.6))
    for y in (-3.6, -1.2, 1.3, 3.8):
        p.append(part(B(55.3, 55.8, y - .25, y + .25), 5.6, 8.4))
    p.append(part(B(53.6, 55.9, -6.0, 6.2), 8.4, 9.2))
    p.append(part(B(32.6, 56.4, -15.5, 15.7), 9.2, 9.7))
    # Roofs: a gable end over each pavilion, one across the middle with pediments on the sides, and the ranges between.
    p.append(part(B(32.6, 56.4, 6.2, 15.7), 9.7, 12.7, 3.0, 'gabled'))
    p.append(part(B(32.6, 56.4, -15.5, -6.0), 9.7, 12.7, 3.0, 'gabled'))
    p.append(part(B(39.7, 50.8, -15.5, 15.7), 9.7, 12.7, 3.0, 'gabled'))
    p.append(part(B(46.4, 56.2, -6.2, 6.4), 9.7, 12.3, 2.6, 'gabled'))
    p.append(part(B(32.8, 44.4, -6.2, 6.4), 9.7, 12.3, 2.6, 'gabled'))
    # Link.
    p.append(part(B(30.7, 33.0, -6.4, 8.3), 0, 8.0))
    p.append(part(B(26.9, 30.7, -0.6, 2.4), 0, 8.0))
    # Domed block: three storeys, corners set back, cornice, dome and clock lantern.
    p.append(part(B(11.7, 27.0, -5.0, 8.4), 0, 11.6))
    p.append(part(B(13.4, 25.3, -6.7, 10.0), 0, 11.6))
    p.append(part(B(11.3, 27.4, -5.4, 8.8), 11.6, 12.2))
    p.append(part(B(13.0, 25.7, -7.1, 10.4), 11.6, 12.2))
    p.append(part(s.circle(19.3, -1.9, 5.3), 12.2, 12.8))
    p.append(part(s.circle(19.3, -1.9, 5.0), 12.8, 16.6, 3.8, 'dome'))
    p.append(part(B(18.6, 20.0, 1.2, 2.6), 16.3, 18.0))
    p.append(part(B(18.4, 20.2, 1.0, 2.8), 18.0, 18.6, 0.6, 'pyramidal'))
    # The stone stair tower against the west side.
    p.append(part(B(8.0, 11.7, -1.2, 2.6), 0, 9.6))
    p.append(part(B(7.7, 11.9, -1.5, 2.9), 9.6, 9.9))
    r = [(11.8, 10.1), (27.1, 10.0), (27.1, 2.4), (30.7, 2.4), (30.7, 8.3), (33.0, 8.3), (33.1, 15.5), (56.2, 15.3), (56.0, -15.3),
         (32.9, -15.1), (33.0, -6.4), (30.7, -6.4), (30.8, -0.6), (26.9, -0.6), (26.9, -6.8), (11.6, -6.7)]
    mark = ['.#.......#.',
            '###.....###',
            '###########',
            '#.........#',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '#.#######.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [s.ring([(x, -y) for x, y in r])], 'p': p, 'v': 240, 'g': mark}
