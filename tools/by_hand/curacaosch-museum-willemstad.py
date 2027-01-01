"""Het Curaçaosch Museum, Van Leeuwenhoekstraat, Otrobanda, Willemstad, Curaçao.

Built in 1853 as a military hospital and a museum since 1948 (the museum's own site; Wikipedia). A long house of one
tall floor on a raised basement, under two tiled roofs side by side whose twin gables make the east front. A gallery
under a lean-to roof runs across that front, and before it a terrace with a broad stair down to the round forecourt.

Sources: OpenStreetMap way 370274666 (named for the museum): the outline, 40 m by 21 m. Esri aerial: the two ridges
running the length of the house and the forecourt at the east end. Photographs of the east front (Museums of Curaçao,
nu.cw, Wikiwand, Bestemming Curaçao), on the museum's own pages and captioned with its name.
Read from the photographs, against the door and the people: terrace 2.5 m, eaves 6.8 m, ridges 10.8 m.
Estimated: how far the gallery and the terrace reach back from the front edge of the outline (5 m and 3 m).
Left out: balustrades, lamp posts, the cannon.

`along` runs east-south-east with the house (bearing 111.4) from the pin; `out` runs south-south-west.
"""


def draw(h):
    s = h.site(111.4)
    p = []

    def box(a0, a1, o0, o1, top, base=0, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    box(-14.1, 18.2, -34.2, -23.8, 10.8, 0, 4, 'gabled')      # north half
    box(-14.1, 18.2, -23.8, -13.4, 10.8, 0, 4, 'gabled')      # south half
    p.append(s.slope([(23.2, -34.2), (23.2, -13.4)], [(18.2, -34.2), (18.2, -13.4)], 5.6, 7))   # gallery roof
    box(18.2, 23.2, -34.2, -13.4, 5.6)
    box(23.2, 26.2, -34.2, -13.4, 2.5)                         # terrace
    box(26.2, 28.2, -27.3, -20.3, 1.7)                         # the stair, in two steps
    box(28.2, 30.2, -27.8, -19.8, 0.8)
    o = [(-14.1, -34.2), (26.2, -34.2), (26.2, -27.8), (30.2, -27.8), (30.2, -19.8), (26.2, -19.8), (26.2, -13.4), (-14.1, -13.4)]
    return {'o': [s.ring(o)], 'p': p, 'v': 291, 'g': [
        '..#.....#..',
        '.###...###.',
        '#####.#####',
        '###########',
        '###########',
        '#.#.#.#.#.#',
        '#.#.###.#.#',
        '####...####',
        '###.....###']}
