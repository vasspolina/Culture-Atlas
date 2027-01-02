"""Musee Peynet et du Dessin humoristique, place Nationale, Antibes: a 19th-century school (Michelin), six bays wide
and four storeys high on the square, with low exhibition rooms under a planted roof where the school yard was.

It is joined on both sides to its neighbours, which are left out: the yellow house on the left and, on the right, a
building with another owner's plot. The museum's own plot in the land register (BR 599) holds the front building and the
rooms behind it, and OpenStreetMap names the same outline as the museum.

Measured: plot from the land register, outline of the back rooms from OpenStreetMap, heights from IGN's LiDAR HD, taken as
absolute heights less the pavement in front (4.15 m): front building 15 m at the eaves, 16.7 at the ridge, back rooms
3.5 m (the survey there includes the plants, up to 0.5 m). Read from a photograph of the front (lasourisglobe-trotteuse.fr):
storeys and bays, which agree with that height. Estimated: depth of the small terrace cut into the back of the roof.
Left out: skylights and planting of the back roof, balconies, lettering, the bronze couple in front.

Frame: h.site(0) at 43.5809835, 7.1259239: `along` runs north to the square, `out` east.
"""


def draw(h):
    s = h.site(0, 43.5809835, 7.1259239)
    P, r = h.part, s.ring

    def sl(edge, line, low, high):      # a block from the ground up under one sloping roof
        q = s.slope(edge, line, low, high)
        q[1] = 0
        return q
    back = [(-3.5, 6.5), (-7.5, 6.3), (-7.4, 5.7), (-8.8, 4.9), (-10.1, 6.2), (-12.1, 6.1), (-13.6, 4.5), (-13.6, 2.4), (-14.6, 2.4), (-16, 3.7),
            (-18, 3.7), (-19.2, 2.3), (-19.1, .3), (-17.8, -1), (-18.8, -2.1), (-17.7, -3.2), (-18.7, -4.2), (-18.5, -7.7), (-16.3, -7.9),
            (-16.3, -9.5), (-3.5, -9.8)]
    p = [
        # front building: ridge along the square, a small terrace cut into the back slope
        sl([(7.7, -9.9), (7.2, 6.8)], [(3, -9.9), (2.5, 6.8)], 15, 16.7),
        sl([(-3.5, -9.8), (-3.5, 1.4)], [(3, -9.9), (3, 1.4)], 14.8, 16.7),
        sl([(-1.6, 1.4), (-1.6, 6.6)], [(3, 1.4), (3, 6.7)], 15.4, 16.7),
        P(r([(-3.5, 1.4), (-1.6, 1.4), (-1.6, 6.6), (-3.5, 6.5)]), 0, 8.6),
        # exhibition rooms in the old yard
        P(r(back), 0, 3.5),
    ]
    # six bays of four storeys, two doors
    return {'o': [r([(7.7, -9.9), (7.2, 6.8), *back])], 'p': p, 'v': 180, 'g': [
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###.#.#.###']}
