"""Villa Pompeo Mariani, Bordighera: a rubble-stone villa of three storeys on the slope above Via Romana, under low hipped roofs with wide eaves.

Measured, from the Liguria region's survey of the west coast (layer L3165): the plan and the eaves, 81.2 m above sea, 77.0 for the low wing on the
north-west; the ground by the entrance, on the south-east side, is 72.2. So 9.0 and 4.8 m. The ground drops to 68.8 at the south-west end, where another
storey's height of wall shows, and rises at the north-east end; the drawing stands on the level of the entrance.
From photographs of the entrance front, the south-west end and the north-east end: the porch with a balcony over it, the narrow south-west end, the
ground-floor block with a terrace at the north-east end. Esri's aerial gives the roofs: hips at both ends, a second ridge over the south-east half.
Estimated: ridges (11.2 and 10.8 m), the terrace block (6.4 m; the survey counts it in with the main eaves, the photograph shows it lower), the porch, and that the low wing's roof is flat. Mariani's studio in the olive grove stands
apart and is not drawn. Left out: chimneys, pergola, balconies on the other sides.

`along` runs south-east (bearing 124), `out` south-west.
"""


def draw(h):
    s = h.site(124, 43.7821, 7.6724)
    b, r, part = s.box, s.ring, h.part
    return {
        'o': [r([(-11.6, -13), (-10.5, -13), (-10.5, -17.5), (-2.8, -17.5), (-2.8, -12.5), (-.7, -12.5), (-.7, -5.5), (.4, -5.5), (.4, 5.2), (-7.2, 5.2),
                 (-7.2, 2.3), (-11.7, 2.3), (-11.7, .8), (-17.7, .8), (-17.7, -7.1), (-11.6, -7.1)])],
        'p': [
            part(b(-11.6, -.7, -12.8, 2.3), 0, 8.7),
            part(b(-7.2, .4, -5.5, 5.2), 0, 8.7),
            part(b(-12.4, .1, -13.6, 3.1), 8.7, 9),       # eaves
            part(b(-8, 1.2, -6.3, 6), 8.7, 9),
            part(b(-12.4, .1, -13.6, 3.1), 9, 11.2, 2.2, 'hipped'),
            part(b(-8, 1.2, -6.3, 6), 9, 10.8, 1.8, 'hipped'),
            part(b(-10.5, -2.8, -17.5, -12.8), 0, 6.4),
            part(b(-17.7, -11.6, -7.1, .8), 0, 4.8),
            # porch on the entrance front, a balcony over it and two columns
            part(b(.4, 1.8, -5.2, -1.9), 0, 3.2),
            part(b(.4, 2.1, -5.5, -1.6), 3.2, 3.6),
            part(b(1.5, 1.8, -5.2, -4.9), 3.6, 6.2),
            part(b(1.5, 1.8, -2.2, -1.9), 3.6, 6.2),
            part(b(.4, 2, -5.4, -1.7), 6.2, 6.5),
        ],
        'v': 330,
        'g': ['...#####...',
              '.#########.',
              '###########',
              '#.#.###.#.#',
              '###########',
              '#.#.#.#.#.#',
              '#.#.###.#.#',
              '#######.###',
              '#.#.#.#.#.#',
              '#####.#####'],
    }
