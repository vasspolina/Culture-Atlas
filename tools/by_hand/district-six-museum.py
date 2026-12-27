"""District Six Museum, Cape Town: the old Central Methodist Mission church at 25A Buitenkant Street.

A plastered church hall in a street front: two storeys under a deep cornice, and above it a parapet that swells into
an arched gable with a stained-glass window. Behind it a long red tin roof with small roof vents runs back along
Albertus Street to a cross wall, and a lower red roof closes the rear.

Measured: the outline from OpenStreetMap, which agrees with Esri's aerial photograph; the ridge, the cross wall, the
vents and the rear roof from that photograph.
Seen in photographs: the upper part of the front from the pavement, twice (Flickr), and the hall inside with its gallery.
Estimated: all the heights, from the two storeys and the gallery; the shape of the rear roof is simplified. The
museum's other building, the Homecoming Centre, stands a block away and is not drawn.

`along` runs with Buitenkant Street, to the north-east; `out` runs back from the street.
"""


def draw(h):
    s = h.site(42.4, -33.9277712, 18.4235667)
    part = h.part
    W = 15.6
    across = lambda q: q[:6] + [1]     # a thin gable wall: its ridge runs the short way
    p = [
        # The hall and its roof, up to the cross wall that stands a little above it.
        part(s.box(0, W, 0.8, 20.0), 0, 12.3, 3.9, 'gabled'),
        across(part(s.box(0, W, 19.8, 20.2), 0, 12.8, 3.9, 'gabled')),
        # The front: wall, cornice, parapet with its end piers, the arched gable in the middle.
        part(s.box(0, W, 0, 0.8), 0, 9.1),
        part(s.box(-0.3, W + 0.3, -0.5, 0.8), 9.1, 9.6),
        part(s.box(0, W, 0, 0.8), 9.6, 10.5),
        part(s.box(0, 1.8, -0.1, 0.8), 9.6, 11.0),
        part(s.box(W - 1.8, W, -0.1, 0.8), 9.6, 11.0),
        part(s.box(3.6, 12.0, 0, 0.8), 10.5, 11.2),
        part(s.box(4.3, 11.3, 0, 0.8), 11.2, 11.8),
        part(s.box(5.3, 10.3, -0.2, 0.8), 9.6, 12.4),
        part(s.box(5.8, 9.8, -0.2, 0.8), 12.4, 12.9),
        part(s.box(6.7, 8.9, -0.2, 0.8), 12.9, 13.2),
        # The rear, lower: a hipped roof along the side street behind a parapet, a lean-to on the inner side.
        part(s.box(5.4, W, 20.2, 30.4), 0, 10.2, 2.8, 'hipped'),
        part(s.box(0, 5.4, 20.2, 30.4), 0, 6.4),
        part(s.box(W - 0.3, W, 20.2, 30.4), 7.4, 8.1),
    ]
    # The vents on both slopes.
    for o in (4.2, 9.7, 15.2):
        for a in (2.6, 12.0):
            p.append(part(s.box(a, a + 1.0, o - 0.5, o + 0.5), 9.6, 10.9))
    o = s.box(0, W, 0, 30.4)
    # Its mark: the arched gable with its window over the long sign.
    mark = ['....###....',
            '..#######..',
            '.####.####.',
            '#####.#####',
            '#.#######.#',
            '#.#######.#',
            '#.#.....#.#',
            '#.#######.#',
            '#.#######.#',
            '#.#######.#',
            '#.#######.#']
    # From the corner of Albertus Street.
    return {'o': [o], 'p': p, 'v': 165, 'g': mark}
