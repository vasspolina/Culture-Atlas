"""Morikami Museum and Japanese Gardens, Delray Beach, Florida: the main museum (1993) on the north shore of the lake, and
the first museum, the Yamato-kan (1977), on its island to the south (dates from Wikipedia).

Plan: both buildings are missing from OpenStreetMap; they are read from aerial photographs (Esri World Imagery), where
every ridge, hip and valley shows, so walls are guessed a metre inside the eaves. Photographs on Wikimedia Commons show
the main building from across the lake and from the steps on that side, and the Yamato-kan from the water; an oblique air
view on the museum's site shows both. No height is published. The Yamato-kan (eaves 2.6 m, ridge 5.4 m) is measured
against its doors. The main building's heights are estimates from the people on the lawn and the usual pitch of a tiled
roof: ridges about 12 m over the north front and the west wing and 15.5 m over the hall on the east, above a lower
storey that is open to the lake side. `a` runs south-east along the main building (bearing 122), `o` south-west, to the lake.
"""
import math


def draw(h):
    s = h.site(122, 26.42903, -80.15651)
    y = h.site(63, 26.42704 + 5.9 / 111320, -80.1570 - 1.25 / 99690)
    part = h.part
    p = []

    def roofed(a0, a1, o0, o1, eave, top, shape, base=0.0, in_=1.2):
        """Walls, and over them a roof whose eaves stand out."""
        p.append(part(s.box(a0 + in_, a1 - in_, o0 + in_, o1 - in_), base, eave))
        p.append(part(s.box(a0, a1, o0, o1), eave, top, round(top - eave - .3, 2), shape))

    # The long north front, and the wing on the west.
    roofed(-16, 20, -22.6, 0.4, 6.0, 11.8, 'gabled')
    roofed(-34, -9, -15.2, 8.0, 6.3, 12.2, 'hipped')
    # The two short arms to the lake side, with the entrance and the small garden between them.
    roofed(-10, 1.2, -6, 7.2, 5.8, 9.2, 'hipped')
    roofed(3.6, 11.5, -5, 7.8, 5.8, 8.6, 'hipped')
    # The south-west wing, the low flat part beside it, and the three brown awnings over the cafe terrace.
    roofed(-24.6, -9.2, 7.4, 23.4, 5.8, 9.6, 'hipped')
    p.append(part(s.box(-31, -17, 7.0, 18.0), 0, 6.2))
    p.append(part(s.box(-28, -11, 21, 29), 0, 2.4))
    for a in (-27.6, -22.2, -16.8):
        p.append(part(s.box(a, a + 5.4, 23.0, 28.8), 5.0, 6.4, 1.2, 'pyramidal'))
        p.append(part(s.box(a + .1, a + .4, 28.3, 28.6), 2.4, 5.0))
    p.append(part(s.box(-11.7, -11.4, 28.3, 28.6), 2.4, 5.0))
    # The terrace between the wings, with its steps to the lawn.
    p.append(part(s.box(-10.5, 13, 6, 23), 0, 2.4))
    for i in range(4):
        p.append(part(s.box(-9, 5, 23 + 1.1 * i, 24.1 + 1.1 * i), 0, round(2.0 - .5 * i, 1)))
    # The east hall: a hipped roof that ends above in two small gables, and a lower roof along its lake side.
    roofed(10.4, 44.6, -16, 12.4, 8.5, 15.0, 'hipped')
    p.append(part(s.box(18.6, 37.0, -7.2, 3.6), 12.4, 15.5, 2.8, 'gabled'))
    roofed(12.4, 45.4, 6.0, 20.6, 6.4, 10.0, 'hipped')

    # The Yamato-kan: four roofs round a small court, falling outwards and inwards from one square ridge.
    R, E, C = 8.3, 12.4, 3.2
    eave, ridge, inner = 2.6, 5.4, 3.1
    ground = [y.box(-E + 1.4, E - 1.4, -E + 1.4, E - 1.4), y.box(-C - 1, C + 1, -C - 1, C + 1)]
    p.append([ground, 0, eave, 0, '', None, 0])
    turn = [lambda a, o: (a, o), lambda a, o: (-o, a), lambda a, o: (-a, -o), lambda a, o: (o, -a)]
    for k, t in enumerate(turn):
        out = y.ring([t(-E, E), t(E, E), t(R, R), t(-R, R)])
        inn = y.ring([t(-R, R), t(R, R), t(C, C), t(-C, C)])
        down = (63 + 90 + 90 * k) % 360                          # the way the outer slope falls
        p.append([[out], eave, ridge, round(ridge - eave - .1, 2), 'skillion', down, 0])
        p.append([[inn], inner, ridge, round(ridge - inner - .1, 2), 'skillion', (down + 180) % 360, 0])
        p.append(part(y.ring([t(-R - .8, R + .15), t(R + .8, R + .15), t(R + .8, R - .15), t(-R - .8, R - .15)]), ridge, 5.7))      # ridge beam
    # The covered way at its south corner.
    p.append(part(y.box(-E + .2, -E + 3.6, E - .5, E + 8.5), 2.3, 3.9, 1.5, 'gabled'))
    for o in (E + 1, E + 7.8):
        for a in (-E + .7, -E + 3.0):
            p.append(part(y.box(a, a + .25, o, o + .25), 0, 2.3))

    outline = s.ring([(-16, -22.6), (20, -22.6), (20, -16), (44.6, -16), (45.4, 20.6), (13, 23), (5, 27.4), (-9, 27.4), (-11, 29), (-28, 29), (-28, 18), (-31, 18), (-34, 8), (-34, -15.2), (-16, -15.2)])
    # The Yamato-kan across the water: ridge beam, broad roof, white walls between posts.
    mark = ['.#########.',
            '..#.#.#.#..',
            '..#######..',
            '.#########.',
            '###########',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '.#########.',
            '...........',
            '###########']
    return {'o': [outline], 'p': p, 'v': 25, 'g': mark}
