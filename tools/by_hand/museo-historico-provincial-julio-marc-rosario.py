"""Museo Historico Provincial Dr. Julio Marc, Parque Independencia, Rosario: a long, low museum behind a tall porch of ten
square piers. Angel Guido, opened in 1939 (press and Wikipedia).

Measured: the plan of the roofs, on an aerial photograph (Esri World Imagery, about 0.25 m to the pixel). OpenStreetMap's
outline has the same size but simpler steps; it gives the position (the aerial lies 4 m to the west of it, as it does at
the Museo Estevez in the same city). Read from photographs of the front (Flickr, La Capital): the ten piers, the steps, and
the heights of the porch, 9.3 m of pier under a 2.8 m band on a 1.6 m platform, scaled by the width of the porch on the
aerial, 25.5 m; the lower wings to each side, about 7 m. Estimated, from the shadows on the aerial only: the heights of all
the roofs behind the front. The court with the garden is left open. No photograph of the back was found.

`along` runs east-south-east along the front, `out` runs south-south-west, away from it: the front faces north.
"""


def draw(h):
    s = h.site(101.5, -32.95667, -60.65986)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0 + 4, a1 + 4, o0, o1), base, top))

    # The porch: platform and steps, ten piers, the band with the name, the thin cornice.
    box(-25, 0.6, -24.5, -20.5, 1.6)
    for i in range(4):
        box(-22.6, 0.2, -26.3 + 0.45 * i, -24.5, 0.4 * (i + 1) - 0.2)
    box(-25, -22.6, -26.3, -24.5, 1.6)
    for i in range(10):
        a = -25 + i * 2.72
        box(a, a + 1.05, -24.5, -23.3, 10.9, 1.6)
    box(-25, 0.6, -24.5, -20.5, 13.4, 10.9)
    box(-25.3, 0.9, -24.9, -20.5, 13.8, 13.4)
    # The hall behind it, with its two light slits, and the lower hall after that.
    box(-25, 0.6, -20.5, -5, 13.4)
    box(-19, -17.2, -17, -9, 13.9, 13.4)
    box(-6, -4.2, -17, -9, 13.9, 13.4)
    box(-25, -6, -5, 9.3, 9.5)
    box(-6.8, 4.5, -8.5, 6.5, 11)
    box(-6, 3.8, -1.3, 5.8, 11.6, 11)
    # West side: the small loggia with its piers, and the lower rooms.
    box(-33, -25.6, -23.2, -15, 7, 5.6)
    for i in range(4):
        box(-33 + i * 2.2, -32.3 + i * 2.2, -23.2, -22.5, 5.6)
    box(-33, -25.6, -20.5, -15, 5.6)
    box(-29.5, -25, -15, -5, 6)
    box(-31.5, -25, -5, 9.3, 7)
    # East side: two rooms stepping back, the garden court, the east wing and its walled terrace.
    box(2.8, 12.5, -21.3, -15, 7.2)
    box(0.6, 9, -15, -8, 6)
    box(9, 21.3, -16.5, -8, 7.2)
    box(16, 24.5, -8, 13, 7)
    box(4.5, 16, -8, -7.4, 6)
    box(-5.5, 5.5, 6.5, 13, 6)
    box(24.5, 31.3, -20.5, -14, 1.2)
    box(24.5, 31.3, -14, 13.5, 1.2)
    box(30, 31.3, -20.5, 12, 3)
    # The rooms along the back.
    box(-29.3, -18.4, 10.3, 20, 7)
    box(-18.4, -5.5, 9.3, 13, 5.5)
    box(-29.3, -18.4, 20, 29.3, 6.5)
    box(-18.4, -3, 13, 23.5, 6.5)
    box(-3, 21.5, 13, 19.5, 6)
    ground = [(-33, -23.2), (-25, -23.2), (-25, -26.3), (0.6, -26.3), (0.6, -21.3), (12.5, -21.3), (12.5, -16.5), (24.5, -16.5),
              (24.5, -20.5), (31.3, -20.5), (31.3, 13.5), (21.5, 13.5), (21.5, 19.5), (-3, 19.5), (-3, 23.5), (-18.4, 23.5),
              (-18.4, 29.3), (-29.3, 29.3), (-29.3, 9.3), (-31.5, 9.3), (-31.5, -5), (-29.5, -5), (-29.5, -15), (-33, -15)]
    mark = ['...........',
            '.#########.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    # Seen from the forecourt, from the north-east.
    return {'o': [s.ring([(a + 4, o) for a, o in ground])], 'p': p, 'v': 210, 'g': mark}
