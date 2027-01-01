"""Teatro Nacional de Panama, Avenida B at Calle 3a Este, Casco Antiguo. Genaro Ruggieri; opened on 1 October 1908;
restored from 2015 and reopened in 2019. It is the north half of the block it shares with the Palacio Nacional
(Palacio de Gobierno), built together with it; only the theatre is drawn.

From photographs of the front and of the east side (es.wikipedia's article picture, stock and press views, the
restoration architects' pages) and Esri's imagery. A three-storey body under a tiled gable roof: on the avenue a
flat-roofed front block with a pedimented pavilion at each end, the big gable of the hall showing behind it; a
one-storey arcaded gallery with a terrace on top along each side; at the back the flat-roofed stage house, the
tallest part, against the palace. The plan is the north part of OpenStreetMap's outline (way 140348512, which is
both buildings) and the roofs in the imagery, moved 2 m west to stand
square on that outline (the imagery leans). Heights are read from the photographs: the entrance arches are about
4 m, the terrace is one and a half of them up and the main cornice twice the terrace; the stage house is an
estimate from the side view, where it stands clear of the ridge.
`along` runs east with the front, `out` runs south, into the block, from the pin.
"""


def draw(h):
    s = h.site(94.5)
    part = h.part
    p = []
    # The side galleries, one storey with a terrace.
    p.append(part(s.box(-10.3, -5.9, -17.1, 10.0), 0, 6.5))
    p.append(part(s.box(21.1, 25.5, -17.1, 10.0), 0, 6.5))
    # The body of the hall and its tiled gable roof, ridge running back from the avenue.
    q = part(s.box(-5.9, 21.1, -12.5, 12.5), 0, 17.0, 3.5, 'gabled')
    q[6] = 1
    p.append(q)
    # The front block: flat roof behind a parapet, a pediment on each end pavilion.
    p.append(part(s.box(-5.9, 21.1, -17.5, -12.5), 0, 14.3))
    for a in (-5.9, 14.1):
        q = part(s.box(a, a + 7.0, -17.9, -12.5), 14.3, 16.0, 1.7, 'gabled')
        q[6] = 1
        p.append(q)
        p.append(part(s.box(a, a + 7.0, -17.9, -17.5), 0, 14.3))
    # The stage house.
    p.append(part(s.box(-4.5, 21.5, 12.5, 28.0), 0, 20.0))
    mark = ['.#.......#.',
            '###..#..###',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    o = [s.ring([(-10.3, -17.1), (-5.9, -17.1), (-5.9, -17.9), (21.1, -17.9), (21.1, -17.1), (25.5, -17.1),
                 (25.5, 10.0), (21.1, 10.0), (21.1, 12.5), (21.5, 12.5), (21.5, 28.0), (-4.5, 28.0), (-4.5, 12.5),
                 (-5.9, 12.5), (-5.9, 10.0), (-10.3, 10.0)])]
    # From the north-east corner: the front on the avenue and the east gallery by the garden.
    return {'o': o, 'p': p, 'v': 215, 'g': mark}
