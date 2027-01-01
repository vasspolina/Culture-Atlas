"""Institut français du Burundi, Bujumbura: the French cultural centre on the Chaussée Prince Louis Rwagasore, a
two-storey flat-roofed block of the colonial years with a symmetrical front: a raised middle bay standing a little
forward, with the name, and three round-headed windows each side of it upstairs; to its right a plain wing set back
behind the fence, its street wall painted with a dancer.

The plan is measured on the Esri aerial picture (zoom 19), where the front parapet shows; OpenStreetMap's outline of
2010 lies a few metres off it and is not used. No dimensions are published. Heights are read from photographs of the
front with the name on it (the institute's own pages, iwacu-burundi.org) by the two storeys and the glass doors: the
parapet about 9 m, the middle bay 9.8 m, the painted wing 8.5 m. How far back the wing's two roofs differ in height
is not seen and it is drawn as one block.
`along` runs south-east with the front (bearing 117), `out` runs south-west, to the street.
"""


def draw(h):
    s = h.site(117, -3.3820228, 29.363214)
    part, box = h.part, s.box
    p = [
        part(box(-17.0, 7.5, -18.0, 2.0), 0, 9.0),
        # The middle bay, forward of the front and above its parapet.
        part(box(-9.0, -0.5, 0.0, 2.8), 0, 9.8),
        # The painted wing to the right.
        part(box(7.5, 16.0, -18.0, 0.0), 0, 8.5),
    ]
    outline = s.ring([(-17.0, -18.0), (16.0, -18.0), (16.0, 0.0), (7.5, 0.0), (7.5, 2.0), (-0.5, 2.0), (-0.5, 2.8), (-9.0, 2.8), (-9.0, 2.0), (-17.0, 2.0)])
    # Two storeys, the raised middle bay, three arched windows each side.
    mark = ['...........',
            '...........',
            '...#####...',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########',
            '####...####',
            '#.##...##.#',
            '#.##...##.#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 27, 'g': mark}
