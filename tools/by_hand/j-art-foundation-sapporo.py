"""J Art Foundation, Sapporo (formerly the Miyanomori museum): four linked white buildings round a garden.

Built as a wedding venue in 2004, a museum since 2006, with a new wing added in 2011. The main wing, a plain four-storey block with
a two-storey arched porch, faces the main road on the north-east. Behind it a long low gallery wing runs back beside the stream, to
an oval chapel whose taller inner drum rises out of a lower outer wall; the L-shaped new wing closes the garden on the south-east.
Outlines and heights: the PLATEAU city model (Sapporo, 2020): main wing 16.7 m, gallery wing 7.5 m, chapel 9.7 m, new wing 9 m, each
above its own ground, which rises about 2 m from the road to the garden and is drawn level here. The museum's own site plan shows
which buildings are its own. Estimated from photographs on the museum's site: the porch (7.7 m high, 3.5 m deep), the chapel's
outer wall (6.3 m) and the size of its inner oval. Left out: roof machinery, the mural, the sculptures in the garden.
Positions are metres east and south of the pin; `f` runs with the front (bearing 124).
"""
from math import cos, sin, tau


def draw(h):
    s = h.site(90, 43.05716111, 141.30245)
    f = h.site(124, 43.05716111, 141.30245)
    gallery = [(-13.9, -16), (-8.9, -12.4), (-19, 24.3), (-21.2, 32.7), (-26.5, 31.3)]
    end = [(-13.9, -16), (-10.5, -28.9), (-4.9, -27.9)]
    chapel = [(-19, 31.5), (-18.9, 29.2), (-18.1, 26.4), (-16.8, 23.7), (-15.8, 22.1), (-12.7, 19.5), (-9.7, 17.8), (-7.4, 17.4), (-5.2, 17.7), (-3.5, 18.9),
              (-2.2, 21.1), (-2.2, 25.7), (-4.1, 29.6), (-5.7, 32.4), (-4, 33.5), (-7.6, 37.4), (-7.1, 38.5), (-7.8, 39.4), (-9.1, 39.8), (-10.3, 39.6),
              (-10.8, 37.4), (-13, 38.2), (-15.5, 37.9), (-17.3, 36.7), (-18.7, 34.2)]
    wing = [(17.9, 22.2), (7.3, 48.4), (-6.5, 42.8), (-3.8, 36.1), (4.2, 39.3), (12, 19.8)]
    # The drum: long axis from the door (north-east) to the altar.
    drum = []
    for i in range(32):
        a, b = 8.8 * cos(tau * i / 32), 5.7 * sin(tau * i / 32)
        drum.append((-10.3 + a * .48 + b * .877, 28 - a * .877 + b * .48))
    main = f.box(-19.7, 18.9, -20.3, -4.6)
    p = [
        h.part(main, 0, 16.7),
        h.part(s.ring(end), 0, 7.5),
        h.part(s.ring(gallery), 0, 7.5),
        h.part(s.ring([(-18.1, 21), (-12.7, 19.5), (-18.1, 26.4), (-19.5, 26)]), 0, 5.5),
        h.part(s.ring(chapel), 0, 6.3),
        h.part(s.ring(drum), 6.3, 9.7),
        h.part(s.ring(wing), 0, 9),
        # The porch: two piers and the block they carry.
        h.part(f.box(3.3, 4.9, -23.8, -20.3), 0, 5.6),
        h.part(f.box(8.7, 10.3, -23.8, -20.3), 0, 5.6),
        h.part(f.box(3.3, 10.3, -23.8, -20.3), 5.6, 7.7),
    ]
    porch = f.box(3.3, 10.3, -23.8, -20.3)
    # The front on the road: the plain block and its arched porch.
    mark = ['###########',
            '#.........#',
            '#.........#',
            '#.........#',
            '#..#####..#',
            '#..##.##..#',
            '#..#...#..#',
            '####...####']
    return {'o': [main, porch, s.ring(end), s.ring(gallery), s.ring(chapel), s.ring(wing)], 'p': p, 'v': 220, 'g': mark}
