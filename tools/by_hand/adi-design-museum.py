"""ADI Design Museum, Piazza Compasso d'Oro 1, Milan: four parallel halls of a former tram depot, later an Enel
electricity works, behind a yellow three-storey front building; restored by Giancarlo Perotta and Massimo Bodini and open
since 2021.

Measured: the plan and the eaves from the Lombardy region's town map: 10.2 m for the big hall with the glass gable,
14.2 m for the front building, 6.4 m and 8.5 m for the halls behind it. The ridges, the glazed roof and the open patio
are read off the region's aerial of 2021. The big hall's ridge, 14.8 m, is scaled from a square-on photograph of the glass
gable by the hall's surveyed width (the same scale gives its eaves as 10.1 m).
Estimated: the ridges of the three halls behind (9.0 to 11.0 m) and of the front building (15.7 m). The town map still
shows a raised roof lantern on the second hall; the aerial of 2021 shows it gone, so it is not drawn.
OpenStreetMap's outline takes in the office block and the workshop to the north, which are other buildings; left out.

Frame: `along` runs east-north-east (76.3 degrees) to the piazza; `out` runs south-south-east.
"""


def draw(h):
    b = 76.3
    s = h.site(b, 45.4831, 9.17886)
    west = lambda o: -38.5 + (o + 24.3) * 3.7 / 48.3        # the slanting end wall on the street behind

    def hall(a0, a1, o0, o1, eaves, rise, over=0.0):
        r0, r1 = (west(o0), west(o1)) if a0 is None else (a0, a0)
        ring = s.ring([(r0, o0), (a1, o0), (a1, o1), (r1, o1)])
        roof = s.ring([(r0, o0 - over), (a1, o0 - over), (a1, o1 + over), (r1, o1 + over)])
        return [h.part(ring, 0, eaves), [[roof], eaves - 0.2, eaves + rise, rise, 'gabled', (b + 90) % 360, 0]]
    p = [h.part(s.ring([(west(-24.3), -24.3), (26.4, -24.4), (26.0, -6.6), (west(-6), -6)]), 0, 10.2),            # the big hall
         [[s.box(west(-15), 28.3, -25.0, -6.0)], 9.9, 14.8, 4.6, 'gabled', (b + 90) % 360, 0]]                    # its roof, out over the gable
    p += hall(None, -12.6, -6, 5.8, 6.4, 2.6) + hall(-5.6, 34.4, -6, 5.8, 6.4, 2.6)                              # second hall, either side of the patio
    p += [h.part(s.box(-12.6, -5.6, 3.6, 5.8), 0, 6.4)]
    p += hall(None, 34.4, 5.8, 11.7, 8.5, 1.5)                                                                    # the glazed one
    p += hall(None, -5.1, 11.7, 24.0, 6.4, 2.5) + hall(-5.1, 34.6, 11.7, 23.5, 8.5, 2.5)
    p += [h.part(s.ring([(34.5, -7.0), (40.0, -7.1), (40.8, 23.1), (34.9, 23.3)]), 0, 14.2),                      # the front building
          [[s.ring([(33.9, -7.7), (40.6, -7.8), (41.4, 23.8), (34.3, 24.0)])], 14.0, 15.7, 1.5, 'hipped', b, 0]]
    o = [s.ring([(west(-24.3), -24.3), (26.4, -24.4), (26.0, -7.0), (40.0, -7.1), (40.8, 23.1), (west(24), 24)]),
         s.box(-12.6, -5.6, -5.9, 3.6)]
    return {'o': o, 'p': p, 'v': 240, 'g': [
        '........#..',
        '.......###.',
        '######.####',
        '#.#.#######',
        '#######.#.#',
        '#.#.###.#.#',
        '#######.#.#',
        '#.#.###.#.#',
        '#######.#.#']}
