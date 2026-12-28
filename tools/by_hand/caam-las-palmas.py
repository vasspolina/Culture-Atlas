"""CAAM, Centro Atlantico de Arte Moderno, Calle Los Balcones 11, Las Palmas de Gran Canaria.

A two-storey old street front with a tiled roof; behind it a white modern gallery building round a central hall, which rises above
the roof terraces under two parallel glass gables. A lower glazed strip closes the block on the street behind.
Plan: the national cadastre's building parts and storeys, and the Canary Islands' state orthophoto (2024-2026), which shows the glass gables.
Height of the street front: about 9.8 m, from a camera fitted to one street photograph (between 9.8 and 10.9 m).
Estimated: terraces 10 m from three storeys behind that front; hall walls 13 m and glass ridges 17 m from two roof photographs and the
gables' measured width of 8.2 m; the back parts from their storeys. Left out: the banners, air plant, the tiled house on the east (no. 9) and the
house on the west (no. 13, homes in the cadastre, though the museum gives its address as 11-13).
`along` runs east with the street (bearing 84.8), `out` runs south, from the pin the drawing was measured from.
"""


def draw(h):
    s = h.site(84.8, 28.10097222, -15.41347222)
    p = []
    NORTH, SOUTH = 354.8, 174.8
    # The street front and its tiled lean-to roof
    q = h.part(s.ring([(-14.3, -4.4), (-14.4, -8.8), (7.3, -8.6), (7.2, -4.3)]), 0, 11.2, 1.4, 'skillion')
    q[5] = NORTH
    p.append(q)
    # The galleries behind it, up to the terraces
    p.append(h.part(s.ring([(-14.3, -4.4), (7.2, -4.3), (7, 0), (6.5, 14.8), (6.3, 18.5), (-12.7, 19.1), (-12.8, 14), (-14.2, 13.9)]), 0, 10))
    p.append(h.part(s.box(2.2, 7, -4.8, 0), 0, 12.6))
    # The central hall and its two glass gables
    p.append(h.part(s.box(-9.7, -.9, 1, 17.4), 0, 13))
    for o in (1, 9.2):
        q = h.part(s.box(-9.7, -.9, o, o + 8.2), 13, 17, 4, 'gabled')
        q[5] = NORTH
        p.append(q)
    # The glazed strip beside the hall
    q = h.part(s.box(-13.6, -9.7, 2.5, 14), 10, 11.2, 1.2, 'skillion')
    q[5] = 264.8
    p.append(q)
    # The taller parts south and east of the hall, and the wing along the back
    p.append(h.part(s.box(-9.7, -.5, 17.4, 23.4), 0, 11.5))
    p.append(h.part(s.box(-.5, 6.5, 14.2, 18.5), 0, 13.5))
    p.append(h.part(s.ring([(6.4, 14.8), (11.1, 14.9), (10.9, 25.9), (6.4, 25.9)]), 0, 12.2))
    p.append(h.part(s.ring([(-12.7, 19.1), (6.5, 18.5), (6.5, 25.9), (10.9, 25.9), (10.7, 28.5), (-10.3, 29.3), (-11.6, 29.5)]), 0, 10))
    # The sloping glass on the street behind
    q = h.part(s.ring([(10.7, 28.5), (10.7, 30.7), (-9.6, 33.7), (-10.3, 29.2)]), 0, 8, 2.4, 'skillion')
    q[5] = SOUTH
    p.append(q)

    out = [(-14.4, -8.8), (7.3, -8.6), (7, 0), (6.5, 14.8), (11.1, 14.9), (10.7, 30.7), (-9.6, 33.7), (-10.3, 29.3), (-11.6, 29.5),
           (-12.7, 19.1), (-12.8, 14), (-14.2, 13.9), (-14.3, -1.4)]
    # The two glass gables over the street front with its five windows and middle door.
    mark = ['..#.....#..',
            '.###...###.',
            '#####.#####',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': [s.ring(out)], 'p': p, 'v': 145, 'g': mark}
