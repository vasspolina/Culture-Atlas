"""Cheekwood, Nashville: the stone mansion that holds the museum, with a red-tiled hipped roof, a pedimented front and a projecting south wing.

Measured: every height and the plan come from the open laser survey of 2022 (TN_DavidsonCo_1_2022), read in this frame; the
walls agree with OpenStreetMap to under a metre. Heights are above the drive at the entrance front, on the east-south-east: main eaves
14.3 m and ridge 19 m, south wing 13.6 m and 16.5 m, north wing 12.3 m and 16.3 m, arcade 5 m. The garden side stands some 4 m higher.
Simplified: the arcade beside the drive is drawn solid, without its arches, and the main roof without the flat well for machinery behind
its ridge. Chimneys and the garden trellis are left out.

`along` runs north-north-east with the entrance front, `out` east-south-east from it; the zero is 36.0893, -86.87663. The record's pin of
December 2026 (36.086667, -86.873889) lies in the woods some 380 m to the south-east, so the drawing is placed from the zero.
"""
import math

B = 19


def draw(h):
    s = h.site(B, 36.0893, -86.87663)
    p = []
    box = lambda a0, a1, o0, o1: [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]
    add = lambda pts, base, top: p.append(h.part(s.ring(pts), base, top))

    def tilt(pts, base, low, high, da, do):
        """A roof plane falling from high to low towards (da, do)."""
        q = h.part(s.ring(pts), base, high, round(high - low, 2), 'skillion')
        q[5] = round((B + math.degrees(math.atan2(do, da))) % 360)
        p.append(q)

    def gable(a0, a1, o0, o1, eave, ridge, m):
        """A gabled roof whose ridge runs along `out`."""
        tilt(box(a0, m, o0, o1), eave - .1, eave, ridge, -1, 0)
        tilt(box(m, a1, o0, o1), eave - .1, eave, ridge, 1, 0)

    # walls
    add([(-25, -10.6), (4.7, -10.6), (4.7, 7.7), (-25, 7.7)], 0, 14.2)
    add(box(-34.7, -25, -11.3, 13.2), 0, 13.6)
    add(box(-16.6, -7.2, 7.7, 8.7), 0, 13.9)
    add(box(-10.2, 1.3, -11.3, -10.6), 0, 13.9)
    # main roof: hipped
    r0, r1, m = -21.6, -1.3, -1.6
    tilt([(-31, 7.7), (r0, m), (r1, m), (4.7, 4.3), (4.7, 7.7)], 14.2, 14.3, 19, 0, 1)
    tilt([(-31, -10.6), (4.7, -10.6), (4.7, -7.5), (r1, m), (r0, m)], 14.2, 14.3, 19, 0, -1)
    tilt([(-31, 7.7), (-31, -10.6), (r0, m)], 14.2, 14.3, 19, -1, 0)
    tilt([(r1, m), (4.7, -7.5), (4.7, 4.3)], 14.2, 14.7, 19, 1, 0)
    gable(-34.7, -25, -11.3, 13.2, 13.6, 16.5, -30.2)
    gable(-16.6, -7.2, 3.5, 8.7, 13.9, 16.5, -12)
    gable(-10.2, 1.3, -11.3, -6, 13.9, 16.6, -4.6)
    # north wing
    add(box(4.7, 13.6, -7.6, 3.9), 0, 12.3)
    tilt(box(4.7, 13.6, m, 3.9), 12.2, 12.3, 16.3, 0, 1)
    tilt(box(4.7, 13.6, -7.6, m), 12.2, 12.3, 16.3, 0, -1)
    add(box(13.6, 16.3, -7.6, 3.9), 0, 11.8)
    add([(5, -7.6), (16.3, -7.6), (16.3, -14.1), (10.1, -20.4), (5, -15.6)], 0, 12.3)
    add(box(0, 5, -14.2, -10.6), 0, 9.2)
    # arcade by the drive, and the porch at the south end
    add(box(4.7, 19, 3.9, 6.3), 0, 5)
    add(box(19, 31.7, 2, 6.4), 0, 5.4)
    add(box(-46.1, -34.7, -5.8, 1.2), 0, 8.2)
    o = s.ring([(-46.1, -5.8), (-34.7, -5.8), (-34.7, -11.3), (-25, -11.3), (-25, -10.6), (-10.2, -10.6), (-10.2, -11.3), (0, -11.3), (0, -14.2),
                (5, -14.2), (5, -15.6), (10.1, -20.4), (16.3, -14.1), (16.3, 2), (31.7, 2), (31.7, 6.4), (4.7, 6.4), (4.7, 7.7), (-7.2, 7.7),
                (-7.2, 8.7), (-16.6, 8.7), (-16.6, 7.7), (-25, 7.7), (-25, 13.2), (-34.7, 13.2), (-34.7, 1.2), (-46.1, 1.2)])
    return {'o': [o], 'p': p, 'v': 305, 'g': [
        '...#####...',
        '.#########.',
        '#####.#####',
        '####...####',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '#####.#####']}
