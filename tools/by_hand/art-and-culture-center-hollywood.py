"""Art and Culture Center/Hollywood, 1650 Harrison Street, Hollywood, Florida: the Kagey house.

The center has been since 1991 in the Mediterranean Revival house built in 1924 for Jack Kagey: a two-storey stuccoed
block with tiled eaves and, at its north-west corner, a higher hipped roof over an arched upper loggia; east of it a
single-storey wing with an arcade of five arches towards Harrison Street; low rooms along the back. In November 2025
the center opened the Arts Hub on the plot to the west, a new hall under a sweeping copper roof. It is not drawn: no map
or aerial picture shows where it stands yet.

Sources: OpenStreetMap way 999733243 (a machine-traced outline) for the wall lines, checked on the Esri aerial, which
shows the two-storey block and the lower east wing; photographs of the Harrison Street front and of the west side with
the center's name on the awning (myartguides.com, whichmuseum.com, threebestrated.com, Yelp).
Heights are read from the photographs by storeys, none is published: two-storey block 7.8, corner roof 9.8 with
eaves at 8.3, east wing 4.6, back rooms 4.
Estimated: how far the corner roof reaches (6.8 by 6.7 m).
Left out: the Arts Hub, garden walls, awnings.

`along` runs east along Harrison Street, `out` runs south, away from it.
"""


def draw(h):
    s = h.site(90, 26.0104, -80.1407)
    p = []

    def box(a0, a1, o0, o1, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), 0, top, roof, shape))

    box(1.2, 15.5, -8.7, 15.4, 7.8)
    box(1.2, 8, -8.7, -2, 9.8, 1.5, 'hipped')
    box(15.5, 27.1, -2.3, 19.4, 4.6)
    box(-7.3, 5.3, 15.4, 21.8, 4)
    box(5.3, 15.5, 15.4, 19.4, 4)
    o = [(1.2, -8.7), (15.5, -8.7), (15.5, -2.3), (27.1, -2.3), (27.1, 19.4), (5.3, 19.4), (5.3, 21.8), (-7.3, 21.8), (-7.3, 15.4), (1.2, 15.4)]
    return {'o': [s.ring(o)], 'p': p, 'v': 180, 'g': [
        '.........#.',
        '.......####',
        '......#####',
        '......#.#.#',
        '###########',
        '#.#.#.#####',
        '#.#.#.##.##']}
